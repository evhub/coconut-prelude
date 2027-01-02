#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6e863a4a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/XML/Markup.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.XML.Markup (not in Haskell, where it's in Text.XML): what elements, nodes,
and documents are as HTML, for toHtml.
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



from prelude.base.classes import mappend  #6 (line in Coconut source)
from prelude.base.classes import mconcat  #6 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #7 (line in Coconut source)
from prelude.Text.Blaze.Html import preEscapedToHtml  #7 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #7 (line in Coconut source)
from prelude.Text.Blaze.Html5 import docType  #8 (line in Coconut source)
from prelude.Text.Blaze.Internal import customAttribute  #9 (line in Coconut source)
from prelude.Text.Blaze.Internal import customLeaf  #9 (line in Coconut source)
from prelude.Text.Blaze.Internal import customParent  #9 (line in Coconut source)
from prelude.Text.Blaze.Internal import _coconut_op_U21  #9 (line in Coconut source)
from prelude.Text.XML import Document  #15 (line in Coconut source)
from prelude.Text.XML import Element  #15 (line in Coconut source)
from prelude.Text.XML import Node  #15 (line in Coconut source)
from prelude.Text.XML import NodeContent  #15 (line in Coconut source)
from prelude.Text.XML import NodeElement  #15 (line in Coconut source)

_VOID = _coconut.frozenset([*"""
    area base br col command embed hr img input keygen link meta param source
    track wbr
""".split()])  #20 (line in Coconut source)

_IE_COND = "{http://www.snoyman.com/xml2html}ie-cond"  #22 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    @_coconut_tco  #25 (line in Coconut source)
    def nodeMarkup(node: Node) -> Html:  #25 (line in Coconut source)
        """toMarkup, for a Node"""  #25 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, NodeElement, 'NodeElement', 1)  # type: _coconut_matched_fields  #28 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
        if _coconut.isinstance(node, NodeElement):  #28 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(NodeElement)(node))[0]  #28 (line in Coconut source)
            return elementMarkup(element)  #28 (line in Coconut source)
        if _coconut.isinstance(node, NodeContent):  #29 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(NodeContent)(node))[0]  #29 (line in Coconut source)
            return toHtml(text)  #29 (line in Coconut source)
        return mconcat([toHtml(""),])  #30 (line in Coconut source)


else:  #25 (line in Coconut source)
    @_coconut_tco  #25 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": 'Html'})  #25 (line in Coconut source)
    def nodeMarkup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)
        """toMarkup, for a Node"""  #25 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
        if not _coconut_match_check_0:  #28 (line in Coconut source)
            if _coconut_match_args_len == 1:  #28 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #28 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NodeElement if TYPE_CHECKING or _coconut_type(NodeElement) is _coconut_type else _coconut_checkable(NodeElement)):  #28 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, NodeElement, 'NodeElement', 1)  # type: _coconut_matched_fields  #28 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #28 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_1[0]  #28 (line in Coconut source)
                        if not _coconut_match_kwargs:  #28 (line in Coconut source)
                            _coconut_match_check_0 = True  #28 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #28 (line in Coconut source)
                        _coconut_match_check_0 = None  #28 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, NodeElement, 'NodeElement', 1, ())  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                element = _coconut_match_set_name_element  #28 (line in Coconut source)

                return _coconut_tail_call_of(elementMarkup)(element)  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            if _coconut_match_args_len == 1:  #29 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #29 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, NodeContent if TYPE_CHECKING or _coconut_type(NodeContent) is _coconut_type else _coconut_checkable(NodeContent)):  #29 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #29 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #29 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[0]  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #29 (line in Coconut source)
                        _coconut_match_check_0 = None  #29 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, NodeContent, 'NodeContent', 1, ())  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                text = _coconut_match_set_name_text  #29 (line in Coconut source)

                return _coconut_tail_call_of(toHtml)(text)  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                    _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)

                return _coconut_tail_call_of(mconcat)([toHtml(""),])  #30 (line in Coconut source)



        if not _coconut_match_check_0:  #25 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def nodeMarkup', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #25 (line in Coconut source)




if TYPE_CHECKING:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def _children(tag: str, nodes: _coconut.typing.Sequence[Node]) -> Html:  #33 (line in Coconut source)
        """What's in an element, which isn't escaped in a style or script."""  #33 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
        _coconut_case_item_0 = tag  #36 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((nodes,)))  #36 (line in Coconut source)
        _coconut_case_item_1 = nodes  #36 (line in Coconut source)
        if _coconut.bool():  #36 (line in Coconut source)
            assert (_coconut_case_item_0 == "style" or _coconut_case_item_0 == "script")  #36 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #36 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #36 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, NodeContent)  #36 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(NodeContent)(_coconut_case_item_2))[0]  #36 (line in Coconut source)
            return preEscapedToHtml(text)  #36 (line in Coconut source)
        return mconcat([toHtml(""), *map(nodeMarkup, nodes)])  #37 (line in Coconut source)


else:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    @_coconut_match_params('1 tag, nodes', {"tag": 'str', "nodes": '_coconut.typing.Sequence[Node]', "return": 'Html'})  #33 (line in Coconut source)
    def _children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
        """What's in an element, which isn't escaped in a style or script."""  #33 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #33 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
        if not _coconut_match_check_1:  #36 (line in Coconut source)
            if _coconut_match_args_len == 2:  #36 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #36 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #36 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 1):  #36 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5[0]  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, NodeContent if TYPE_CHECKING or _coconut_type(NodeContent) is _coconut_type else _coconut_checkable(NodeContent)):  #36 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #36 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #36 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_7[0]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_1 = True  #36 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #36 (line in Coconut source)
                            _coconut_match_check_1 = None  #36 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_6, NodeContent, 'NodeContent', 1, ())  #36 (line in Coconut source)
            if _coconut_match_check_1:  #36 (line in Coconut source)
                _coconut_match_check_1 = False  #36 (line in Coconut source)
                if not _coconut_match_check_1:  #36 (line in Coconut source)
                    if _coconut_match_temp_4 == "style":  #36 (line in Coconut source)
                        _coconut_match_check_1 = True  #36 (line in Coconut source)

                if not _coconut_match_check_1:  #36 (line in Coconut source)
                    if _coconut_match_temp_4 == "script":  #36 (line in Coconut source)
                        _coconut_match_check_1 = True  #36 (line in Coconut source)

            if _coconut_match_check_1:  #36 (line in Coconut source)
                text = _coconut_match_set_name_text  #36 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #36 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case("style" | "script", [NodeContent(text)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #36 (line in Coconut source)

                return _coconut_tail_call_of(preEscapedToHtml)(text)  #36 (line in Coconut source)

        if not _coconut_match_check_1:  #37 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("nodes" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("nodes")  #37 (line in Coconut source)
                _coconut_match_set_name_nodes = _coconut_match_temp_8  #37 (line in Coconut source)
                if not _coconut_match_kwargs:  #37 (line in Coconut source)
                    _coconut_match_check_1 = True  #37 (line in Coconut source)
            if _coconut_match_check_1:  #37 (line in Coconut source)
                nodes = _coconut_match_set_name_nodes  #37 (line in Coconut source)

                return _coconut_tail_call_of(mconcat)([toHtml(""), *map(nodeMarkup, nodes)])  #37 (line in Coconut source)



        if not _coconut_match_check_1:  #33 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _children', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #33 (line in Coconut source)




@_coconut_tco  #40 (line in Coconut source)
def elementMarkup(element: Element) -> Html:  #40 (line in Coconut source)
    """
    toMarkup, for an Element. One that's called
    {http://www.snoyman.com/xml2html}ie-cond, with only a cond attribute, is a
    comment that's for some versions of Internet Explorer.
    """  #45 (line in Coconut source)
    tag = element.elementName.nameLocalName  #46 (line in Coconut source)
    attrs = [(name.nameLocalName, x) for name, x in element.elementAttributes.items()]  #47 (line in Coconut source)
    inside = _children(tag, element.elementNodes)  #48 (line in Coconut source)
    if str(element.elementName) == _IE_COND and [  #55 (line in Coconut source)
        name for name, _ in attrs] == ["cond",]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(mconcat)([  #50 (line in Coconut source)
                preEscapedToHtml(f"<!--[if {attrs[0][1]}]>"),  #51 (line in Coconut source)
                inside,  #52 (line in Coconut source)
                preEscapedToHtml("<![endif]-->")])  #53 (line in Coconut source)
    return reduce(  #57 (line in Coconut source)
            lambda markup, attr: (_coconut_op_U21)(markup, customAttribute(attr[0], attr[1])),  #58 (line in Coconut source)
            attrs,  #59 (line in Coconut source)
            customLeaf(tag, True) if tag in _VOID else customParent(tag, inside))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementMarkup)  #40 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def documentMarkup(document: Document) -> Html:  #65 (line in Coconut source)
    """toMarkup, for a Document"""  #66 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(docType, elementMarkup(document.documentRoot))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(documentMarkup)  #65 (line in Coconut source)


__all__ = [  #70 (line in Coconut source)
    "nodeMarkup",  #71 (line in Coconut source)
    "elementMarkup",  #72 (line in Coconut source)
    "documentMarkup"]  #73 (line in Coconut source)
