#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe76d3f95

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Commonmark/Html.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Html: documents as HTML.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
from urllib.parse import quote as _quote  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.Commonmark.Entity import lookupEntity  #9 (line in Coconut source)
from prelude.Commonmark.Types import Attribute  #10 (line in Coconut source)
from prelude.Commonmark.Types import Attributes  #10 (line in Coconut source)
from prelude.Commonmark.Types import BulletList  #10 (line in Coconut source)
from prelude.Commonmark.Types import Decimal  #10 (line in Coconut source)
from prelude.Commonmark.Types import Format  #10 (line in Coconut source)
from prelude.Commonmark.Types import ListSpacing  #10 (line in Coconut source)
from prelude.Commonmark.Types import ListType  #10 (line in Coconut source)
from prelude.Commonmark.Types import LowerAlpha  #10 (line in Coconut source)
from prelude.Commonmark.Types import LowerRoman  #10 (line in Coconut source)
from prelude.Commonmark.Types import OrderedList  #10 (line in Coconut source)
from prelude.Commonmark.Types import SourceRange  #10 (line in Coconut source)
from prelude.Commonmark.Types import TightList  #10 (line in Coconut source)
from prelude.Commonmark.Types import UpperAlpha  #10 (line in Coconut source)
from prelude.Commonmark.Types import UpperRoman  #10 (line in Coconut source)
from prelude.Commonmark.Types import prettyRange  #10 (line in Coconut source)


class _coconut_union_Html(_coconut.union_base):  #29 (line in Coconut source)
    """
    data Html a
    -- the HTML of (part of) a document. Parsing to RangedHtml instead also
    --  gives where each thing is in the source, in data-sourcepos attributes
    --  (Haskell has Html () and Html SourceRange)
    """  #35 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HtmlElement], _coconut.typing.Type[HtmlText], _coconut.typing.Type[HtmlRaw], _coconut.typing.Type[HtmlConcat], _coconut.typing.Type[HtmlNull]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Html]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('HtmlElement', 'HtmlText', 'HtmlRaw', 'HtmlConcat', 'HtmlNull')  #29 (line in Coconut source)

    if TYPE_CHECKING:  #42 (line in Coconut source)
        def __mappend__(self: Html, other: Html) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Html', "return": 'Html'}, classdict=_coconut.locals())  #42 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
            if TYPE_CHECKING:  #42 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #42 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
                if TYPE_CHECKING:  #44 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #44 (line in Coconut source)
                    other = _coconut_sentinel  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, HtmlNull):  #44 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is HtmlNull and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, HtmlNull, 'HtmlNull', 0)  #44 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_1  #44 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    other = _coconut_match_set_name_other  #44 (line in Coconut source)

                    return other  #44 (line in Coconut source)

            if not _coconut_match_check_0:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #45 (line in Coconut source)
                if TYPE_CHECKING:  #45 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                    _coconut_match_set_name_html = _coconut_sentinel  #45 (line in Coconut source)
                    html = _coconut_sentinel  #45 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("html" not in _coconut_match_kwargs):  #45 (line in Coconut source)
                    _coconut_match_set_name_html = _coconut_match_args[0]  #45 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, HtmlNull):  #45 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is HtmlNull and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, HtmlNull, 'HtmlNull', 0)  #45 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    html = _coconut_match_set_name_html  #45 (line in Coconut source)

                    return html  #45 (line in Coconut source)

            if not _coconut_match_check_0:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
                if TYPE_CHECKING:  #46 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                    _coconut_match_set_name_html = _coconut_sentinel  #46 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #46 (line in Coconut source)
                    html = _coconut_sentinel  #46 (line in Coconut source)
                    other = _coconut_sentinel  #46 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("html" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("html")  #46 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #46 (line in Coconut source)
                    _coconut_match_set_name_html = _coconut_match_temp_5  #46 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_6  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    html = _coconut_match_set_name_html  #46 (line in Coconut source)
                    other = _coconut_match_set_name_other  #46 (line in Coconut source)

                    return HtmlConcat(html, other)  #46 (line in Coconut source)


            if _coconut_match_check_0 is False:  #42 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




    @staticmethod  #48 (line in Coconut source)
    def __mempty__() -> Html:  #49 (line in Coconut source)
        return HtmlNull()  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __str__(self: Html) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
        return _coconut_tail_call_of(renderHtml)(self)  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __show__(self: Html) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
        return _coconut_tail_call_of(renderHtml)(self)  #53 (line in Coconut source)


    def __toPlainText__(self: Html) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
        return "".join(_plain_texts((self, ()), ()))  #55 (line in Coconut source)


    def __addAttributes__(self: Html, attributes: _coconut.typing.Sequence[Attribute]) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)
        return reduce(lambda html, attribute: addAttribute(attribute, html), reversed(attributes), self)  #58 (line in Coconut source)

# IsInline:


    @staticmethod  #62 (line in Coconut source)
    def __lineBreak__() -> Html:  #63 (line in Coconut source)
        return HtmlConcat(htmlInline("br", None), _nl)  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __softBreak__() -> Html:  #66 (line in Coconut source)
        return _nl  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    def __inlineText__(text: str) -> Html:  #69 (line in Coconut source)
        return HtmlText(text)  #69 (line in Coconut source)


    @staticmethod  #71 (line in Coconut source)
    def __escapedChar__(char: str) -> Html:  #72 (line in Coconut source)
        return HtmlText(char)  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __entity__(text: str) -> Html:  #75 (line in Coconut source)
        _coconut_case_match_to_0 = lookupEntity(text[1:])  #75 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_match_set_name_chars = _coconut_sentinel  #76 (line in Coconut source)
            chars = _coconut_sentinel  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just):  #76 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #76 (line in Coconut source)
                _coconut_match_set_name_chars = _coconut_match_temp_7[0]  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_0:  #76 (line in Coconut source)
            chars = _coconut_match_set_name_chars  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            return HtmlText(chars)  #76 (line in Coconut source)
        return HtmlRaw(text)  #77 (line in Coconut source)


    @staticmethod  #79 (line in Coconut source)
    @_coconut_tco  #80 (line in Coconut source)
    def __code__(text: str) -> Html:  #80 (line in Coconut source)
        return _coconut_tail_call_of(htmlInline)("code", HtmlText(text))  #80 (line in Coconut source)


    @staticmethod  #82 (line in Coconut source)
    def __rawInline__(form: Format, text: str) -> Html:  #83 (line in Coconut source)
        return HtmlRaw(text) if form == Format("html") else HtmlNull()  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __emph__(self: Html) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
        return _coconut_tail_call_of(htmlInline)("em", self)  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __strong__(self: Html) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
        return _coconut_tail_call_of(htmlInline)("strong", self)  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __link__(self: Html, target: str, title: str) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)
        return _coconut_tail_call_of(_element)(False, "a", (("href", escapeURI(target)), *_title(title)), self)  #91 (line in Coconut source)


    @_coconut_tco  #93 (line in Coconut source)
    def __image__(self: Html, source: str, title: str) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #93 (line in Coconut source)
        return _coconut_tail_call_of(_element)(  #94 (line in Coconut source)
            False, "img", (("src", escapeURI(source)), ("alt", self.__toPlainText__()), *_title(title)), None)  #95 (line in Coconut source)

# IsBlock:


    @staticmethod  #100 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def __paragraph__(inlines: Html) -> Html:  #101 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)("p", inlines)  #101 (line in Coconut source)


    @staticmethod  #103 (line in Coconut source)
    def __plain__(inlines: Html) -> Html:  #104 (line in Coconut source)
        return HtmlConcat(inlines, _nl)  #104 (line in Coconut source)


    @staticmethod  #106 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def __thematicBreak__() -> Html:  #107 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)("hr", None)  #107 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def __blockQuote__(self: Html) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)("blockquote", _nl.__mappend__(self))  #109 (line in Coconut source)


    @staticmethod  #111 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def __codeBlock__(info: str, text: str) -> Html:  #112 (line in Coconut source)
        _coconut_where_lang_0 = (("class", "language-" + info.split()[0]),) if info.strip() and not info[0].isspace() else ()  #114 (line in Coconut source)

        return _coconut_tail_call_of(htmlBlock)("pre", _element(False, "code", _coconut_where_lang_0, HtmlText(text)))  #113 (line in Coconut source)


    @staticmethod  #116 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def __heading__(level: int, inlines: Html) -> Html:  #117 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)(f"h{level}" if 1 <= level <= 6 else "p", inlines)  #118 (line in Coconut source)


    @staticmethod  #120 (line in Coconut source)
    def __rawBlock__(form: Format, text: str) -> Html:  #121 (line in Coconut source)
        return HtmlRaw(text) if form == Format("html") else HtmlNull()  #122 (line in Coconut source)


    @staticmethod  #124 (line in Coconut source)
    def __referenceLinkDefinition__(_name: str, _target: (_coconut.typing.Tuple[str, str])) -> Html:  #125 (line in Coconut source)
        return HtmlNull()  #125 (line in Coconut source)


    @staticmethod  #127 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def __listOf__(listType: ListType, spacing: ListSpacing, items: T.List[Html]) -> Html:  #128 (line in Coconut source)
        _coconut_where_tag_0, _coconut_where_attributes_0 = _list_tag(listType)  #130 (line in Coconut source)
        _coconut_where_contents_0 = [  #131 (line in Coconut source)
            htmlBlock("li", item if spacing == TightList() else _nl.__mappend__(item)) for item in items]  #132 (line in Coconut source)


        return _coconut_tail_call_of(_element)(True, _coconut_where_tag_0, _coconut_where_attributes_0, reduce(lambda html, item: html.__mappend__(item), _coconut_where_contents_0, _nl))  #129 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Html'))(_coconut_union_Html)  #29 (line in Coconut source)
class HtmlElement(_coconut_union_Html, _coconut.typing.NamedTuple("HtmlElement", [("isBlock", 'bool'), ("tag", 'str'), ("attributes", 'Attributes'), ("contents", '_coconut.typing.Optional[Html]')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('isBlock', 'tag', 'attributes', 'contents')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        isBlock: bool  #36 (line in Coconut source)
        tag: str  #36 (line in Coconut source)
        attributes: Attributes  #36 (line in Coconut source)
        contents: _coconut.typing.Optional[Html]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isBlock, tag, attributes, contents,) = _coconut.data_field_getters(4)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isBlock', 'tag', 'attributes', 'contents'))  #36 (line in Coconut source)
class HtmlText(_coconut_union_Html, _coconut.typing.NamedTuple("HtmlText", [("text", 'str')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('text',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        text: str  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #37 (line in Coconut source)
class HtmlRaw(_coconut_union_Html, _coconut.typing.NamedTuple("HtmlRaw", [("text", 'str')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('text',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        text: str  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #38 (line in Coconut source)
class HtmlConcat(_coconut_union_Html, _coconut.typing.NamedTuple("HtmlConcat", [("left", 'Html'), ("right", 'Html')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('left', 'right')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        left: Html  #39 (line in Coconut source)
        right: Html  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #39 (line in Coconut source)
class HtmlNull(_coconut_union_Html, _coconut.collections.namedtuple("HtmlNull", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    Html = HtmlElement | HtmlText | HtmlRaw | HtmlConcat | HtmlNull  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_Html.__union_variants__ = (HtmlElement, HtmlText, HtmlRaw, HtmlConcat, HtmlNull)  #29 (line in Coconut source)
    _coconut_union_Html.__union__ = _coconut_union_Html  #29 (line in Coconut source)
    Html = _coconut_union_Html  #29 (line in Coconut source)

class RangedHtml(T.cast(T.Any, Html)):  #136 (line in Coconut source)
    """
    type RangedHtml = Html SourceRange
    -- to parse to: Html with where each thing is in the source
    """  #140 (line in Coconut source)

    @staticmethod  #142 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def __ranged__(positions: SourceRange, html: Html) -> Html:  #143 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(("data-sourcepos", prettyRange(positions)), html)  #144 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #144 (line in Coconut source)

_nl: Html = HtmlRaw("\n")  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)

_enumerators: T.Dict[T.Any, Attributes] = {  #149 (line in Coconut source)
    Decimal(): (),  #150 (line in Coconut source)
    UpperAlpha(): (("type", "A"),),  #151 (line in Coconut source)
    LowerAlpha(): (("type", "a"),),  #152 (line in Coconut source)
    UpperRoman(): (("type", "I"),),  #153 (line in Coconut source)
    LowerRoman(): (("type", "i"),)}  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)


if TYPE_CHECKING:  #158 (line in Coconut source)
    def _list_tag(listType: ListType) -> (_coconut.typing.Tuple[str, Attributes]):  #158 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #158 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(listType: ListType) -> None:  #158 (line in Coconut source)
        if _coconut.isinstance(listType, _coconut.unhandled_data_type(BulletList, 1)[0] or BulletList) or _coconut.isinstance(listType, _coconut.unhandled_data_type(OrderedList, 3)[0] or OrderedList):  #158 (line in Coconut source)
            pass  #158 (line in Coconut source)
        else:  #158 (line in Coconut source)
            _coconut.match_must_be_total(listType)  #158 (line in Coconut source)

else:  #158 (line in Coconut source)
    @_coconut_match_params('1 listType', {"listType": 'ListType', "return": '(_coconut.typing.Tuple[str, Attributes])'})  #158 (line in Coconut source)
    def _list_tag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #158 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        if not _coconut_match_check_1:  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, BulletList):  #160 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)

                return ("ul", ())  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_enumerator = _coconut_sentinel  #161 (line in Coconut source)
                start = _coconut_sentinel  #161 (line in Coconut source)
                enumerator = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, OrderedList):  #161 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_11[0]  #161 (line in Coconut source)
                        _coconut_match_set_name_enumerator = _coconut_match_temp_11[1]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                start = _coconut_match_set_name_start  #161 (line in Coconut source)
                enumerator = _coconut_match_set_name_enumerator  #161 (line in Coconut source)

                return ("ol", ((("start", str(start)),) if start != 1 else ()) + _enumerators[enumerator])  #162 (line in Coconut source)



        if _coconut_match_check_1 is False:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _list_tag:', _coconut_match_args, _coconut_match_kwargs)  #158 (line in Coconut source)




def _title(title: str) -> Attributes:  #165 (line in Coconut source)
    return (("title", title),) if title else ()  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_title)  #165 (line in Coconut source)


def _element(isBlock: bool, tag: str, attributes: Attributes, contents: _coconut.typing.Optional[Html]) -> Html:  #168 (line in Coconut source)
    return HtmlElement(isBlock, tag, attributes, contents)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element)  #168 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def htmlInline(tag: str, contents: _coconut.typing.Optional[Html]) -> Html:  #172 (line in Coconut source)
    """
    htmlInline :: Text -> Maybe (Html a) -> Html a
    -- an element, whose contents are None if it can't have any (<br />)
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_element)(False, tag, (), contents)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlInline)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def htmlBlock(tag: str, contents: _coconut.typing.Optional[Html]) -> Html:  #180 (line in Coconut source)
    """
    htmlBlock :: Text -> Maybe (Html a) -> Html a
    -- an element with a line of its own
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_element)(True, tag, (), contents)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlBlock)  #180 (line in Coconut source)


def htmlText(text: str) -> Html:  #188 (line in Coconut source)
    """
    htmlText :: Text -> Html a
    """  #191 (line in Coconut source)
    return HtmlText(text)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlText)  #188 (line in Coconut source)


def htmlRaw(text: str) -> Html:  #195 (line in Coconut source)
    """
    htmlRaw :: Text -> Html a
    -- text that's HTML already
    """  #199 (line in Coconut source)
    return HtmlRaw(text)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlRaw)  #195 (line in Coconut source)


if TYPE_CHECKING:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def addAttribute(attribute: Attribute, html: Html) -> Html:  #203 (line in Coconut source)
        """
    addAttribute :: Attribute -> Html a -> Html a
    -- to an element, or a <span> of some text. A second class goes before the
    --  first, and any other attribute is only added if it isn't there yet. One
    --  that HTML doesn't have gets "data-" before its name
    """  #203 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    @_coconut_match_params('1 attribute, html', {"attribute": 'Attribute', "html": 'Html', "return": 'Html'})  #209 (line in Coconut source)
    def addAttribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
        """
    addAttribute :: Attribute -> Html a -> Html a
    -- to an element, or a <span> of some text. A second class goes before the
    --  first, and any other attribute is only added if it isn't there yet. One
    --  that HTML doesn't have gets "data-" before its name
    """  #203 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #203 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)

        if TYPE_CHECKING:  #203 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #203 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #203 (line in Coconut source)
        if not _coconut_match_check_2:  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #211 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #211 (line in Coconut source)
                _coconut_match_set_name_isBlock = _coconut_sentinel  #211 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_sentinel  #211 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #211 (line in Coconut source)
                _coconut_match_set_name_contents = _coconut_sentinel  #211 (line in Coconut source)
                name = _coconut_sentinel  #211 (line in Coconut source)
                value = _coconut_sentinel  #211 (line in Coconut source)
                isBlock = _coconut_sentinel  #211 (line in Coconut source)
                tag = _coconut_sentinel  #211 (line in Coconut source)
                attributes = _coconut_sentinel  #211 (line in Coconut source)
                contents = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut_match_args_len == 2:  #211 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #211 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #211 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2) and (_coconut.isinstance(_coconut_match_temp_13, HtmlElement)):  #211 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_12[0]  #211 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_12[1]  #211 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is HtmlElement and _coconut.len(_coconut_match_temp_13) == 4 else _coconut_match_data_fields(_coconut_match_temp_13, HtmlElement, 'HtmlElement', 4)  #211 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #211 (line in Coconut source)
                        _coconut_match_set_name_isBlock = _coconut_match_temp_14[0]  #211 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_14[1]  #211 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_14[2]  #211 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_14[3]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_2 = True  #211 (line in Coconut source)
            if _coconut_match_check_2:  #211 (line in Coconut source)
                name = _coconut_match_set_name_name  #211 (line in Coconut source)
                value = _coconut_match_set_name_value  #211 (line in Coconut source)
                isBlock = _coconut_match_set_name_isBlock  #211 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #211 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #211 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #211 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #211 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addAttribute:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)

                return HtmlElement(isBlock, tag, _with_attribute(_attribute_name(name), value, attributes), contents)  #212 (line in Coconut source)

        if not _coconut_match_check_2:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #213 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #213 (line in Coconut source)
                _coconut_match_set_name_html = _coconut_sentinel  #213 (line in Coconut source)
                name = _coconut_sentinel  #213 (line in Coconut source)
                value = _coconut_sentinel  #213 (line in Coconut source)
                html = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("html" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("html")  #213 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2) and (_coconut.isinstance(_coconut_match_temp_16, HtmlText)):  #213 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_15[0]  #213 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_15[1]  #213 (line in Coconut source)
                    _coconut_match_set_name_html = _coconut_match_temp_16  #213 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is HtmlText and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, HtmlText, 'HtmlText', 1)  #213 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #213 (line in Coconut source)
                        if not _coconut_match_kwargs:  #213 (line in Coconut source)
                            _coconut_match_check_2 = True  #213 (line in Coconut source)
            if _coconut_match_check_2:  #213 (line in Coconut source)
                name = _coconut_match_set_name_name  #213 (line in Coconut source)
                value = _coconut_match_set_name_value  #213 (line in Coconut source)
                html = _coconut_match_set_name_html  #213 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #213 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addAttribute:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)

                return _coconut_tail_call_of(_element)(False, "span", ((_attribute_name(name), value),), html)  #214 (line in Coconut source)

        if not _coconut_match_check_2:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #215 (line in Coconut source)
                _coconut_match_set_name_html = _coconut_sentinel  #215 (line in Coconut source)
                html = _coconut_sentinel  #215 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("html" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("html")  #215 (line in Coconut source)
                _coconut_match_set_name_html = _coconut_match_temp_18  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_2 = True  #215 (line in Coconut source)
            if _coconut_match_check_2:  #215 (line in Coconut source)
                html = _coconut_match_set_name_html  #215 (line in Coconut source)

                return html  #215 (line in Coconut source)



        if _coconut_match_check_2 is False:  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addAttribute:', _coconut_match_args, _coconut_match_kwargs)  #203 (line in Coconut source)




def _attribute_name(name: str) -> str:  #218 (line in Coconut source)
    return name if name in _attributes or name.startswith("data-") else "data-" + name  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute_name)  #218 (line in Coconut source)


def _with_attribute(name: str, value: str, attributes: Attributes) -> Attributes:  #222 (line in Coconut source)
    _coconut_where_old_0 = dict(attributes).get(name)  #224 (line in Coconut source)
    _coconut_where_new_0 = value if _coconut_where_old_0 is None else f"{value} {_coconut_where_old_0}" if name == "class" else _coconut_where_old_0  #225 (line in Coconut source)


# Rendering, with a stack of what's still to come instead of Python's:


    return ((name, _coconut_where_new_0), *(attribute for attribute in attributes if attribute[0] != name))  #223 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_attribute)  #222 (line in Coconut source)


def _opening(tag: str, attributes: Attributes) -> str:  #231 (line in Coconut source)
    return "<" + tag + "".join((f' {name}="{escapeHtml(value)}"' for name, value in attributes))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opening)  #231 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def _rendered(todo: T.Any, done: T.Any) -> T.Any:  #235 (line in Coconut source)
    while True:  #235 (line in Coconut source)
        _coconut_case_match_to_1 = todo  #236 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #237 (line in Coconut source)
        if TYPE_CHECKING:  #237 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #237 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #237 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #237 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #237 (line in Coconut source)
            left = _coconut_sentinel  #237 (line in Coconut source)
            right = _coconut_sentinel  #237 (line in Coconut source)
            rest = _coconut_sentinel  #237 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #237 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_case_match_to_1[0]  #237 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #237 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_19, HtmlConcat):  #237 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is HtmlConcat and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, HtmlConcat, 'HtmlConcat', 2)  #237 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #237 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_20[0]  #237 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_20[1]  #237 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #237 (line in Coconut source)
        if _coconut_case_match_check_1:  #237 (line in Coconut source)
            left = _coconut_match_set_name_left  #237 (line in Coconut source)
            right = _coconut_match_set_name_right  #237 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #237 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #237 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlConcat(left, right), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #237 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #237 (line in Coconut source)
            try:  #238 (line in Coconut source)
                _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #238 (line in Coconut source)
            except _coconut.NameError:  #238 (line in Coconut source)
                _coconut_tre_check_0 = False  #238 (line in Coconut source)
            if _coconut_tre_check_0:  #238 (line in Coconut source)
                (todo, done,) = ((left, (right, rest)), done,)  #238 (line in Coconut source)
                continue  #238 (line in Coconut source)
            else:  #238 (line in Coconut source)
                return _coconut_tail_call_of(_rendered)((left, (right, rest)), done)  #238 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #239 (line in Coconut source)
            if not TYPE_CHECKING:  #239 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence)) else -1  #239 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #239 (line in Coconut source)
                if TYPE_CHECKING:  #239 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #239 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #239 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #239 (line in Coconut source)
                    text = _coconut_sentinel  #239 (line in Coconut source)
                    rest = _coconut_sentinel  #239 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #239 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_case_match_to_1[0]  #239 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #239 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, HtmlText):  #239 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is HtmlText and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, HtmlText, 'HtmlText', 1)  #239 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #239 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_22[0]  #239 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #239 (line in Coconut source)
                if _coconut_case_match_check_1:  #239 (line in Coconut source)
                    text = _coconut_match_set_name_text  #239 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #239 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #239 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlText(text), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #239 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #239 (line in Coconut source)
                try:  #240 (line in Coconut source)
                    _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #240 (line in Coconut source)
                except _coconut.NameError:  #240 (line in Coconut source)
                    _coconut_tre_check_0 = False  #240 (line in Coconut source)
                if _coconut_tre_check_0:  #240 (line in Coconut source)
                    (todo, done,) = (rest, (escapeHtml(text), done),)  #240 (line in Coconut source)
                    continue  #240 (line in Coconut source)
                else:  #240 (line in Coconut source)
                    return _coconut_tail_call_of(_rendered)(rest, (escapeHtml(text), done))  #240 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #241 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #241 (line in Coconut source)
                if TYPE_CHECKING:  #241 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #241 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #241 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #241 (line in Coconut source)
                    text = _coconut_sentinel  #241 (line in Coconut source)
                    rest = _coconut_sentinel  #241 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #241 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_case_match_to_1[0]  #241 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #241 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, HtmlRaw):  #241 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is HtmlRaw and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, HtmlRaw, 'HtmlRaw', 1)  #241 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #241 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_24[0]  #241 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #241 (line in Coconut source)
                if _coconut_case_match_check_1:  #241 (line in Coconut source)
                    text = _coconut_match_set_name_text  #241 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #241 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #241 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlRaw(text), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #241 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #241 (line in Coconut source)
                try:  #242 (line in Coconut source)
                    _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #242 (line in Coconut source)
                except _coconut.NameError:  #242 (line in Coconut source)
                    _coconut_tre_check_0 = False  #242 (line in Coconut source)
                if _coconut_tre_check_0:  #242 (line in Coconut source)
                    (todo, done,) = (rest, (text, done),)  #242 (line in Coconut source)
                    continue  #242 (line in Coconut source)
                else:  #242 (line in Coconut source)
                    return _coconut_tail_call_of(_rendered)(rest, (text, done))  #242 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #243 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #243 (line in Coconut source)
                if TYPE_CHECKING:  #243 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #243 (line in Coconut source)
                    _coconut_match_set_name_isBlock = _coconut_sentinel  #243 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_sentinel  #243 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_sentinel  #243 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #243 (line in Coconut source)
                    isBlock = _coconut_sentinel  #243 (line in Coconut source)
                    tag = _coconut_sentinel  #243 (line in Coconut source)
                    attributes = _coconut_sentinel  #243 (line in Coconut source)
                    rest = _coconut_sentinel  #243 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #243 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_case_match_to_1[0]  #243 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #243 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, HtmlElement):  #243 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is HtmlElement and _coconut.len(_coconut_match_temp_25) == 4 else _coconut_match_data_fields(_coconut_match_temp_25, HtmlElement, 'HtmlElement', 4)  #243 (line in Coconut source)
                        if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_26[3] is None):  #243 (line in Coconut source)
                            _coconut_match_set_name_isBlock = _coconut_match_temp_26[0]  #243 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_26[1]  #243 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_26[2]  #243 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #243 (line in Coconut source)
                if _coconut_case_match_check_1:  #243 (line in Coconut source)
                    isBlock = _coconut_match_set_name_isBlock  #243 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #243 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #243 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #243 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #243 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlElement(isBlock, tag, attributes, None), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #243 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #243 (line in Coconut source)
                try:  #244 (line in Coconut source)
                    _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #244 (line in Coconut source)
                except _coconut.NameError:  #244 (line in Coconut source)
                    _coconut_tre_check_0 = False  #244 (line in Coconut source)
                if _coconut_tre_check_0:  #244 (line in Coconut source)
                    (todo, done,) = (rest, (_opening(tag, attributes) + (" />\n" if isBlock else " />"), done),)  #244 (line in Coconut source)
                    continue  #244 (line in Coconut source)
                else:  #244 (line in Coconut source)
                    return _coconut_tail_call_of(_rendered)(rest, (_opening(tag, attributes) + (" />\n" if isBlock else " />"), done))  #244 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #245 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #245 (line in Coconut source)
                if TYPE_CHECKING:  #245 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #245 (line in Coconut source)
                    _coconut_match_set_name_isBlock = _coconut_sentinel  #245 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut_sentinel  #245 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_sentinel  #245 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut_sentinel  #245 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #245 (line in Coconut source)
                    isBlock = _coconut_sentinel  #245 (line in Coconut source)
                    tag = _coconut_sentinel  #245 (line in Coconut source)
                    attributes = _coconut_sentinel  #245 (line in Coconut source)
                    contents = _coconut_sentinel  #245 (line in Coconut source)
                    rest = _coconut_sentinel  #245 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #245 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_case_match_to_1[0]  #245 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #245 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, HtmlElement):  #245 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is HtmlElement and _coconut.len(_coconut_match_temp_27) == 4 else _coconut_match_data_fields(_coconut_match_temp_27, HtmlElement, 'HtmlElement', 4)  #245 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #245 (line in Coconut source)
                            _coconut_match_set_name_isBlock = _coconut_match_temp_28[0]  #245 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_28[1]  #245 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_28[2]  #245 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_28[3]  #245 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #245 (line in Coconut source)
                if _coconut_case_match_check_1:  #245 (line in Coconut source)
                    isBlock = _coconut_match_set_name_isBlock  #245 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #245 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #245 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #245 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #245 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #245 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlElement(isBlock, tag, attributes, contents), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #245 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #245 (line in Coconut source)
                ending = HtmlRaw(f"</{tag}>\n" if isBlock else f"</{tag}>")  #246 (line in Coconut source)
                try:  #247 (line in Coconut source)
                    _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #247 (line in Coconut source)
                except _coconut.NameError:  #247 (line in Coconut source)
                    _coconut_tre_check_0 = False  #247 (line in Coconut source)
                if _coconut_tre_check_0:  #247 (line in Coconut source)
                    (todo, done,) = ((contents, (ending, rest)), (_opening(tag, attributes) + ">", done),)  #247 (line in Coconut source)
                    continue  #247 (line in Coconut source)
                else:  #247 (line in Coconut source)
                    return _coconut_tail_call_of(_rendered)((contents, (ending, rest)), (_opening(tag, attributes) + ">", done))  #247 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #248 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #248 (line in Coconut source)
                if TYPE_CHECKING:  #248 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #248 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #248 (line in Coconut source)
                    rest = _coconut_sentinel  #248 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #248 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #248 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #248 (line in Coconut source)
                if _coconut_case_match_check_1:  #248 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #248 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #248 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #248 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #248 (line in Coconut source)
                try:  #249 (line in Coconut source)
                    _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #249 (line in Coconut source)
                except _coconut.NameError:  #249 (line in Coconut source)
                    _coconut_tre_check_0 = False  #249 (line in Coconut source)
                if _coconut_tre_check_0:  #249 (line in Coconut source)
                    (todo, done,) = (rest, done,)  #249 (line in Coconut source)
                    continue  #249 (line in Coconut source)
                else:  #249 (line in Coconut source)
                    return _coconut_tail_call_of(_rendered)(rest, done)  #249 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #250 (line in Coconut source)
            return done  #251 (line in Coconut source)
        return None  #235 (line in Coconut source)

_coconut_recursive_func_0 = _rendered  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rendered)  #235 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _plain_texts(todo: T.Any, done: T.Any) -> _coconut.typing.Iterable[str]:  #254 (line in Coconut source)
    while True:  #254 (line in Coconut source)
        _coconut_case_match_to_2 = todo  #255 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #256 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_sentinel  #256 (line in Coconut source)
            _coconut_match_set_name_right = _coconut_sentinel  #256 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #256 (line in Coconut source)
            left = _coconut_sentinel  #256 (line in Coconut source)
            right = _coconut_sentinel  #256 (line in Coconut source)
            rest = _coconut_sentinel  #256 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #256 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_case_match_to_2[0]  #256 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #256 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_29, HtmlConcat):  #256 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is HtmlConcat and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, HtmlConcat, 'HtmlConcat', 2)  #256 (line in Coconut source)
                if _coconut_match_temp_30 is not None:  #256 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_match_temp_30[0]  #256 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_match_temp_30[1]  #256 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_2:  #256 (line in Coconut source)
            left = _coconut_match_set_name_left  #256 (line in Coconut source)
            right = _coconut_match_set_name_right  #256 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #256 (line in Coconut source)
        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #256 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlConcat(left, right), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #256 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #256 (line in Coconut source)
            try:  #257 (line in Coconut source)
                _coconut_tre_check_0 = _plain_texts is _coconut_recursive_func_1  #257 (line in Coconut source)
            except _coconut.NameError:  #257 (line in Coconut source)
                _coconut_tre_check_0 = False  #257 (line in Coconut source)
            if _coconut_tre_check_0:  #257 (line in Coconut source)
                (todo, done,) = ((left, (right, rest)), done,)  #257 (line in Coconut source)
                continue  #257 (line in Coconut source)
            else:  #257 (line in Coconut source)
                return _coconut_tail_call_of(_plain_texts)((left, (right, rest)), done)  #257 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #258 (line in Coconut source)
            if not TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence)) else -1  #258 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #258 (line in Coconut source)
                if TYPE_CHECKING:  #258 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #258 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #258 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #258 (line in Coconut source)
                    text = _coconut_sentinel  #258 (line in Coconut source)
                    rest = _coconut_sentinel  #258 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #258 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_case_match_to_2[0]  #258 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #258 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, HtmlText):  #258 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is HtmlText and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, HtmlText, 'HtmlText', 1)  #258 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #258 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_32[0]  #258 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #258 (line in Coconut source)
                if _coconut_case_match_check_2:  #258 (line in Coconut source)
                    text = _coconut_match_set_name_text  #258 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #258 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #258 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlText(text), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #258 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #258 (line in Coconut source)
                try:  #259 (line in Coconut source)
                    _coconut_tre_check_0 = _plain_texts is _coconut_recursive_func_1  #259 (line in Coconut source)
                except _coconut.NameError:  #259 (line in Coconut source)
                    _coconut_tre_check_0 = False  #259 (line in Coconut source)
                if _coconut_tre_check_0:  #259 (line in Coconut source)
                    (todo, done,) = (rest, (text, done),)  #259 (line in Coconut source)
                    continue  #259 (line in Coconut source)
                else:  #259 (line in Coconut source)
                    return _coconut_tail_call_of(_plain_texts)(rest, (text, done))  #259 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #260 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #260 (line in Coconut source)
                if TYPE_CHECKING:  #260 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #260 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_sentinel  #260 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut_sentinel  #260 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #260 (line in Coconut source)
                    attributes = _coconut_sentinel  #260 (line in Coconut source)
                    contents = _coconut_sentinel  #260 (line in Coconut source)
                    rest = _coconut_sentinel  #260 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #260 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_case_match_to_2[0]  #260 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #260 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, HtmlElement):  #260 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is HtmlElement and _coconut.len(_coconut_match_temp_33) == 4 else _coconut_match_data_fields(_coconut_match_temp_33, HtmlElement, 'HtmlElement', 4)  #260 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #260 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_34[2]  #260 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_34[3]  #260 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #260 (line in Coconut source)
                if _coconut_case_match_check_2:  #260 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #260 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #260 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #260 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #260 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlElement(_, _, attributes, contents), rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #260 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #260 (line in Coconut source)
                alt = dict(attributes).get("alt" if contents is None else "data-emoji")  #261 (line in Coconut source)
                if alt is not None:  #263 (line in Coconut source)
                    try:  #263 (line in Coconut source)
                        _coconut_tre_check_0 = _plain_texts is _coconut_recursive_func_1  #263 (line in Coconut source)
                    except _coconut.NameError:  #263 (line in Coconut source)
                        _coconut_tre_check_0 = False  #263 (line in Coconut source)
                    if _coconut_tre_check_0:  #263 (line in Coconut source)
                        (todo, done,) = (rest, (alt if contents is None else f":{alt}:", done),)  #263 (line in Coconut source)
                        continue  #263 (line in Coconut source)
                    else:  #263 (line in Coconut source)
                        return _coconut_tail_call_of(_plain_texts)(rest, (alt if contents is None else f":{alt}:", done))  #263 (line in Coconut source)
                try:  #264 (line in Coconut source)
                    _coconut_tre_check_0 = _plain_texts is _coconut_recursive_func_1  #264 (line in Coconut source)
                except _coconut.NameError:  #264 (line in Coconut source)
                    _coconut_tre_check_0 = False  #264 (line in Coconut source)
                if _coconut_tre_check_0:  #264 (line in Coconut source)
                    (todo, done,) = (rest if contents is None else (contents, rest), done,)  #264 (line in Coconut source)
                    continue  #264 (line in Coconut source)
                else:  #264 (line in Coconut source)
                    return _coconut_tail_call_of(_plain_texts)(rest if contents is None else (contents, rest), done)  #264 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #266 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #266 (line in Coconut source)
                if TYPE_CHECKING:  #266 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #266 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #266 (line in Coconut source)
                    rest = _coconut_sentinel  #266 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #266 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #266 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #266 (line in Coconut source)
                if _coconut_case_match_check_2:  #266 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #266 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #266 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #266 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #266 (line in Coconut source)
                try:  #267 (line in Coconut source)
                    _coconut_tre_check_0 = _plain_texts is _coconut_recursive_func_1  #267 (line in Coconut source)
                except _coconut.NameError:  #267 (line in Coconut source)
                    _coconut_tre_check_0 = False  #267 (line in Coconut source)
                if _coconut_tre_check_0:  #267 (line in Coconut source)
                    (todo, done,) = (rest, done,)  #267 (line in Coconut source)
                    continue  #267 (line in Coconut source)
                else:  #267 (line in Coconut source)
                    return _coconut_tail_call_of(_plain_texts)(rest, done)  #267 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #268 (line in Coconut source)
            return _coconut_tail_call_of(_in_order)(done)  #269 (line in Coconut source)
        return None  #254 (line in Coconut source)

_coconut_recursive_func_1 = _plain_texts  #254 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_texts)  #254 (line in Coconut source)


def _in_order(done: T.Any) -> T.List[str]:  #272 (line in Coconut source)
    """The strings of a linked list that has the last of them first."""  #273 (line in Coconut source)
    return [*unfold(lambda rest: rest or None, done),][::-1]  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #272 (line in Coconut source)


def renderHtml(html: Html) -> str:  #277 (line in Coconut source)
    """
    renderHtml :: Html a -> TL.Text
    """  #280 (line in Coconut source)
    return "".join(_in_order(_rendered((html, ()), ())))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderHtml)  #277 (line in Coconut source)


_escapes = str.maketrans({"<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;"})  #284 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def escapeHtml(text: str) -> str:  #287 (line in Coconut source)
    """
    escapeHtml :: Text -> Builder
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(text.translate)(_escapes)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeHtml)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def escapeURI(text: str) -> str:  #294 (line in Coconut source)
    """
    escapeURI :: Text -> Text
    -- with "%20" and so on for what can't be in an address
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(_quote)(text, safe="%/?:@-._~&#!$'()*+,;=")  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeURI)  #294 (line in Coconut source)


_attributes = frozenset("""
    abbr accept accept-charset accesskey action allow allowfullscreen allowpaymentrequest allowusermedia
    alt aria-hidden as async autocapitalize autocomplete autofocus autoplay charset checked cite class
    color cols colspan content contenteditable controls coords crossorigin d data datetime decoding
    default defer dir dirname disabled download draggable enctype enterkeyhint for form formaction
    formenctype formmethod formnovalidate formtarget headers height hidden high href hreflang http-equiv
    id imagesizes imagesrcset inputmode integrity is ismap itemid itemprop itemref itemscope itemtype
    kind label lang list loading loop low manifest max maxlength media method min minlength multiple
    muted name nomodule nonce novalidate onabort onafterprint onauxclick onbeforeprint onbeforeunload
    onblur oncancel oncanplay oncanplaythrough onchange onclick onclose oncontextmenu oncopy oncuechange
    oncut ondblclick ondrag ondragend ondragenter ondragexit ondragleave ondragover ondragstart ondrop
    ondurationchange onemptied onended onerror onfocus onhashchange oninput oninvalid onkeydown
    onkeypress onkeyup onlanguagechange onload onloadeddata onloadedmetadata onloadend onloadstart
    onmessage onmessageerror onmousedown onmouseenter onmouseleave onmousemove onmouseout onmouseover
    onmouseup onoffline ononline onpagehide onpageshow onpaste onpause onplay onplaying onpopstate
    onprogress onratechange onrejectionhandled onreset onresize onscroll onsecuritypolicyviolation
    onseeked onseeking onselect onstalled onstorage onsubmit onsuspend ontimeupdate ontoggle
    onunhandledrejection onunload onvolumechange onwaiting onwheel open optimum pattern ping placeholder
    playsinline poster preload readonly referrerpolicy rel required reversed role rows rowspan sandbox
    scope selected shape size sizes slot span spellcheck src srcdoc srclang srcset start step style
    tabindex target title translate type typemustmatch updateviacache usemap value viewBox width
    workertype wrap
""".split())  #324 (line in Coconut source)


__all__ = [  #327 (line in Coconut source)
    "Html",  #328 (line in Coconut source)
    "RangedHtml",  #329 (line in Coconut source)
    "htmlInline",  #330 (line in Coconut source)
    "htmlBlock",  #331 (line in Coconut source)
    "htmlText",  #332 (line in Coconut source)
    "htmlRaw",  #333 (line in Coconut source)
    "addAttribute",  #334 (line in Coconut source)
    "renderHtml",  #335 (line in Coconut source)
    "escapeHtml",  #336 (line in Coconut source)
    "escapeURI",  #337 (line in Coconut source)
    "HtmlElement",  #338 (line in Coconut source)
    "HtmlText",  #339 (line in Coconut source)
    "HtmlRaw",  #340 (line in Coconut source)
    "HtmlConcat",  #341 (line in Coconut source)
    "HtmlNull"]  #342 (line in Coconut source)
