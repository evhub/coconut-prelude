#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf36209d4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Prettyprinter/Render/Util/StackMachine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prettyprinter.Render.Util.StackMachine (the prettyprinter package):
renderers that write something where each annotation starts and ends.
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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

from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.foldable import sequenceA  #9 (line in Coconut source)
from prelude.Prettyprinter import SimpleDocStream  #10 (line in Coconut source)
from prelude.Prettyprinter import SimpleDoc  #10 (line in Coconut source)
from prelude.Prettyprinter import SText  #10 (line in Coconut source)
from prelude.Prettyprinter import SLine  #10 (line in Coconut source)
from prelude.Prettyprinter import SAnnPush  #10 (line in Coconut source)
from prelude.Prettyprinter import SAnnPop  #10 (line in Coconut source)


def _closing(opened: T.Any, elem: SimpleDoc) -> T.Any:  #20 (line in Coconut source)
    """The annotations that are open after elem (innermost first, as a cons list)."""  #21 (line in Coconut source)
    _coconut_case_match_to_0 = elem  #22 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #23 (line in Coconut source)
        _coconut_match_set_name_ann = _coconut.unmatched  #23 (line in Coconut source)
        ann = _coconut.unmatched  #23 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, SAnnPush if TYPE_CHECKING or _coconut_type(SAnnPush) is _coconut_type else _coconut_checkable(SAnnPush)):  #23 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, SAnnPush, 'SAnnPush', 1)  # type: _coconut_matched_fields  #23 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #23 (line in Coconut source)
            _coconut_match_set_name_ann = _coconut_match_temp_0[0]  #23 (line in Coconut source)
            _coconut_case_match_check_0 = True  #23 (line in Coconut source)
    if _coconut_case_match_check_0:  #23 (line in Coconut source)
        ann = _coconut_match_set_name_ann  #23 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #23 (line in Coconut source)
        return (ann, opened)  #23 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #24 (line in Coconut source)
        if TYPE_CHECKING:  #24 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #24 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SAnnPop if TYPE_CHECKING or _coconut_type(SAnnPop) is _coconut_type else _coconut_checkable(SAnnPop)):  #24 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, SAnnPop, 'SAnnPop', 0)  # type: _coconut_matched_fields  #24 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #24 (line in Coconut source)
                _coconut_case_match_check_0 = True  #24 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #24 (line in Coconut source)
            return opened[1]  #24 (line in Coconut source)
    return opened  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closing)  #20 (line in Coconut source)


def _pieces(  #28 (line in Coconut source)
    text: _coconut.typing.Callable[[str], T.Any],  #29 (line in Coconut source)
    start: _coconut.typing.Callable[[T.Any], T.Any],  #30 (line in Coconut source)
    end: _coconut.typing.Callable[[T.Any], T.Any],  #31 (line in Coconut source)
    stream: SimpleDocStream  #32 (line in Coconut source)
    ) -> T.List[T.Any]:  #33 (line in Coconut source)
    return [  #34 (line in Coconut source)
        _piece(text, start, end, elem, opened)  #35 (line in Coconut source)
        for elem, opened in zip(stream, scan(_closing, stream, ()))]  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #28 (line in Coconut source)


if TYPE_CHECKING:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def _piece(text: _coconut.typing.Callable[[str], T.Any], start: _coconut.typing.Callable[[T.Any], T.Any], end: _coconut.typing.Callable[[T.Any], T.Any], elem: SimpleDoc, opened: T.Any) -> T.Any:  #40 (line in Coconut source)
        """What to write for elem, given the annotations that are open before it."""  #40 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #40 (line in Coconut source)
            if _coconut.isinstance(elem, _coconut.unhandled_data_type(SText, 1)[0] or SText) or _coconut.isinstance(elem, _coconut.unhandled_data_type(SLine, 1)[0] or SLine) or _coconut.isinstance(elem, _coconut.unhandled_data_type(SAnnPush, 1)[0] or SAnnPush):  #40 (line in Coconut source)
                pass  #40 (line in Coconut source)
            elif _coconut.isinstance(elem, _coconut.unhandled_data_type(SAnnPop, 0)[0] or SAnnPop):  #40 (line in Coconut source)
                _coconut.match_unhandled(elem)  #40 (line in Coconut source)
                if _coconut.isinstance(opened, _coconut.tuple) and _coconut.len(opened) == 2:  #40 (line in Coconut source)
                    pass  #40 (line in Coconut source)
                else:  #40 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(opened, opened if not _coconut.isinstance(opened, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #40 (line in Coconut source)
            else:  #40 (line in Coconut source)
                _coconut.match_must_be_total(elem)  #40 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, SText, 'SText', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, SLine, 'SLine', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, SAnnPush, 'SAnnPush', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, SAnnPop, 'SAnnPop', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        if _coconut.isinstance(elem, SText):  #49 (line in Coconut source)
            string = _coconut.data_fields_tuple(_coconut.fields_of(SText)(elem))[0]  #49 (line in Coconut source)
            return text(string)  #49 (line in Coconut source)
        if _coconut.isinstance(elem, SLine):  #50 (line in Coconut source)
            indent = _coconut.data_fields_tuple(_coconut.fields_of(SLine)(elem))[0]  #50 (line in Coconut source)
            return text("\n" + " " * indent)  #50 (line in Coconut source)
        if _coconut.isinstance(elem, SAnnPush):  #51 (line in Coconut source)
            _coconut_case_ann_0 = _coconut.data_fields_tuple(_coconut.fields_of(SAnnPush)(elem))[0]  #51 (line in Coconut source)
            return start(_coconut_case_ann_0)  #51 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(SAnnPop, _coconut.typing.cast(SAnnPop, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #52 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((opened,)))  #52 (line in Coconut source)
        _coconut_case_item_0 = opened  #52 (line in Coconut source)
        if _coconut.is_instance(elem, _coconut_case_instance_0) and _coconut.bool():  #52 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #52 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #52 (line in Coconut source)
            _coconut_case_ann_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
            return end(_coconut_case_ann_1)  #52 (line in Coconut source)


        raise _coconut.NotImplementedError  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    @_coconut_match_params('5 text, start, end, elem, opened', {"text": '_coconut.typing.Callable[[str], T.Any]', "start": '_coconut.typing.Callable[[T.Any], T.Any]', "end": '_coconut.typing.Callable[[T.Any], T.Any]', "elem": 'SimpleDoc', "opened": 'T.Any', "return": 'T.Any'})  #40 (line in Coconut source)
    def _piece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
        """What to write for elem, given the annotations that are open before it."""  #40 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("text" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #49 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[3]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, SText if TYPE_CHECKING or _coconut_type(SText) is _coconut_type else _coconut_checkable(SText)):  #49 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, SText, 'SText', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_string = _coconut_match_temp_3[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_0 = True  #49 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #49 (line in Coconut source)
                        _coconut_match_check_0 = None  #49 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, SText, 'SText', 1, ())  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                text = _coconut_match_set_name_text  #49 (line in Coconut source)
                string = _coconut_match_set_name_string  #49 (line in Coconut source)

                return _coconut_tail_call_of(text)(string)  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("text" not in _coconut_match_kwargs):  #50 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #50 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, SLine if TYPE_CHECKING or _coconut_type(SLine) is _coconut_type else _coconut_checkable(SLine)):  #50 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, SLine, 'SLine', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #50 (line in Coconut source)
                        _coconut_match_set_name_indent = _coconut_match_temp_5[0]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_0 = True  #50 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #50 (line in Coconut source)
                        _coconut_match_check_0 = None  #50 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, SLine, 'SLine', 1, ())  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)
                text = _coconut_match_set_name_text  #50 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #50 (line in Coconut source)

                return _coconut_tail_call_of(text)("\n" + " " * indent)  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("start" not in _coconut_match_kwargs):  #51 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_args[1]  #51 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3]  #51 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, SAnnPush if TYPE_CHECKING or _coconut_type(SAnnPush) is _coconut_type else _coconut_checkable(SAnnPush)):  #51 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, SAnnPush, 'SAnnPush', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #51 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_7[0]  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #51 (line in Coconut source)
                        _coconut_match_check_0 = None  #51 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, SAnnPush, 'SAnnPush', 1, ())  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                start = _coconut_match_set_name_start  #51 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #51 (line in Coconut source)

                return _coconut_tail_call_of(start)(ann)  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("end" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[2]  #52 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3]  #52 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[4]  #52 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, SAnnPop if TYPE_CHECKING or _coconut_type(SAnnPop) is _coconut_type else _coconut_checkable(SAnnPop))) and ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2):  #52 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, SAnnPop, 'SAnnPop', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                    _coconut_match_set_name_ann = _coconut_match_temp_9[0]  #52 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #52 (line in Coconut source)
                        _coconut_match_check_0 = None  #52 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, SAnnPop, 'SAnnPop', 0, ())  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)
                end = _coconut_match_set_name_end  #52 (line in Coconut source)
                ann = _coconut_match_set_name_ann  #52 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #52 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, _, end, SAnnPop(), (ann, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #52 (line in Coconut source)

                return _coconut_tail_call_of(end)(ann)  #52 (line in Coconut source)



        if not _coconut_match_check_0:  #40 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _piece', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #40 (line in Coconut source)




@_coconut_tco  #55 (line in Coconut source)
def renderSimplyDecorated(  #55 (line in Coconut source)
    text: _coconut.typing.Callable[[str], T.Any],  #56 (line in Coconut source)
    start: _coconut.typing.Callable[[T.Any], T.Any],  #57 (line in Coconut source)
    end: _coconut.typing.Callable[[T.Any], T.Any],  #58 (line in Coconut source)
    stream: SimpleDocStream  #59 (line in Coconut source)
    ) -> T.Any:  #60 (line in Coconut source)
    """
    renderSimplyDecorated :: Monoid out => (Text -> out) -> (ann -> out) -> (ann -> out) -> SimpleDocStream ann -> out
    -- with start(ann) and end(ann) around what's annotated:
    --  renderSimplyDecorated(ident, const(">>>"), const("<<<"), stream)
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)(_pieces(text, start, end, stream))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSimplyDecorated)  #55 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def renderSimplyDecoratedA(  #69 (line in Coconut source)
    text: _coconut.typing.Callable[[str], T.Any],  #70 (line in Coconut source)
    start: _coconut.typing.Callable[[T.Any], T.Any],  #71 (line in Coconut source)
    end: _coconut.typing.Callable[[T.Any], T.Any],  #72 (line in Coconut source)
    stream: SimpleDocStream  #73 (line in Coconut source)
    ) -> T.Any:  #74 (line in Coconut source)
    """
    renderSimplyDecoratedA :: (Applicative f, Monoid out) => (Text -> f out) -> (ann -> f out) -> (ann -> f out) -> SimpleDocStream ann -> f out
    -- renderSimplyDecorated with effects
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(mconcat, sequenceA(_pieces(text, start, end, stream)))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderSimplyDecoratedA)  #69 (line in Coconut source)


__all__ = [  #82 (line in Coconut source)
    "renderSimplyDecorated",  #83 (line in Coconut source)
    "renderSimplyDecoratedA"]  #84 (line in Coconut source)
