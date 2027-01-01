#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x940d0e6d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/CSS/Render.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.CSS.Render (from the css-text package): CSS from what Text.CSS.Parse
makes of it.

    toLazyText(renderBlocks([("foo", [("bar", "baz")])])) == "foo{bar:baz}"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.Data.Text.Lazy.Builder import Builder  #8 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import fromText  #8 (line in Coconut source)
from prelude.Text.CSS.Parse import AnyNestedBlock  #9 (line in Coconut source)
from prelude.Text.CSS.Parse import CssBlock  #9 (line in Coconut source)
from prelude.Text.CSS.Parse import LeafBlock  #9 (line in Coconut source)
from prelude.Text.CSS.Parse import NestedBlock  #9 (line in Coconut source)


@_coconut_tco  #12 (line in Coconut source)
def renderAttr(attr: (_coconut.typing.Tuple[str, str])) -> Builder:  #12 (line in Coconut source)
    """
    renderAttr :: (Text, Text) -> Builder
    """  #15 (line in Coconut source)
    return _coconut_tail_call_of(fromText)(":".join(attr))  #16 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAttr)  #12 (line in Coconut source)


@_coconut_tco  #19 (line in Coconut source)
def renderAttrs(attrs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> Builder:  #19 (line in Coconut source)
    """
    renderAttrs :: [(Text, Text)] -> Builder
    """  #22 (line in Coconut source)
    return _coconut_tail_call_of(fromText)(";".join([f"{name}:{value}" for name, value in attrs]))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAttrs)  #19 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def renderBlock(block: CssBlock) -> Builder:  #26 (line in Coconut source)
    """
    renderBlock :: (Text, [(Text, Text)]) -> Builder
    """  #29 (line in Coconut source)
    return _coconut_tail_call_of(_braced)(block[0], renderAttrs(block[1]))  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBlock)  #26 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def renderBlocks(blocks: _coconut.typing.Sequence[CssBlock]) -> Builder:  #33 (line in Coconut source)
    """
    renderBlocks :: [(Text, [(Text, Text)])] -> Builder
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(map(renderBlock, blocks))  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBlocks)  #33 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def _rendered(block: AnyNestedBlock) -> Builder:  #40 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #40 (line in Coconut source)
            if _coconut.isinstance(block, _coconut.unhandled_data_type(LeafBlock, 1)[0] or LeafBlock) or _coconut.isinstance(block, _coconut.unhandled_data_type(NestedBlock, 2)[0] or NestedBlock):  #40 (line in Coconut source)
                pass  #40 (line in Coconut source)
            else:  #40 (line in Coconut source)
                _coconut.match_must_be_total(block)  #40 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, LeafBlock, 'LeafBlock', 1)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, NestedBlock, 'NestedBlock', 2)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        if _coconut.isinstance(block, LeafBlock):  #42 (line in Coconut source)
            _coconut_case_block_0 = _coconut.data_fields_tuple(_coconut.fields_of(LeafBlock)(block))[0]  #42 (line in Coconut source)
            return renderBlock(_coconut_case_block_0)  #42 (line in Coconut source)
        if _coconut.isinstance(block, NestedBlock):  #43 (line in Coconut source)
            selector = _coconut.data_fields_tuple(_coconut.fields_of(NestedBlock)(block))[0]  #43 (line in Coconut source)
            blocks = _coconut.data_fields_tuple(_coconut.fields_of(NestedBlock)(block))[1]  #43 (line in Coconut source)
            return _braced(selector, renderNestedBlocks(blocks))  #43 (line in Coconut source)


        raise _coconut.NotImplementedError  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    @_coconut_match_params('1 block', {"block": 'AnyNestedBlock', "return": 'Builder'})  #40 (line in Coconut source)
    def _rendered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #42 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, LeafBlock if TYPE_CHECKING or _coconut_type(LeafBlock) is _coconut_type else _coconut_checkable(LeafBlock)):  #42 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, LeafBlock, 'LeafBlock', 1)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #42 (line in Coconut source)
                        _coconut_match_set_name_block = _coconut_match_temp_1[0]  #42 (line in Coconut source)
                        if not _coconut_match_kwargs:  #42 (line in Coconut source)
                            _coconut_match_check_0 = True  #42 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #42 (line in Coconut source)
                        _coconut_match_check_0 = None  #42 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, LeafBlock, 'LeafBlock', 1, ())  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                block = _coconut_match_set_name_block  #42 (line in Coconut source)

                return _coconut_tail_call_of(renderBlock)(block)  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #43 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, NestedBlock if TYPE_CHECKING or _coconut_type(NestedBlock) is _coconut_type else _coconut_checkable(NestedBlock)):  #43 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, NestedBlock, 'NestedBlock', 2)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #43 (line in Coconut source)
                        _coconut_match_set_name_selector = _coconut_match_temp_3[0]  #43 (line in Coconut source)
                        _coconut_match_set_name_blocks = _coconut_match_temp_3[1]  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #43 (line in Coconut source)
                        _coconut_match_check_0 = None  #43 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, NestedBlock, 'NestedBlock', 2, ())  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                selector = _coconut_match_set_name_selector  #43 (line in Coconut source)
                blocks = _coconut_match_set_name_blocks  #43 (line in Coconut source)

                return _coconut_tail_call_of(_braced)(selector, renderNestedBlocks(blocks))  #43 (line in Coconut source)



        if not _coconut_match_check_0:  #40 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _rendered', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #40 (line in Coconut source)




@_coconut_tco  #46 (line in Coconut source)
def renderNestedBlocks(blocks: _coconut.typing.Sequence[AnyNestedBlock]) -> Builder:  #46 (line in Coconut source)
    """
    renderNestedBlocks :: [NestedBlock] -> Builder
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(_joined)(map(_rendered, blocks))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderNestedBlocks)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _braced(selector: str, inside: Builder) -> Builder:  #53 (line in Coconut source)
    return _coconut_tail_call_of(_joined)([fromText(selector + "{"), inside, fromText("}")])  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_braced)  #53 (line in Coconut source)


def _joined(builders: _coconut.typing.Iterable[Builder]) -> Builder:  #57 (line in Coconut source)
    return reduce(lambda acc, b: acc.__mappend__(b), builders, fromText(""))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #57 (line in Coconut source)


__all__ = [  #61 (line in Coconut source)
    "renderNestedBlocks",  #62 (line in Coconut source)
    "renderBlocks",  #63 (line in Coconut source)
    "renderBlock",  #64 (line in Coconut source)
    "renderAttrs",  #65 (line in Coconut source)
    "renderAttr"]  #66 (line in Coconut source)
