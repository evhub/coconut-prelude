#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x79b782f0

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/LaTeX/Packages/Fancyhdr.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Packages.Fancyhdr (the HaTeX package): what's at the top and the
bottom of each page.

    applyHdrSettings(defaultHdrSettings._replace(centerHeader=textbf("My life")))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



from prelude.Text.LaTeX.Base.Class import command  #8 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import commS  #8 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inline  #8 (line in Coconut source)
from prelude.Text.LaTeX.Base.Commands import pagestyle  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Commands import thePage  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Commands import usepackage  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import FixArg  #10 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #10 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #10 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Measure  #10 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import Pt  #10 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXComm  #10 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import rendertex  #11 (line in Coconut source)


#: fancyhdr :: PackageName
fancyhdr = "fancyhdr"  #15 (line in Coconut source)

#: lhead, chead, ... :: LaTeXC l => l -> l
lhead = command("lhead")  #18 (line in Coconut source)
chead = command("chead")  #19 (line in Coconut source)
rhead = command("rhead")  #20 (line in Coconut source)
lfoot = command("lfoot")  #21 (line in Coconut source)
cfoot = command("cfoot")  #22 (line in Coconut source)
rfoot = command("rfoot")  #23 (line in Coconut source)

#: fancy :: PageStyle
fancy = "fancy"  #26 (line in Coconut source)


class HdrSettings(_coconut.NamedTuple("HdrSettings", [("leftHeader", 'Inline'), ("centerHeader", 'Inline'), ("rightHeader", 'Inline'), ("leftFooter", 'Inline'), ("centerFooter", 'Inline'), ("rightFooter", 'Inline'), ("headRuleWidth", 'Measure'), ("footRuleWidth", 'Measure')])):  #29 (line in Coconut source)
    """
    data HdrSettings = HdrSettings {leftHeader, centerHeader, rightHeader, leftFooter, centerFooter,
                                    rightFooter :: LaTeX, headRuleWidth, footRuleWidth :: Measure}
    """  #42 (line in Coconut source)


    #: defaultHdrSettings :: HdrSettings -- a line at the top, and the page's number at the bottom
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('leftHeader', 'centerHeader', 'rightHeader', 'leftFooter', 'centerFooter', 'rightFooter', 'headRuleWidth', 'footRuleWidth')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        leftHeader: Inline  #29 (line in Coconut source)
        centerHeader: Inline  #29 (line in Coconut source)
        rightHeader: Inline  #29 (line in Coconut source)
        leftFooter: Inline  #29 (line in Coconut source)
        centerFooter: Inline  #29 (line in Coconut source)
        rightFooter: Inline  #29 (line in Coconut source)
        headRuleWidth: Measure  #29 (line in Coconut source)
        footRuleWidth: Measure  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (leftHeader, centerHeader, rightHeader, leftFooter, centerFooter, rightFooter, headRuleWidth, footRuleWidth,) = _coconut.data_field_getters(8)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('leftHeader', 'centerHeader', 'rightHeader', 'leftFooter', 'centerFooter', 'rightFooter', 'headRuleWidth', 'footRuleWidth'))  #29 (line in Coconut source)

defaultHdrSettings = HdrSettings("", "", "", "", thePage, "", Pt(0.4), Pt(0))  #46 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def applyHdrSettings(settings: HdrSettings) -> LaTeX:  #49 (line in Coconut source)
    """
    applyHdrSettings :: LaTeXC l => HdrSettings -> l
    -- uses the package with these settings
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(joined)([  #54 (line in Coconut source)
        usepackage([], fancyhdr),  #55 (line in Coconut source)
        pagestyle(fancy),  #56 (line in Coconut source)
        lhead(settings.leftHeader),  #57 (line in Coconut source)
        chead(settings.centerHeader),  #58 (line in Coconut source)
        rhead(settings.rightHeader),  #59 (line in Coconut source)
        lfoot(settings.leftFooter),  #60 (line in Coconut source)
        cfoot(settings.centerFooter),  #61 (line in Coconut source)
        rfoot(settings.rightFooter),  #62 (line in Coconut source)
        renewheadrulewidth(settings.headRuleWidth),  #63 (line in Coconut source)
        renewfootrulewidth(settings.footRuleWidth)])  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyHdrSettings)  #49 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _renewed(name: str, width: Measure) -> LaTeX:  #68 (line in Coconut source)
    return _coconut_tail_call_of(TeXComm)(  #68 (line in Coconut source)
        "renewcommand", (FixArg(commS(name)), FixArg(rendertex(width))))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_renewed)  #68 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def renewheadrulewidth(width: Measure) -> LaTeX:  #73 (line in Coconut source)
    """
    renewheadrulewidth :: LaTeXC l => Measure -> l
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(_renewed)("headrulewidth", width)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renewheadrulewidth)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def renewfootrulewidth(width: Measure) -> LaTeX:  #80 (line in Coconut source)
    """
    renewfootrulewidth :: LaTeXC l => Measure -> l
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(_renewed)("footrulewidth", width)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renewfootrulewidth)  #80 (line in Coconut source)


__all__ = [  #87 (line in Coconut source)
    "applyHdrSettings",  #88 (line in Coconut source)
    "cfoot",  #89 (line in Coconut source)
    "chead",  #90 (line in Coconut source)
    "defaultHdrSettings",  #91 (line in Coconut source)
    "fancy",  #92 (line in Coconut source)
    "fancyhdr",  #93 (line in Coconut source)
    "HdrSettings",  #94 (line in Coconut source)
    "lfoot",  #95 (line in Coconut source)
    "lhead",  #96 (line in Coconut source)
    "renewfootrulewidth",  #97 (line in Coconut source)
    "renewheadrulewidth",  #98 (line in Coconut source)
    "rfoot",  #99 (line in Coconut source)
    "rhead"]  #100 (line in Coconut source)
