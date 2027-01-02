#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x21b94320

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/Test/TransversingCSS.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Test.TransversingCSS: finding the parts of a page that CSS selectors are
about.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #9 (line in Coconut source)
from prelude.Text.Blaze.Html.Renderer.Text import renderHtml  #10 (line in Coconut source)
from prelude.Text.HTML.DOM import parseLBS  #11 (line in Coconut source)
from prelude.Text.XML.Cursor import Cursor  #12 (line in Coconut source)
from prelude.Text.XML.Cursor import attribute  #12 (line in Coconut source)
from prelude.Text.XML.Cursor import attributeIs  #12 (line in Coconut source)
from prelude.Text.XML.Cursor import child  #12 (line in Coconut source)
from prelude.Text.XML.Cursor import descendant  #12 (line in Coconut source)
from prelude.Text.XML.Cursor import element  #12 (line in Coconut source)
from prelude.Text.XML.Cursor import fromDocument  #12 (line in Coconut source)
from prelude.Text.XML.Cursor import hasAttribute  #12 (line in Coconut source)
from prelude.Text.XML.Cursor import laxAttribute  #12 (line in Coconut source)
from prelude.Text.XML.Cursor import node  #12 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByAttrContains  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByAttrEnds  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByAttrEquals  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByAttrExists  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByAttrStarts  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByClass  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ById  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByTagName  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import DeepChildren  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import DirectChildren  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import Selector  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import SelectorGroup  #24 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import parseQuery  #24 (line in Coconut source)

#: type Query = T.Text
if TYPE_CHECKING:  #41 (line in Coconut source)
    Query = _coconut.TypeAliasType("Query", 'str')  # type: _coconut.typing.TypeAlias  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    Query = _coconut_type_alias('Query', 'str', _coconut.globals())  #41 (line in Coconut source)


#: type HtmlLBS = L.ByteString
if TYPE_CHECKING:  #44 (line in Coconut source)
    HtmlLBS = _coconut.TypeAliasType("HtmlLBS", 'bytes')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    HtmlLBS = _coconut_type_alias('HtmlLBS', 'bytes', _coconut.globals())  #44 (line in Coconut source)



@_coconut_tco  #47 (line in Coconut source)
def findBySelector(html: HtmlLBS, query: Query) -> Either[str, _coconut.typing.Sequence[str]]:  #47 (line in Coconut source)
    """
    findBySelector :: HtmlLBS -> Query -> Either String [String]
    -- the HTML of everything that a query matches, or what's wrong with it
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(_cursors(html, query).__fmap__)(  #52 (line in Coconut source)
        lambda found: [renderHtml(toHtml(node(c))) for c in found])  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findBySelector)  #47 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _cursors(html: HtmlLBS, query: Query) -> Either[str, _coconut.typing.Sequence[Cursor]]:  #57 (line in Coconut source)
    """findCursorsBySelector"""  #58 (line in Coconut source)
    return _coconut_tail_call_of(parseQuery(query).__fmap__)(lambda groups: runQuery(fromDocument(parseLBS(html)), groups))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cursors)  #57 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def findAttributeBySelector(  #62 (line in Coconut source)
    html: HtmlLBS,  #63 (line in Coconut source)
    query: Query,  #64 (line in Coconut source)
    attr: str  #65 (line in Coconut source)
    ) -> Either[str, _coconut.typing.Sequence[_coconut.typing.Sequence[str]]]:  #66 (line in Coconut source)
    """
    findAttributeBySelector :: HtmlLBS -> Query -> Text -> Either String [[Text]]
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(_cursors(html, query).__fmap__)(lambda found: list(map(laxAttribute(attr), found)))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findAttributeBySelector)  #62 (line in Coconut source)


def runQuery(html: Cursor, query: _coconut.typing.Sequence[_coconut.typing.Sequence[SelectorGroup]]) -> _coconut.typing.Sequence[Cursor]:  #73 (line in Coconut source)
    """
    runQuery :: Cursor -> [[SelectorGroup]] -> [Cursor]
    """  #76 (line in Coconut source)
    return [c for groups in query for c in reduce(_step, groups, [html,])]  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runQuery)  #73 (line in Coconut source)


if TYPE_CHECKING:  #80 (line in Coconut source)
    def _step(found: _coconut.typing.Sequence[Cursor], group: SelectorGroup) -> _coconut.typing.Sequence[Cursor]:  #80 (line in Coconut source)
        """What a group matches, in any of what the ones before it did."""  #80 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #80 (line in Coconut source)
            if _coconut.isinstance(group, _coconut.unhandled_data_type(DirectChildren, 1)[0] or DirectChildren) or _coconut.isinstance(group, _coconut.unhandled_data_type(DeepChildren, 1)[0] or DeepChildren):  #80 (line in Coconut source)
                pass  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(group)  #80 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, DirectChildren, 'DirectChildren', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, DeepChildren, 'DeepChildren', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        if _coconut.isinstance(group, DirectChildren):  #83 (line in Coconut source)
            _coconut_case_ss_0 = _coconut.data_fields_tuple(_coconut.fields_of(DirectChildren)(group))[0]  #83 (line in Coconut source)
            return [c for outer in found for c in child(outer) if _matches(_coconut_case_ss_0, c)]  #84 (line in Coconut source)
        if _coconut.isinstance(group, DeepChildren):  #86 (line in Coconut source)
            _coconut_case_ss_1 = _coconut.data_fields_tuple(_coconut.fields_of(DeepChildren)(group))[0]  #86 (line in Coconut source)
            return [c for outer in found for c in descendant(outer) if _matches(_coconut_case_ss_1, c)]  #87 (line in Coconut source)


        raise _coconut.NotImplementedError  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    @_coconut_match_params('2 found, group', {"found": '_coconut.typing.Sequence[Cursor]', "group": 'SelectorGroup', "return": '_coconut.typing.Sequence[Cursor]'})  #80 (line in Coconut source)
    def _step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
        """What a group matches, in any of what the ones before it did."""  #80 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #80 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("found" not in _coconut_match_kwargs):  #83 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, DirectChildren if TYPE_CHECKING or _coconut_type(DirectChildren) is _coconut_type else _coconut_checkable(DirectChildren)):  #83 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, DirectChildren, 'DirectChildren', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_ss = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #83 (line in Coconut source)
                        _coconut_match_check_0 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, DirectChildren, 'DirectChildren', 1, ())  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                found = _coconut_match_set_name_found  #83 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #83 (line in Coconut source)

                return [c for outer in found for c in child(outer) if _matches(ss, c)]  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("found" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, DeepChildren if TYPE_CHECKING or _coconut_type(DeepChildren) is _coconut_type else _coconut_checkable(DeepChildren)):  #86 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, DeepChildren, 'DeepChildren', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_ss = _coconut_match_temp_3[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #86 (line in Coconut source)
                        _coconut_match_check_0 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, DeepChildren, 'DeepChildren', 1, ())  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                found = _coconut_match_set_name_found  #86 (line in Coconut source)
                ss = _coconut_match_set_name_ss  #86 (line in Coconut source)

                return [c for outer in found for c in descendant(outer) if _matches(ss, c)]  #87 (line in Coconut source)



        if not _coconut_match_check_0:  #80 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #80 (line in Coconut source)




def _matches(ss: _coconut.typing.Sequence[Selector], c: Cursor) -> bool:  #91 (line in Coconut source)
    return all((_is(s, c) for s in ss))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches)  #91 (line in Coconut source)


def _attribute_is(name: str, c: Cursor, pred: _coconut.typing.Callable[[str], T.Any]) -> bool:  #94 (line in Coconut source)
    return any(map(pred, attribute(name)(c)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute_is)  #94 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def _is(s: Selector, c: Cursor) -> bool:  #98 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #98 (line in Coconut source)
            if _coconut.isinstance(s, _coconut.unhandled_data_type(ById, 1)[0] or ById) or _coconut.isinstance(s, _coconut.unhandled_data_type(ByClass, 1)[0] or ByClass) or _coconut.isinstance(s, _coconut.unhandled_data_type(ByTagName, 1)[0] or ByTagName) or _coconut.isinstance(s, _coconut.unhandled_data_type(ByAttrExists, 1)[0] or ByAttrExists) or _coconut.isinstance(s, _coconut.unhandled_data_type(ByAttrEquals, 2)[0] or ByAttrEquals) or _coconut.isinstance(s, _coconut.unhandled_data_type(ByAttrContains, 2)[0] or ByAttrContains) or _coconut.isinstance(s, _coconut.unhandled_data_type(ByAttrStarts, 2)[0] or ByAttrStarts) or _coconut.isinstance(s, _coconut.unhandled_data_type(ByAttrEnds, 2)[0] or ByAttrEnds):  #98 (line in Coconut source)
                pass  #98 (line in Coconut source)
            else:  #98 (line in Coconut source)
                _coconut.match_must_be_total(s)  #98 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ById, 'ById', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ByClass, 'ByClass', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ByTagName, 'ByTagName', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ByAttrExists, 'ByAttrExists', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ByAttrEquals, 'ByAttrEquals', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ByAttrContains, 'ByAttrContains', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, ByAttrStarts, 'ByAttrStarts', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ByAttrEnds, 'ByAttrEnds', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        if _coconut.isinstance(s, ById):  #100 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(ById)(s))[0]  #100 (line in Coconut source)
            return bool(attributeIs("id", _coconut_case_x_0)(c))  #100 (line in Coconut source)
        if _coconut.isinstance(s, ByClass):  #101 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(ByClass)(s))[0]  #101 (line in Coconut source)
            return _attribute_is("class", c, lambda text: _coconut_case_x_1 in text.split())  #101 (line in Coconut source)
        if _coconut.isinstance(s, ByTagName):  #102 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(ByTagName)(s))[0]  #102 (line in Coconut source)
            return bool(element(_coconut_case_x_2)(c))  #102 (line in Coconut source)
        if _coconut.isinstance(s, ByAttrExists):  #103 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(ByAttrExists)(s))[0]  #103 (line in Coconut source)
            return bool(hasAttribute(_coconut_case_x_3)(c))  #103 (line in Coconut source)
        if _coconut.isinstance(s, ByAttrEquals):  #104 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(ByAttrEquals)(s))[0]  #104 (line in Coconut source)
            _coconut_case_v_0 = _coconut.data_fields_tuple(_coconut.fields_of(ByAttrEquals)(s))[1]  #104 (line in Coconut source)
            return bool(attributeIs(_coconut_case_x_4, _coconut_case_v_0)(c))  #104 (line in Coconut source)
        if _coconut.isinstance(s, ByAttrContains):  #105 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(ByAttrContains)(s))[0]  #105 (line in Coconut source)
            _coconut_case_v_1 = _coconut.data_fields_tuple(_coconut.fields_of(ByAttrContains)(s))[1]  #105 (line in Coconut source)
            return _attribute_is(_coconut_case_x_5, c, (_coconut_partial(_coconut_in, _coconut_case_v_1)))  #105 (line in Coconut source)
        if _coconut.isinstance(s, ByAttrStarts):  #106 (line in Coconut source)
            _coconut_case_x_6 = _coconut.data_fields_tuple(_coconut.fields_of(ByAttrStarts)(s))[0]  #106 (line in Coconut source)
            _coconut_case_v_2 = _coconut.data_fields_tuple(_coconut.fields_of(ByAttrStarts)(s))[1]  #106 (line in Coconut source)
            return _attribute_is(_coconut_case_x_6, c, _coconut.operator.methodcaller("startswith", _coconut_case_v_2))  #106 (line in Coconut source)
        if _coconut.isinstance(s, ByAttrEnds):  #107 (line in Coconut source)
            _coconut_case_x_7 = _coconut.data_fields_tuple(_coconut.fields_of(ByAttrEnds)(s))[0]  #107 (line in Coconut source)
            _coconut_case_v_3 = _coconut.data_fields_tuple(_coconut.fields_of(ByAttrEnds)(s))[1]  #107 (line in Coconut source)
            return _attribute_is(_coconut_case_x_7, c, _coconut.operator.methodcaller("endswith", _coconut_case_v_3))  #107 (line in Coconut source)


        raise _coconut.NotImplementedError  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('1 s, c', {"s": 'Selector', "c": 'Cursor', "return": 'bool'})  #98 (line in Coconut source)
    def _is(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #98 (line in Coconut source)
        if not _coconut_match_check_1:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #100 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ById if TYPE_CHECKING or _coconut_type(ById) is _coconut_type else _coconut_checkable(ById)):  #100 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, ById, 'ById', 1)  # type: _coconut_matched_fields  #100 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_5  #100 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_1 = True  #100 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #100 (line in Coconut source)
                        _coconut_match_check_1 = None  #100 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, ById, 'ById', 1, ())  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)
                c = _coconut_match_set_name_c  #100 (line in Coconut source)

                return bool(attributeIs("id", x)(c))  #100 (line in Coconut source)

        if not _coconut_match_check_1:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, ByClass if TYPE_CHECKING or _coconut_type(ByClass) is _coconut_type else _coconut_checkable(ByClass)):  #101 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, ByClass, 'ByClass', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_8  #101 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_1 = True  #101 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #101 (line in Coconut source)
                        _coconut_match_check_1 = None  #101 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, ByClass, 'ByClass', 1, ())  #101 (line in Coconut source)
            if _coconut_match_check_1:  #101 (line in Coconut source)
                x = _coconut_match_set_name_x  #101 (line in Coconut source)
                c = _coconut_match_set_name_c  #101 (line in Coconut source)

                return _coconut_tail_call_of(_attribute_is)("class", c, lambda text: x in text.split())  #101 (line in Coconut source)

        if not _coconut_match_check_1:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #102 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ByTagName if TYPE_CHECKING or _coconut_type(ByTagName) is _coconut_type else _coconut_checkable(ByTagName)):  #102 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, ByTagName, 'ByTagName', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_11  #102 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_1 = True  #102 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #102 (line in Coconut source)
                        _coconut_match_check_1 = None  #102 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, ByTagName, 'ByTagName', 1, ())  #102 (line in Coconut source)
            if _coconut_match_check_1:  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)
                c = _coconut_match_set_name_c  #102 (line in Coconut source)

                return bool(element(x)(c))  #102 (line in Coconut source)

        if not _coconut_match_check_1:  #103 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #103 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #103 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #103 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, ByAttrExists if TYPE_CHECKING or _coconut_type(ByAttrExists) is _coconut_type else _coconut_checkable(ByAttrExists)):  #103 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_13, ByAttrExists, 'ByAttrExists', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_14  #103 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #103 (line in Coconut source)
                        if not _coconut_match_kwargs:  #103 (line in Coconut source)
                            _coconut_match_check_1 = True  #103 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #103 (line in Coconut source)
                        _coconut_match_check_1 = None  #103 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, ByAttrExists, 'ByAttrExists', 1, ())  #103 (line in Coconut source)
            if _coconut_match_check_1:  #103 (line in Coconut source)
                x = _coconut_match_set_name_x  #103 (line in Coconut source)
                c = _coconut_match_set_name_c  #103 (line in Coconut source)

                return bool(hasAttribute(x)(c))  #103 (line in Coconut source)

        if not _coconut_match_check_1:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #104 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #104 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ByAttrEquals if TYPE_CHECKING or _coconut_type(ByAttrEquals) is _coconut_type else _coconut_checkable(ByAttrEquals)):  #104 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, ByAttrEquals, 'ByAttrEquals', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_17  #104 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_18[1]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_1 = True  #104 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #104 (line in Coconut source)
                        _coconut_match_check_1 = None  #104 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_16, ByAttrEquals, 'ByAttrEquals', 2, ())  #104 (line in Coconut source)
            if _coconut_match_check_1:  #104 (line in Coconut source)
                x = _coconut_match_set_name_x  #104 (line in Coconut source)
                v = _coconut_match_set_name_v  #104 (line in Coconut source)
                c = _coconut_match_set_name_c  #104 (line in Coconut source)

                return bool(attributeIs(x, v)(c))  #104 (line in Coconut source)

        if not _coconut_match_check_1:  #105 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #105 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, ByAttrContains if TYPE_CHECKING or _coconut_type(ByAttrContains) is _coconut_type else _coconut_checkable(ByAttrContains)):  #105 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, ByAttrContains, 'ByAttrContains', 2)  # type: _coconut_matched_fields  #105 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_20  #105 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #105 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21[0]  #105 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_21[1]  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #105 (line in Coconut source)
                        _coconut_match_check_1 = None  #105 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, ByAttrContains, 'ByAttrContains', 2, ())  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                x = _coconut_match_set_name_x  #105 (line in Coconut source)
                v = _coconut_match_set_name_v  #105 (line in Coconut source)
                c = _coconut_match_set_name_c  #105 (line in Coconut source)

                return _coconut_tail_call_of(_attribute_is)(x, c, (_coconut_partial(_coconut_in, v)))  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, ByAttrStarts if TYPE_CHECKING or _coconut_type(ByAttrStarts) is _coconut_type else _coconut_checkable(ByAttrStarts)):  #106 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, ByAttrStarts, 'ByAttrStarts', 2)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_23  #106 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #106 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_24[1]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #106 (line in Coconut source)
                        _coconut_match_check_1 = None  #106 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, ByAttrStarts, 'ByAttrStarts', 2, ())  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                x = _coconut_match_set_name_x  #106 (line in Coconut source)
                v = _coconut_match_set_name_v  #106 (line in Coconut source)
                c = _coconut_match_set_name_c  #106 (line in Coconut source)

                return _coconut_tail_call_of(_attribute_is)(x, c, _coconut.operator.methodcaller("startswith", v))  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #107 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, ByAttrEnds if TYPE_CHECKING or _coconut_type(ByAttrEnds) is _coconut_type else _coconut_checkable(ByAttrEnds)):  #107 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_25, ByAttrEnds, 'ByAttrEnds', 2)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_26  #107 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #107 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #107 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_27[1]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_1 = True  #107 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #107 (line in Coconut source)
                        _coconut_match_check_1 = None  #107 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_25, ByAttrEnds, 'ByAttrEnds', 2, ())  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                x = _coconut_match_set_name_x  #107 (line in Coconut source)
                v = _coconut_match_set_name_v  #107 (line in Coconut source)
                c = _coconut_match_set_name_c  #107 (line in Coconut source)

                return _coconut_tail_call_of(_attribute_is)(x, c, _coconut.operator.methodcaller("endswith", v))  #107 (line in Coconut source)



        if not _coconut_match_check_1:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #98 (line in Coconut source)




__all__ = [  #110 (line in Coconut source)
    "findBySelector",  #111 (line in Coconut source)
    "findAttributeBySelector",  #112 (line in Coconut source)
    "HtmlLBS",  #113 (line in Coconut source)
    "Query",  #114 (line in Coconut source)
    "runQuery",  #115 (line in Coconut source)
    "SelectorGroup",  #116 (line in Coconut source)
    "DirectChildren",  #117 (line in Coconut source)
    "DeepChildren",  #118 (line in Coconut source)
    "Selector",  #119 (line in Coconut source)
    "ById",  #120 (line in Coconut source)
    "ByClass",  #121 (line in Coconut source)
    "ByTagName",  #122 (line in Coconut source)
    "ByAttrExists",  #123 (line in Coconut source)
    "ByAttrEquals",  #124 (line in Coconut source)
    "ByAttrContains",  #125 (line in Coconut source)
    "ByAttrStarts",  #126 (line in Coconut source)
    "ByAttrEnds",  #127 (line in Coconut source)
    "parseQuery"]  #128 (line in Coconut source)
