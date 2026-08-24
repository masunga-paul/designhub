from fasthtml.common import *

def FormLabel(text: str, icon=None, required: bool = False, optional: bool = False):
    """
    Standardized modern form label with Raleway typography, Lucide icon, 
    and crisp required/optional badges.
    """
    children = []
    if icon:
        children.append(icon)
    
    children.append(Span(text, cls="font-heading font-bold text-xs uppercase tracking-wider text-slate-200 dark:text-slate-800"))
    
    if required:
        children.append(
            Span("Required", cls="text-[9px] font-black text-rose-400 dark:text-rose-600 bg-rose-950/60 dark:bg-rose-50 px-2 py-0.5 rounded-full border border-rose-800 dark:border-rose-200 uppercase tracking-widest ml-auto font-heading")
        )
    elif optional:
        children.append(
            Span("Optional", cls="text-[9px] font-bold text-slate-500 dark:text-slate-400 bg-slate-800 dark:bg-slate-100 px-2 py-0.5 rounded-full uppercase tracking-widest ml-auto font-heading")
        )
        
    return Label(
        *children,
        cls="flex items-center gap-2 mb-2 w-full"
    )

def FormFieldError(error_msg: str = ""):
    """
    Inline field validation error message rendered directly below input element.
    """
    if not error_msg:
        return ""
    return P(
        NotStr('<svg class="w-3.5 h-3.5 text-rose-500 flex-shrink-0 mt-0.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 8v4m0 4h.01M21 12a9 9 0 11-18 0 9 9 0 0118 0z"/></svg>'),
        Span(error_msg, cls="text-[11px] font-bold text-rose-400 dark:text-rose-600 leading-tight"),
        cls="flex items-start gap-1.5 mt-1.5 font-medium animate-pulse"
    )

def StyledInput(type="text", name="", value="", placeholder="", error_msg="", cls="", **kwargs):
    """
    Styled input field. Base: Dark gradients mode; dark: White gradients mode.
    """
    border_cls = "border-rose-500 dark:border-rose-500 ring-2 ring-rose-500/20" if error_msg else "border-slate-700 dark:border-slate-200 focus:ring-2 focus:ring-sky-500 focus:border-sky-500"
    default_cls = f"w-full px-4 py-3 rounded-xl border bg-slate-900 dark:bg-white text-white dark:text-slate-900 text-xs font-medium outline-none transition-all shadow-sm placeholder:text-slate-500 dark:placeholder:text-slate-400 {border_cls}"
    combined_cls = f"{default_cls} {cls}".strip()
    
    return Div(
        Input(type=type, name=name, value=value, placeholder=placeholder, cls=combined_cls, **kwargs),
        FormFieldError(error_msg),
        cls="w-full"
    )

def StyledSelect(*options, name="", error_msg="", cls="", **kwargs):
    """
    Styled select dropdown. Base: Dark gradients mode; dark: White gradients mode.
    """
    border_cls = "border-rose-500 dark:border-rose-500 ring-2 ring-rose-500/20" if error_msg else "border-slate-700 dark:border-slate-200 focus:ring-2 focus:ring-sky-500 focus:border-sky-500"
    default_cls = f"w-full px-4 py-3 rounded-xl border bg-slate-900 dark:bg-white text-white dark:text-slate-900 text-xs font-medium outline-none transition-all shadow-sm cursor-pointer {border_cls}"
    combined_cls = f"{default_cls} {cls}".strip()
    
    return Div(
        Select(*options, name=name, cls=combined_cls, **kwargs),
        FormFieldError(error_msg),
        cls="w-full"
    )

def StyledTextarea(content="", name="", rows="4", placeholder="", error_msg="", cls="", **kwargs):
    """
    Styled textarea field. Base: Dark gradients mode; dark: White gradients mode.
    """
    border_cls = "border-rose-500 dark:border-rose-500 ring-2 ring-rose-500/20" if error_msg else "border-slate-700 dark:border-slate-200 focus:ring-2 focus:ring-sky-500 focus:border-sky-500"
    default_cls = f"w-full px-4 py-3 rounded-xl border bg-slate-900 dark:bg-white text-white dark:text-slate-900 text-xs font-medium outline-none transition-all shadow-sm placeholder:text-slate-500 dark:placeholder:text-slate-400 leading-relaxed {border_cls}"
    combined_cls = f"{default_cls} {cls}".strip()
    
    return Div(
        Textarea(content, name=name, rows=rows, placeholder=placeholder, cls=combined_cls, **kwargs),
        FormFieldError(error_msg),
        cls="w-full"
    )
