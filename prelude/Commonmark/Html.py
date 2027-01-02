#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd4283776

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Commonmark/Html.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Html: documents as HTML.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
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

            if _coconut.isinstance(self, HtmlNull):  #44 (line in Coconut source)
                return other  #44 (line in Coconut source)
            if _coconut.isinstance(other, HtmlNull):  #45 (line in Coconut source)
                _coconut_case_html_0 = self  #45 (line in Coconut source)
                return _coconut_case_html_0  #45 (line in Coconut source)
            _coconut_case_html_1 = self  #46 (line in Coconut source)
            return HtmlConcat(_coconut_case_html_1, other)  #46 (line in Coconut source)

    else:  #42 (line in Coconut source)
        @_coconut_match_params('1 self, other', {"other": 'Html', "return": 'Html'}, classdict=_coconut.locals())  #42 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #42 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #42 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
            if not _coconut_match_check_0:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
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
                raise _coconut_FunctionMatchError('case def __mappend__', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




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
        return reduce(  #58 (line in Coconut source)
            lambda html, attribute: addAttribute(attribute, html),  #59 (line in Coconut source)
            reversed(attributes),  #60 (line in Coconut source)
            self)  #61 (line in Coconut source)

    # IsInline:


    @staticmethod  #66 (line in Coconut source)
    def __lineBreak__() -> Html:  #67 (line in Coconut source)
        return HtmlConcat(htmlInline("br", None), _nl)  #67 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    def __softBreak__() -> Html:  #70 (line in Coconut source)
        return _nl  #70 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    def __inlineText__(text: str) -> Html:  #73 (line in Coconut source)
        return HtmlText(text)  #73 (line in Coconut source)


    @staticmethod  #75 (line in Coconut source)
    def __escapedChar__(char: str) -> Html:  #76 (line in Coconut source)
        return HtmlText(char)  #76 (line in Coconut source)


    @staticmethod  #78 (line in Coconut source)
    def __entity__(text: str) -> Html:  #79 (line in Coconut source)
        _coconut_case_match_to_0 = lookupEntity(text[1:])  #79 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_match_set_name_chars = _coconut.unmatched  #80 (line in Coconut source)
            chars = _coconut.unmatched  #80 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #80 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #80 (line in Coconut source)
                _coconut_match_set_name_chars = _coconut_match_temp_7[0]  #80 (line in Coconut source)
                _coconut_case_match_check_0 = True  #80 (line in Coconut source)
        if _coconut_case_match_check_0:  #80 (line in Coconut source)
            chars = _coconut_match_set_name_chars  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
            return HtmlText(chars)  #80 (line in Coconut source)
        return HtmlRaw(text)  #81 (line in Coconut source)


    @staticmethod  #83 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def __code__(text: str) -> Html:  #84 (line in Coconut source)
        return _coconut_tail_call_of(htmlInline)("code", HtmlText(text))  #84 (line in Coconut source)


    @staticmethod  #86 (line in Coconut source)
    def __rawInline__(form: Format, text: str) -> Html:  #87 (line in Coconut source)
        return HtmlRaw(text) if form == Format("html") else HtmlNull()  #88 (line in Coconut source)


    @_coconut_tco  #90 (line in Coconut source)
    def __emph__(self: Html) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #90 (line in Coconut source)
        return _coconut_tail_call_of(htmlInline)("em", self)  #90 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __strong__(self: Html) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
        return _coconut_tail_call_of(htmlInline)("strong", self)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __link__(self: Html, target: str, title: str) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
        return _coconut_tail_call_of(_element)(False, "a", (("href", escapeURI(target)), *_title(title)), self)  #95 (line in Coconut source)


    @_coconut_tco  #97 (line in Coconut source)
    def __image__(self: Html, source: str, title: str) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #97 (line in Coconut source)
        return _coconut_tail_call_of(_element)(  #98 (line in Coconut source)
            False,  #99 (line in Coconut source)
            "img", (  #100 (line in Coconut source)
                ("src", escapeURI(source)),  #102 (line in Coconut source)
                ("alt", self.__toPlainText__()),  #103 (line in Coconut source)
                *_title(title)), None)  #104 (line in Coconut source)

    # IsBlock:


    @staticmethod  #111 (line in Coconut source)
    @_coconut_tco  #112 (line in Coconut source)
    def __paragraph__(inlines: Html) -> Html:  #112 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)("p", inlines)  #112 (line in Coconut source)


    @staticmethod  #114 (line in Coconut source)
    def __plain__(inlines: Html) -> Html:  #115 (line in Coconut source)
        return HtmlConcat(inlines, _nl)  #115 (line in Coconut source)


    @staticmethod  #117 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def __thematicBreak__() -> Html:  #118 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)("hr", None)  #118 (line in Coconut source)


    @_coconut_tco  #120 (line in Coconut source)
    def __blockQuote__(self: Html) -> Html:  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)("blockquote", _nl.__mappend__(self))  #120 (line in Coconut source)


    @staticmethod  #122 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def __codeBlock__(info: str, text: str) -> Html:  #123 (line in Coconut source)
        _coconut_where_lang_0 = (  #125 (line in Coconut source)
            (("class", "language-" + info.split()[0]),)  #126 (line in Coconut source)
            if info.strip() and not info[0].isspace()  #127 (line in Coconut source)
            else ())  #128 (line in Coconut source)

        return _coconut_tail_call_of(htmlBlock)("pre", _element(False, "code", _coconut_where_lang_0, HtmlText(text)))  #124 (line in Coconut source)


    @staticmethod  #131 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    def __heading__(level: int, inlines: Html) -> Html:  #132 (line in Coconut source)
        return _coconut_tail_call_of(htmlBlock)(f"h{level}" if 1 <= level <= 6 else "p", inlines)  #133 (line in Coconut source)


    @staticmethod  #135 (line in Coconut source)
    def __rawBlock__(form: Format, text: str) -> Html:  #136 (line in Coconut source)
        return HtmlRaw(text) if form == Format("html") else HtmlNull()  #137 (line in Coconut source)


    @staticmethod  #139 (line in Coconut source)
    def __referenceLinkDefinition__(  #140 (line in Coconut source)
        _name: str,  #141 (line in Coconut source)
        _target: (_coconut.typing.Tuple[str, str])  #142 (line in Coconut source)
        ) -> Html:  #143 (line in Coconut source)
        return HtmlNull()  #143 (line in Coconut source)


    @staticmethod  #145 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def __listOf__(  #146 (line in Coconut source)
        listType: ListType,  #147 (line in Coconut source)
        spacing: ListSpacing,  #148 (line in Coconut source)
        items: T.List[Html]  #149 (line in Coconut source)
        ) -> Html:  #150 (line in Coconut source)
        _coconut_where_tag_0, _coconut_where_attributes_0 = _list_tag(listType)  #157 (line in Coconut source)
        _coconut_where_contents_0 = [  #158 (line in Coconut source)
            htmlBlock(  #159 (line in Coconut source)
                "li", item if spacing == TightList() else _nl.__mappend__(item))  #160 (line in Coconut source)
            for item in items]  #162 (line in Coconut source)


        return _coconut_tail_call_of(_element)(True,  #151 (line in Coconut source)
            _coconut_where_tag_0, _coconut_where_attributes_0,  #154 (line in Coconut source)
            reduce(lambda html, item: html.__mappend__(item), _coconut_where_contents_0, _nl))  #155 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Html = _coconut.class_named(_coconut_py_str('Html'))(_coconut_union_Html)  #29 (line in Coconut source)
class HtmlElement(_coconut_union_Html, _coconut.NamedTuple("HtmlElement", [("isBlock", 'bool'), ("tag", 'str'), ("attributes", 'Attributes'), ("contents", '_coconut.typing.Optional[Html]')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('isBlock', 'tag', 'attributes', 'contents')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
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
class HtmlText(_coconut_union_Html, _coconut.NamedTuple("HtmlText", [("text", 'str')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('text',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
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
class HtmlRaw(_coconut_union_Html, _coconut.NamedTuple("HtmlRaw", [("text", 'str')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('text',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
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
class HtmlConcat(_coconut_union_Html, _coconut.NamedTuple("HtmlConcat", [("left", 'Html'), ("right", 'Html')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('left', 'right')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    Html: _coconut.typing.TypeAlias = HtmlElement | HtmlText | HtmlRaw | HtmlConcat | HtmlNull  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_Html.__union_variants__ = (HtmlElement, HtmlText, HtmlRaw, HtmlConcat, HtmlNull)  #29 (line in Coconut source)
    _coconut_union_Html.__union__ = _coconut_union_Html  #29 (line in Coconut source)
    Html = _coconut_union_Html  #29 (line in Coconut source)

class RangedHtml(T.cast(T.Any, Html)):  #166 (line in Coconut source)
    """
    type RangedHtml = Html SourceRange
    -- to parse to: Html with where each thing is in the source
    """  #170 (line in Coconut source)

    @staticmethod  #172 (line in Coconut source)
    @_coconut_tco  #173 (line in Coconut source)
    def __ranged__(positions: SourceRange, html: Html) -> Html:  #173 (line in Coconut source)
        return _coconut_tail_call_of(addAttribute)(("data-sourcepos", prettyRange(positions)), html)  #174 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #174 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #174 (line in Coconut source)

_nl: Html = HtmlRaw("\n")  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)

_enumerators: T.Dict[T.Any, Attributes] = {  #179 (line in Coconut source)
    Decimal(): (),  #180 (line in Coconut source)
    UpperAlpha(): (("type", "A"),),  #181 (line in Coconut source)
    LowerAlpha(): (("type", "a"),),  #182 (line in Coconut source)
    UpperRoman(): (("type", "I"),),  #183 (line in Coconut source)
    LowerRoman(): (("type", "i"),)}  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    def _list_tag(listType: ListType) -> (_coconut.typing.Tuple[str, Attributes]):  #188 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #188 (line in Coconut source)
            if _coconut.isinstance(listType, _coconut.unhandled_data_type(BulletList, 1)[0] or BulletList) or _coconut.isinstance(listType, _coconut.unhandled_data_type(OrderedList, 3)[0] or OrderedList):  #188 (line in Coconut source)
                pass  #188 (line in Coconut source)
            else:  #188 (line in Coconut source)
                _coconut.match_must_be_total(listType)  #188 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        if _coconut.isinstance(listType, BulletList):  #190 (line in Coconut source)
            return ("ul", ())  #190 (line in Coconut source)
        if _coconut.isinstance(listType, OrderedList):  #191 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(OrderedList)(listType))[0]  #191 (line in Coconut source)
            enumerator = _coconut.data_fields_tuple(_coconut.fields_of(OrderedList)(listType))[1]  #191 (line in Coconut source)
            return ("ol",  #192 (line in Coconut source)
                ((("start", str(start)),) if start != 1 else ()) + _enumerators[enumerator])  #193 (line in Coconut source)


        raise _coconut.NotImplementedError  #188 (line in Coconut source)
else:  #188 (line in Coconut source)
    @_coconut_match_params('1 listType', {"listType": 'ListType', "return": '(_coconut.typing.Tuple[str, Attributes])'})  #188 (line in Coconut source)
    def _list_tag(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        if not _coconut_match_check_1:  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, BulletList if TYPE_CHECKING or _coconut_type(BulletList) is _coconut_type else _coconut_checkable(BulletList)):  #190 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, BulletList, 'BulletList', 1)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_1 = True  #190 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #190 (line in Coconut source)
                        _coconut_match_check_1 = None  #190 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, BulletList, 'BulletList', 1, ())  #190 (line in Coconut source)
            if _coconut_match_check_1:  #190 (line in Coconut source)

                return ("ul", ())  #190 (line in Coconut source)

        if not _coconut_match_check_1:  #191 (line in Coconut source)
            if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, OrderedList if TYPE_CHECKING or _coconut_type(OrderedList) is _coconut_type else _coconut_checkable(OrderedList)):  #191 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, OrderedList, 'OrderedList', 3)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_11[0]  #191 (line in Coconut source)
                        _coconut_match_set_name_enumerator = _coconut_match_temp_11[1]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_1 = True  #191 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #191 (line in Coconut source)
                        _coconut_match_check_1 = None  #191 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, OrderedList, 'OrderedList', 3, ())  #191 (line in Coconut source)
            if _coconut_match_check_1:  #191 (line in Coconut source)
                start = _coconut_match_set_name_start  #191 (line in Coconut source)
                enumerator = _coconut_match_set_name_enumerator  #191 (line in Coconut source)

                return ("ol",  #192 (line in Coconut source)
                    ((("start", str(start)),) if start != 1 else ()) + _enumerators[enumerator])  #193 (line in Coconut source)



        if not _coconut_match_check_1:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _list_tag', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #188 (line in Coconut source)




def _title(title: str) -> Attributes:  #197 (line in Coconut source)
    return (("title", title),) if title else ()  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_title)  #197 (line in Coconut source)


def _element(isBlock: bool, tag: str, attributes: Attributes, contents: _coconut.typing.Optional[Html]) -> Html:  #200 (line in Coconut source)
    return HtmlElement(isBlock, tag, attributes, contents)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element)  #200 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def htmlInline(tag: str, contents: _coconut.typing.Optional[Html]) -> Html:  #204 (line in Coconut source)
    """
    htmlInline :: Text -> Maybe (Html a) -> Html a
    -- an element, whose contents are None if it can't have any (<br />)
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_element)(False, tag, (), contents)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlInline)  #204 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def htmlBlock(tag: str, contents: _coconut.typing.Optional[Html]) -> Html:  #212 (line in Coconut source)
    """
    htmlBlock :: Text -> Maybe (Html a) -> Html a
    -- an element with a line of its own
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(_element)(True, tag, (), contents)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlBlock)  #212 (line in Coconut source)


def htmlText(text: str) -> Html:  #220 (line in Coconut source)
    """
    htmlText :: Text -> Html a
    """  #223 (line in Coconut source)
    return HtmlText(text)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlText)  #220 (line in Coconut source)


def htmlRaw(text: str) -> Html:  #227 (line in Coconut source)
    """
    htmlRaw :: Text -> Html a
    -- text that's HTML already
    """  #231 (line in Coconut source)
    return HtmlRaw(text)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(htmlRaw)  #227 (line in Coconut source)


if TYPE_CHECKING:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    def addAttribute(attribute: Attribute, html: Html) -> Html:  #235 (line in Coconut source)
        """
    addAttribute :: Attribute -> Html a -> Html a
    -- to an element, or a <span> of some text. A second class goes before the
    --  first, and any other attribute is only added if it isn't there yet. One
    --  that HTML doesn't have gets "data-" before its name
    """  #235 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #243 (line in Coconut source)
        _coconut_case_item_0 = attribute  #243 (line in Coconut source)
        if _coconut.isinstance(html, HtmlElement) and _coconut.bool():  #243 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #243 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #243 (line in Coconut source)
            _coconut_case_name_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #243 (line in Coconut source)
            _coconut_case_value_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #243 (line in Coconut source)
            isBlock = html.isBlock  #243 (line in Coconut source)
            tag = html.tag  #243 (line in Coconut source)
            attributes = html.attributes  #243 (line in Coconut source)
            contents = html.contents  #243 (line in Coconut source)
            return HtmlElement(  #244 (line in Coconut source)
                isBlock,  #245 (line in Coconut source)
                tag,  #246 (line in Coconut source)
                _with_attribute(_attribute_name(_coconut_case_name_0), _coconut_case_value_0, attributes),  #247 (line in Coconut source)
                contents)  #248 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((attribute,)))  #250 (line in Coconut source)
        _coconut_case_item_1 = attribute  #250 (line in Coconut source)
        if _coconut.isinstance(html, HtmlText) and _coconut.bool():  #250 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #250 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #250 (line in Coconut source)
            _coconut_case_name_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #250 (line in Coconut source)
            _coconut_case_value_1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #250 (line in Coconut source)
            _coconut_case_html_2 = html  #250 (line in Coconut source)
            return _element(False, "span", ((_attribute_name(_coconut_case_name_1), _coconut_case_value_1),), _coconut_case_html_2)  #251 (line in Coconut source)
        return html  #252 (line in Coconut source)


else:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    @_coconut_match_params('1 attribute, html', {"attribute": 'Attribute', "html": 'Html', "return": 'Html'})  #235 (line in Coconut source)
    def addAttribute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)
        """
    addAttribute :: Attribute -> Html a -> Html a
    -- to an element, or a <span> of some text. A second class goes before the
    --  first, and any other attribute is only added if it isn't there yet. One
    --  that HTML doesn't have gets "data-" before its name
    """  #235 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #235 (line in Coconut source)
        if not _coconut_match_check_2:  #243 (line in Coconut source)
            if _coconut_match_args_len == 2:  #243 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #243 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #243 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2) and (_coconut.isinstance(_coconut_match_temp_13, HtmlElement)):  #243 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_12[0]  #243 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_12[1]  #243 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is HtmlElement and _coconut.len(_coconut_match_temp_13) == 4 else _coconut_match_data_fields(_coconut_match_temp_13, HtmlElement, 'HtmlElement', 4)  #243 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #243 (line in Coconut source)
                        _coconut_match_set_name_isBlock = _coconut_match_temp_14[0]  #243 (line in Coconut source)
                        _coconut_match_set_name_tag = _coconut_match_temp_14[1]  #243 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_14[2]  #243 (line in Coconut source)
                        _coconut_match_set_name_contents = _coconut_match_temp_14[3]  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_2 = True  #243 (line in Coconut source)
            if _coconut_match_check_2:  #243 (line in Coconut source)
                name = _coconut_match_set_name_name  #243 (line in Coconut source)
                value = _coconut_match_set_name_value  #243 (line in Coconut source)
                isBlock = _coconut_match_set_name_isBlock  #243 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #243 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #243 (line in Coconut source)
                contents = _coconut_match_set_name_contents  #243 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #243 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, value), HtmlElement(isBlock, tag, attributes, contents))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #243 (line in Coconut source)

                return HtmlElement(  #244 (line in Coconut source)
                    isBlock,  #245 (line in Coconut source)
                    tag,  #246 (line in Coconut source)
                    _with_attribute(_attribute_name(name), value, attributes),  #247 (line in Coconut source)
                    contents)  #248 (line in Coconut source)

        if not _coconut_match_check_2:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("html" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #250 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("html")  #250 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2) and (_coconut.isinstance(_coconut_match_temp_16, HtmlText)):  #250 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_15[0]  #250 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_15[1]  #250 (line in Coconut source)
                    _coconut_match_set_name_html = _coconut_match_temp_16  #250 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is HtmlText and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, HtmlText, 'HtmlText', 1)  #250 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_2 = True  #250 (line in Coconut source)
            if _coconut_match_check_2:  #250 (line in Coconut source)
                name = _coconut_match_set_name_name  #250 (line in Coconut source)
                value = _coconut_match_set_name_value  #250 (line in Coconut source)
                html = _coconut_match_set_name_html  #250 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #250 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, value), HtmlText(_) as html)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #250 (line in Coconut source)

                return _coconut_tail_call_of(_element)(False, "span", ((_attribute_name(name), value),), html)  #251 (line in Coconut source)

        if not _coconut_match_check_2:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #252 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("html" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("html")  #252 (line in Coconut source)
                _coconut_match_set_name_html = _coconut_match_temp_18  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_2 = True  #252 (line in Coconut source)
            if _coconut_match_check_2:  #252 (line in Coconut source)
                html = _coconut_match_set_name_html  #252 (line in Coconut source)

                return html  #252 (line in Coconut source)



        if _coconut_match_check_2 is False:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addAttribute', _coconut_match_args, _coconut_match_kwargs)  #235 (line in Coconut source)




def _attribute_name(name: str) -> str:  #255 (line in Coconut source)
    return name if name in _attributes or name.startswith("data-") else "data-" + name  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute_name)  #255 (line in Coconut source)


def _with_attribute(name: str, value: str, attributes: Attributes) -> Attributes:  #259 (line in Coconut source)
    _coconut_where_old_0 = dict(attributes).get(name)  #262 (line in Coconut source)
    _coconut_where_new_0 = value if _coconut_where_old_0 is None else f"{value} {_coconut_where_old_0}" if name == "class" else _coconut_where_old_0  #263 (line in Coconut source)


    # Rendering, with a stack of what's still to come instead of Python's:


    return ((name, _coconut_where_new_0), *(attribute for attribute in attributes if attribute[0] != name))  #260 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_attribute)  #259 (line in Coconut source)


def _opening(tag: str, attributes: Attributes) -> str:  #269 (line in Coconut source)
    return "<" + tag + "".join([f' {name}="{escapeHtml(value)}"' for name, value in attributes])  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opening)  #269 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def _rendered(todo: T.Any, done: T.Any) -> T.Any:  #273 (line in Coconut source)
    while True:  #273 (line in Coconut source)
        _coconut_case_match_to_1 = todo  #274 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #275 (line in Coconut source)
        if not TYPE_CHECKING:  #275 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #275 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #275 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #275 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #275 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #275 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #275 (line in Coconut source)
                left = _coconut.unmatched  #275 (line in Coconut source)
                right = _coconut.unmatched  #275 (line in Coconut source)
                rest = _coconut.unmatched  #275 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #275 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_1[0]  #275 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, HtmlConcat):  #275 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is HtmlConcat and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, HtmlConcat, 'HtmlConcat', 2)  #275 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_20[0]  #275 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_20[1]  #275 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_case_match_check_1:  #275 (line in Coconut source)
                left = _coconut_match_set_name_left  #275 (line in Coconut source)
                right = _coconut_match_set_name_right  #275 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #275 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #275 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlConcat(left, right), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #275 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #275 (line in Coconut source)
            try:  #276 (line in Coconut source)
                _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #276 (line in Coconut source)
            except _coconut.NameError:  #276 (line in Coconut source)
                _coconut_tre_check_0 = False  #276 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #276 (line in Coconut source)
                (todo, done,) = ((left, (right, rest)), done,)  #276 (line in Coconut source)
                continue  #276 (line in Coconut source)
            else:  #276 (line in Coconut source)
                return _coconut_tail_call_of(_rendered)((left, (right, rest)), done)  #276 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #277 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #277 (line in Coconut source)
                if TYPE_CHECKING:  #277 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #277 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #277 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut.unmatched  #277 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #277 (line in Coconut source)
                    text = _coconut.unmatched  #277 (line in Coconut source)
                    rest = _coconut.unmatched  #277 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #277 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_case_match_to_1[0]  #277 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #277 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, HtmlText):  #277 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is HtmlText and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, HtmlText, 'HtmlText', 1)  #277 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #277 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_22[0]  #277 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #277 (line in Coconut source)
                if _coconut_case_match_check_1:  #277 (line in Coconut source)
                    text = _coconut_match_set_name_text  #277 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #277 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #277 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlText(text), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #277 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #277 (line in Coconut source)
                try:  #278 (line in Coconut source)
                    _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #278 (line in Coconut source)
                except _coconut.NameError:  #278 (line in Coconut source)
                    _coconut_tre_check_0 = False  #278 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #278 (line in Coconut source)
                    (todo, done,) = (rest, (escapeHtml(text), done),)  #278 (line in Coconut source)
                    continue  #278 (line in Coconut source)
                else:  #278 (line in Coconut source)
                    return _coconut_tail_call_of(_rendered)(rest, (escapeHtml(text), done))  #278 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #279 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #279 (line in Coconut source)
                if TYPE_CHECKING:  #279 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #279 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #279 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut.unmatched  #279 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #279 (line in Coconut source)
                    text = _coconut.unmatched  #279 (line in Coconut source)
                    rest = _coconut.unmatched  #279 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #279 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_case_match_to_1[0]  #279 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #279 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, HtmlRaw):  #279 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is HtmlRaw and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, HtmlRaw, 'HtmlRaw', 1)  #279 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #279 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_24[0]  #279 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #279 (line in Coconut source)
                if _coconut_case_match_check_1:  #279 (line in Coconut source)
                    text = _coconut_match_set_name_text  #279 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #279 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #279 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlRaw(text), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #279 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #279 (line in Coconut source)
                try:  #280 (line in Coconut source)
                    _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #280 (line in Coconut source)
                except _coconut.NameError:  #280 (line in Coconut source)
                    _coconut_tre_check_0 = False  #280 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #280 (line in Coconut source)
                    (todo, done,) = (rest, (text, done),)  #280 (line in Coconut source)
                    continue  #280 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    return _coconut_tail_call_of(_rendered)(rest, (text, done))  #280 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #281 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #281 (line in Coconut source)
                if TYPE_CHECKING:  #281 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #281 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #281 (line in Coconut source)
                    _coconut_match_set_name_isBlock = _coconut.unmatched  #281 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut.unmatched  #281 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut.unmatched  #281 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #281 (line in Coconut source)
                    isBlock = _coconut.unmatched  #281 (line in Coconut source)
                    tag = _coconut.unmatched  #281 (line in Coconut source)
                    attributes = _coconut.unmatched  #281 (line in Coconut source)
                    rest = _coconut.unmatched  #281 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #281 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_case_match_to_1[0]  #281 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #281 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, HtmlElement):  #281 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is HtmlElement and _coconut.len(_coconut_match_temp_25) == 4 else _coconut_match_data_fields(_coconut_match_temp_25, HtmlElement, 'HtmlElement', 4)  #281 (line in Coconut source)
                        if (_coconut_match_temp_26 is not None) and (_coconut_match_temp_26[3] is None):  #281 (line in Coconut source)
                            _coconut_match_set_name_isBlock = _coconut_match_temp_26[0]  #281 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_26[1]  #281 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_26[2]  #281 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #281 (line in Coconut source)
                if _coconut_case_match_check_1:  #281 (line in Coconut source)
                    isBlock = _coconut_match_set_name_isBlock  #281 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #281 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #281 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #281 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #281 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlElement(isBlock, tag, attributes, None), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #281 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #281 (line in Coconut source)
                try:  #282 (line in Coconut source)
                    _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #282 (line in Coconut source)
                except _coconut.NameError:  #282 (line in Coconut source)
                    _coconut_tre_check_0 = False  #282 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #282 (line in Coconut source)
                    (todo, done,) = (  #282 (line in Coconut source)
                        rest, (_opening(tag, attributes) + (" />\n" if isBlock else " />"), done),)  #283 (line in Coconut source)
                    continue  #282 (line in Coconut source)
                else:  #282 (line in Coconut source)
                    return _coconut_tail_call_of(_rendered)(  #282 (line in Coconut source)
                        rest, (_opening(tag, attributes) + (" />\n" if isBlock else " />"), done))  #283 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #285 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #285 (line in Coconut source)
                if TYPE_CHECKING:  #285 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #285 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #285 (line in Coconut source)
                    _coconut_match_set_name_isBlock = _coconut.unmatched  #285 (line in Coconut source)
                    _coconut_match_set_name_tag = _coconut.unmatched  #285 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut.unmatched  #285 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut.unmatched  #285 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #285 (line in Coconut source)
                    isBlock = _coconut.unmatched  #285 (line in Coconut source)
                    tag = _coconut.unmatched  #285 (line in Coconut source)
                    attributes = _coconut.unmatched  #285 (line in Coconut source)
                    contents = _coconut.unmatched  #285 (line in Coconut source)
                    rest = _coconut.unmatched  #285 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #285 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_case_match_to_1[0]  #285 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #285 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, HtmlElement):  #285 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is HtmlElement and _coconut.len(_coconut_match_temp_27) == 4 else _coconut_match_data_fields(_coconut_match_temp_27, HtmlElement, 'HtmlElement', 4)  #285 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #285 (line in Coconut source)
                            _coconut_match_set_name_isBlock = _coconut_match_temp_28[0]  #285 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_28[1]  #285 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_28[2]  #285 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_28[3]  #285 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #285 (line in Coconut source)
                if _coconut_case_match_check_1:  #285 (line in Coconut source)
                    isBlock = _coconut_match_set_name_isBlock  #285 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #285 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #285 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #285 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #285 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #285 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlElement(isBlock, tag, attributes, contents), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #285 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #285 (line in Coconut source)
                ending = HtmlRaw(f"</{tag}>\n" if isBlock else f"</{tag}>")  #286 (line in Coconut source)
                try:  #287 (line in Coconut source)
                    _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #287 (line in Coconut source)
                except _coconut.NameError:  #287 (line in Coconut source)
                    _coconut_tre_check_0 = False  #287 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #287 (line in Coconut source)
                    (todo, done,) = (  #287 (line in Coconut source)
                        (contents, (ending, rest)), (_opening(tag, attributes) + ">", done),)  #288 (line in Coconut source)
                    continue  #287 (line in Coconut source)
                else:  #287 (line in Coconut source)
                    return _coconut_tail_call_of(_rendered)(  #287 (line in Coconut source)
                        (contents, (ending, rest)), (_opening(tag, attributes) + ">", done))  #288 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #290 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #290 (line in Coconut source)
                if TYPE_CHECKING:  #290 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #290 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #290 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #290 (line in Coconut source)
                    rest = _coconut.unmatched  #290 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #290 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #290 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #290 (line in Coconut source)
                if _coconut_case_match_check_1:  #290 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #290 (line in Coconut source)
                if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #290 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #290 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #290 (line in Coconut source)
                try:  #291 (line in Coconut source)
                    _coconut_tre_check_0 = _rendered is _coconut_recursive_func_0  #291 (line in Coconut source)
                except _coconut.NameError:  #291 (line in Coconut source)
                    _coconut_tre_check_0 = False  #291 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #291 (line in Coconut source)
                    (todo, done,) = (rest, done,)  #291 (line in Coconut source)
                    continue  #291 (line in Coconut source)
                else:  #291 (line in Coconut source)
                    return _coconut_tail_call_of(_rendered)(rest, done)  #291 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #292 (line in Coconut source)
            return done  #293 (line in Coconut source)
        return None  #273 (line in Coconut source)

_coconut_recursive_func_0 = _rendered  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rendered)  #273 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def _plain_texts(todo: T.Any, done: T.Any) -> _coconut.typing.Iterable[str]:  #296 (line in Coconut source)
    while True:  #296 (line in Coconut source)
        _coconut_case_match_to_2 = todo  #297 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #298 (line in Coconut source)
        if not TYPE_CHECKING:  #298 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_2) if (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0)) else -1  #298 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #298 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #298 (line in Coconut source)
                _coconut_match_set_name_left = _coconut.unmatched  #298 (line in Coconut source)
                _coconut_match_set_name_right = _coconut.unmatched  #298 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #298 (line in Coconut source)
                left = _coconut.unmatched  #298 (line in Coconut source)
                right = _coconut.unmatched  #298 (line in Coconut source)
                rest = _coconut.unmatched  #298 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #298 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_case_match_to_2[0]  #298 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #298 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, HtmlConcat):  #298 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is HtmlConcat and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, HtmlConcat, 'HtmlConcat', 2)  #298 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #298 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_30[0]  #298 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_30[1]  #298 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #298 (line in Coconut source)
            if _coconut_case_match_check_2:  #298 (line in Coconut source)
                left = _coconut_match_set_name_left  #298 (line in Coconut source)
                right = _coconut_match_set_name_right  #298 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #298 (line in Coconut source)
            if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #298 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlConcat(left, right), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #298 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #298 (line in Coconut source)
            try:  #299 (line in Coconut source)
                _coconut_tre_check_0 = _plain_texts is _coconut_recursive_func_1  #299 (line in Coconut source)
            except _coconut.NameError:  #299 (line in Coconut source)
                _coconut_tre_check_0 = False  #299 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #299 (line in Coconut source)
                (todo, done,) = ((left, (right, rest)), done,)  #299 (line in Coconut source)
                continue  #299 (line in Coconut source)
            else:  #299 (line in Coconut source)
                return _coconut_tail_call_of(_plain_texts)((left, (right, rest)), done)  #299 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #300 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #300 (line in Coconut source)
                if TYPE_CHECKING:  #300 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #300 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #300 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut.unmatched  #300 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #300 (line in Coconut source)
                    text = _coconut.unmatched  #300 (line in Coconut source)
                    rest = _coconut.unmatched  #300 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #300 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_case_match_to_2[0]  #300 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #300 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_31, HtmlText):  #300 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is HtmlText and _coconut.len(_coconut_match_temp_31) == 1 else _coconut_match_data_fields(_coconut_match_temp_31, HtmlText, 'HtmlText', 1)  #300 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #300 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_32[0]  #300 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #300 (line in Coconut source)
                if _coconut_case_match_check_2:  #300 (line in Coconut source)
                    text = _coconut_match_set_name_text  #300 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #300 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #300 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlText(text), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #300 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #300 (line in Coconut source)
                try:  #301 (line in Coconut source)
                    _coconut_tre_check_0 = _plain_texts is _coconut_recursive_func_1  #301 (line in Coconut source)
                except _coconut.NameError:  #301 (line in Coconut source)
                    _coconut_tre_check_0 = False  #301 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #301 (line in Coconut source)
                    (todo, done,) = (rest, (text, done),)  #301 (line in Coconut source)
                    continue  #301 (line in Coconut source)
                else:  #301 (line in Coconut source)
                    return _coconut_tail_call_of(_plain_texts)(rest, (text, done))  #301 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #302 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #302 (line in Coconut source)
                if TYPE_CHECKING:  #302 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #302 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #302 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut.unmatched  #302 (line in Coconut source)
                    _coconut_match_set_name_contents = _coconut.unmatched  #302 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #302 (line in Coconut source)
                    attributes = _coconut.unmatched  #302 (line in Coconut source)
                    contents = _coconut.unmatched  #302 (line in Coconut source)
                    rest = _coconut.unmatched  #302 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #302 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_case_match_to_2[0]  #302 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #302 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, HtmlElement):  #302 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is HtmlElement and _coconut.len(_coconut_match_temp_33) == 4 else _coconut_match_data_fields(_coconut_match_temp_33, HtmlElement, 'HtmlElement', 4)  #302 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #302 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_34[2]  #302 (line in Coconut source)
                            _coconut_match_set_name_contents = _coconut_match_temp_34[3]  #302 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #302 (line in Coconut source)
                if _coconut_case_match_check_2:  #302 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #302 (line in Coconut source)
                    contents = _coconut_match_set_name_contents  #302 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #302 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #302 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (HtmlElement(_, _, attributes, contents), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #302 (line in Coconut source)
                alt = dict(attributes).get("alt" if contents is None else "data-emoji")  #303 (line in Coconut source)
                if alt is not None:  #306 (line in Coconut source)
                    try:  #305 (line in Coconut source)
                        _coconut_tre_check_0 = _plain_texts is _coconut_recursive_func_1  #305 (line in Coconut source)
                    except _coconut.NameError:  #305 (line in Coconut source)
                        _coconut_tre_check_0 = False  #305 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #305 (line in Coconut source)
                        (todo, done,) = (rest, (alt if contents is None else f":{alt}:", done),)  #305 (line in Coconut source)
                        continue  #305 (line in Coconut source)
                    else:  #305 (line in Coconut source)
                        return _coconut_tail_call_of(_plain_texts)(rest, (alt if contents is None else f":{alt}:", done))  #305 (line in Coconut source)
                try:  #307 (line in Coconut source)
                    _coconut_tre_check_0 = _plain_texts is _coconut_recursive_func_1  #307 (line in Coconut source)
                except _coconut.NameError:  #307 (line in Coconut source)
                    _coconut_tre_check_0 = False  #307 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #307 (line in Coconut source)
                    (todo, done,) = (rest if contents is None else (contents, rest), done,)  #307 (line in Coconut source)
                    continue  #307 (line in Coconut source)
                else:  #307 (line in Coconut source)
                    return _coconut_tail_call_of(_plain_texts)(rest if contents is None else (contents, rest), done)  #307 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #309 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #309 (line in Coconut source)
                if TYPE_CHECKING:  #309 (line in Coconut source)
                    _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #309 (line in Coconut source)
                    _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_2,)))  #309 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut.unmatched  #309 (line in Coconut source)
                    rest = _coconut.unmatched  #309 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_2) == 2):  #309 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_case_match_to_2[1]  #309 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #309 (line in Coconut source)
                if _coconut_case_match_check_2:  #309 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #309 (line in Coconut source)
                if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_2, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_2, _coconut.str_like_types)):  #309 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #309 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #309 (line in Coconut source)
                try:  #310 (line in Coconut source)
                    _coconut_tre_check_0 = _plain_texts is _coconut_recursive_func_1  #310 (line in Coconut source)
                except _coconut.NameError:  #310 (line in Coconut source)
                    _coconut_tre_check_0 = False  #310 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #310 (line in Coconut source)
                    (todo, done,) = (rest, done,)  #310 (line in Coconut source)
                    continue  #310 (line in Coconut source)
                else:  #310 (line in Coconut source)
                    return _coconut_tail_call_of(_plain_texts)(rest, done)  #310 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #311 (line in Coconut source)
            return _coconut_tail_call_of(_in_order)(done)  #312 (line in Coconut source)
        return None  #296 (line in Coconut source)

_coconut_recursive_func_1 = _plain_texts  #296 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_texts)  #296 (line in Coconut source)


def _in_order(done: T.Any) -> T.List[str]:  #315 (line in Coconut source)
    """The strings of a linked list that has the last of them first."""  #316 (line in Coconut source)
    return [*unfold(lambda rest: rest or None, done),][::-1]  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #315 (line in Coconut source)


def renderHtml(html: Html) -> str:  #320 (line in Coconut source)
    """
    renderHtml :: Html a -> TL.Text
    """  #323 (line in Coconut source)
    return "".join(_in_order(_rendered((html, ()), ())))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderHtml)  #320 (line in Coconut source)


_escapes = str.maketrans({"<": "&lt;", ">": "&gt;", "&": "&amp;", '"': "&quot;"})  #327 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def escapeHtml(text: str) -> str:  #330 (line in Coconut source)
    """
    escapeHtml :: Text -> Builder
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(text.translate)(_escapes)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeHtml)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def escapeURI(text: str) -> str:  #337 (line in Coconut source)
    """
    escapeURI :: Text -> Text
    -- with "%20" and so on for what can't be in an address
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(_quote)(text, safe="%/?:@-._~&#!$'()*+,;=")  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapeURI)  #337 (line in Coconut source)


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
""".split())  #367 (line in Coconut source)


__all__ = [  #370 (line in Coconut source)
    "Html",  #371 (line in Coconut source)
    "RangedHtml",  #372 (line in Coconut source)
    "htmlInline",  #373 (line in Coconut source)
    "htmlBlock",  #374 (line in Coconut source)
    "htmlText",  #375 (line in Coconut source)
    "htmlRaw",  #376 (line in Coconut source)
    "addAttribute",  #377 (line in Coconut source)
    "renderHtml",  #378 (line in Coconut source)
    "escapeHtml",  #379 (line in Coconut source)
    "escapeURI",  #380 (line in Coconut source)
    "HtmlElement",  #381 (line in Coconut source)
    "HtmlText",  #382 (line in Coconut source)
    "HtmlRaw",  #383 (line in Coconut source)
    "HtmlConcat",  #384 (line in Coconut source)
    "HtmlNull"]  #385 (line in Coconut source)
