
;; ============================================================
;; Package manager
;; ============================================================

(require 'package)

(add-to-list 'package-archives
             '("melpa" . "https://melpa.org/packages/")
             t)

(package-initialize)

(unless (and (package-installed-p 'doom-themes)
             (package-installed-p 'markdown-mode)
	     (package-installed-p 'timu-macos-theme)
	     (package-installed-p 'cyberpunk-theme)
	     )
  (package-refresh-contents))

(dolist (pkg '(doom-themes
	       markdown-mode
	       timu-macos-theme
	       cyberpunk-theme))
  (unless (package-installed-p pkg)
    (package-install pkg)))


;; ============================================================
;; themes
;; ============================================================

;; (require 'doom-themes)
;; (setq doom-themes-enable-bold t
;;       doom-themes-enable-italic t)
;; ;;(load-theme 'doom-material-dark t)
;; (load-theme 'doom-one t)

;;(load-theme 'timu-macos t)
(load-theme 'cyberpunk t)


;; ============================================================
;; Markdown configuration
;; ============================================================

(require 'markdown-mode)

;; Enable inline LaTeX recognition.
(setq-default markdown-enable-math t)

;; Give math expressions the appearance of ordinary text.
(set-face-attribute 'markdown-math-face nil
                    :inherit 'default
                    :foreground 'unspecified
                    :background 'unspecified
                    :weight 'normal
                    :slant 'normal)


;; ============================================================
;; MyST: detect whether a position is inside a math directive
;; ============================================================

(defun my-myst-inside-math-directive-p (position)
  "Return non-nil if POSITION is inside a MyST math directive."

  (save-excursion
    (save-match-data
      (goto-char position)

      ;; Find the nearest preceding colon fence.
      (when (re-search-backward
             "^[ \t]*:\\{3,\\}.*$"
             nil t)

        ;; It must be an opening {math} directive.
        (looking-at
         "^[ \t]*:\\{3,\\}[ \t]*{math}\\(?:[ \t].*\\)?[ \t]*$")))))


;; ============================================================
;; MyST: protect math directives from Markdown italics
;; ============================================================

(defun my-myst-match-italic-around (original-function limit)
  "Prevent Markdown italics from being recognized inside MyST math."

  (let ((continue-search t)
        result)

    (while (and continue-search
                (funcall original-function limit))

      ;; Check the opening and closing italic delimiters.
      (if (or
           (and (match-beginning 2)
                (my-myst-inside-math-directive-p
                 (match-beginning 2)))

           (and (match-beginning 4)
                (my-myst-inside-math-directive-p
                 (match-beginning 4))))

          ;; Invalid Markdown italic match:
          ;; resume searching just beyond its opening delimiter.
          (goto-char
           (min limit
                (1+ (match-beginning 2))))

        ;; Valid Markdown italic match outside mathematics.
        (setq result t
              continue-search nil)))

    result))


;; Install the advice.
(advice-remove 'markdown-match-italic
               #'my-myst-match-italic-around)

(advice-add 'markdown-match-italic
            :around
            #'my-myst-match-italic-around)


;; ============================================================
;; MyST directive highlighting
;; ============================================================

(defconst my-myst-directive-keywords
  '(

    ;; Opening colon fence and directive name.
    ;; Supports namespaced names such as {proof:example}.
    ("^[ \t]*\\(:\\{3,\\}\\)[ \t]*\\({[[:alnum:]_:-]+}\\)\\(?:[ \t]+\\(.*\\)\\)?[ \t]*$"
     (1 font-lock-preprocessor-face t)
     (2 font-lock-keyword-face t)
     (3 font-lock-string-face t t))

    ;; Closing colon fence.
    ("^[ \t]*\\(:\\{3,\\}\\)[ \t]*$"
     (1 font-lock-preprocessor-face t))

    ;; Directive options.
    ("^[ \t]*\\(:[[:alnum:]_-]+:\\)\\(?:[ \t]+\\(.*\\)\\)?[ \t]*$"
     (1 font-lock-variable-name-face t)
     (2 font-lock-string-face t t))

    ))


;; ============================================================
;; Neutral appearance for inline math delimiters
;; ============================================================

(defconst my-myst-neutral-math-keywords
  '(
    (markdown-match-math-single
     (1 'default t)
     (3 'default t))

    (markdown-match-math-double
     (1 'default t)
     (3 'default t))

    (markdown-match-math-display
     (1 'default t)
     (4 'default t))
    ))


;; ============================================================
;; MyST Markdown setup
;; ============================================================

(defun my-myst-markdown-setup ()

  (setq-local markdown-enable-math t)

  ;; Highlight MyST directive boundaries.
  (font-lock-add-keywords
   nil
   my-myst-directive-keywords)

  ;; Keep inline math delimiters visually neutral.
  (font-lock-add-keywords
   nil
   my-myst-neutral-math-keywords
   'append)

  (font-lock-flush))


;; ============================================================
;; Activate for Markdown files
;; ============================================================

(add-hook 'markdown-mode-hook
          #'my-myst-markdown-setup)

(add-to-list 'auto-mode-alist
             '("\\.\\(?:md\\|markdown\\)\\'" . gfm-mode))

