#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x295355d1

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/MSF/List.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.MSF.List: MSFs in a ListT, which give several outputs, and go
on from each of them separately.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import lift  #8 (line in Coconut source)
from prelude.base.foldable import mapM  #9 (line in Coconut source)
from prelude.Control.Monad import foldM  #10 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import MSF  #11 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import AnyMSF  #11 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import asMSF  #11 (line in Coconut source)
from prelude.ListT import ListT  #12 (line in Coconut source)
from prelude.ListT import fromFoldable  #12 (line in Coconut source)
from prelude.ListT import toList  #12 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #15 (line in Coconut source)

@_coconut_tco  #19 (line in Coconut source)
def widthFirst(msf: AnyMSF[T.Any, _coconut_typevar_A_0, _coconut_typevar_B_0]) -> MSF[T.Any, _coconut_typevar_A_0, T.List[_coconut_typevar_B_0]]:  #15 (line in Coconut source)
    """
    widthFirst :: Monad m => MSF (ListT m) a b -> MSF m a [b]
    -- all of them, each step
    """  #19 (line in Coconut source)
    return _coconut_tail_call_of(_all_of)([asMSF(msf),])  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(widthFirst)  #15 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def _all_of(msfs: _coconut.typing.Sequence[MSF[T.Any, T.Any, T.Any]]) -> MSF[T.Any, T.Any, T.Any]:  #23 (line in Coconut source)
    return _coconut_tail_call_of(MSF)(lambda x: fmap(  #24 (line in Coconut source)
        lambda results: (  #25 (line in Coconut source)
            [y for y, _ in flatten(results)],  #26 (line in Coconut source)
            _all_of([after for _, after in flatten(results)])),  #27 (line in Coconut source)
        mapM(lambda msf: fmap(list, toList(msf.unMSF(x))), msfs)))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #23 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #33 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def sequenceS(msfs: _coconut.typing.Sequence[AnyMSF[T.Any, _coconut_typevar_A_1, _coconut_typevar_B_1]]) -> MSF[T.Any, _coconut_typevar_A_1, _coconut_typevar_B_1]:  #33 (line in Coconut source)
    """
    sequenceS :: Monad m => [MSF m a b] -> MSF (ListT m) a b
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(MSF)(lambda x: (bind)(lift(mapM(lambda msf: asMSF(msf).unMSF(x), msfs)), (lambda results: (  #37 (line in Coconut source)
        fromFoldable([(y, sequenceS([after,])) for y, after in results])))))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceS)  #33 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #42 (line in Coconut source)

@_coconut_tco  #46 (line in Coconut source)
def mapMSF(msf: AnyMSF[_coconut_typevar_M_0, _coconut_typevar_A_2, _coconut_typevar_B_2]) -> MSF[_coconut_typevar_M_0, _coconut.typing.Sequence[_coconut_typevar_A_2], _coconut.typing.Sequence[_coconut_typevar_B_2]]:  #42 (line in Coconut source)
    """
    mapMSF :: Monad m => MSF m a b -> MSF m [a] [b]
    -- one step for each of the inputs in a list
    """  #46 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #47 (line in Coconut source)
        if TYPE_CHECKING:  #47 (line in Coconut source)
            xs = _coconut.typing.cast(_coconut.typing.Any, None)  #47 (line in Coconut source)
        else:  #47 (line in Coconut source)
            try: xs = _coconut_lambda_locals_0['xs'] if 'xs' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #47 (line in Coconut source)
            except _coconut.NameError: pass  #47 (line in Coconut source)
        if TYPE_CHECKING:  #47 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((ys, mapMSF(after))) for [after, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #48 (line in Coconut source)
        else:  #47 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #47 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
                if TYPE_CHECKING:  #47 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #47 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut.unmatched  #47 (line in Coconut source)
                    after = _coconut.unmatched  #47 (line in Coconut source)
                    ys = _coconut.unmatched  #47 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #47 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((after, ys))', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #47 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #47 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((after, ys))', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_0[0]  #47 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_0[1]  #47 (line in Coconut source)
                if _coconut_match_kwargs:  #47 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((after, ys))', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
                after = _coconut_match_set_name_after  #47 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #47 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #47 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((after, ys))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #47 (line in Coconut source)
                return (ys, mapMSF(after))  #48 (line in Coconut source)

        return _coconut_lambda_0  #47 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #47 (line in Coconut source)
        if TYPE_CHECKING:  #47 (line in Coconut source)
            xs = _coconut.typing.cast(_coconut.typing.Any, None)  #47 (line in Coconut source)
        else:  #47 (line in Coconut source)
            try: xs = _coconut_lambda_locals_1['xs'] if 'xs' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #47 (line in Coconut source)
            except _coconut.NameError: pass  #47 (line in Coconut source)
        @_coconut_tco  #47 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0, x')  #47 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_set_name_now = _coconut.unmatched  #47 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut.unmatched  #47 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #47 (line in Coconut source)
                now = _coconut.unmatched  #47 (line in Coconut source)
                ys = _coconut.unmatched  #47 (line in Coconut source)
                x = _coconut.unmatched  #47 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #47 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
            if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((now, ys), x)', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #47 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #47 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((now, ys), x)', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
            _coconut_match_set_name_now = _coconut_match_temp_1[0]  #47 (line in Coconut source)
            _coconut_match_set_name_ys = _coconut_match_temp_1[1]  #47 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2  #47 (line in Coconut source)
            if _coconut_match_kwargs:  #47 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((now, ys), x)', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
            now = _coconut_match_set_name_now  #47 (line in Coconut source)
            ys = _coconut_match_set_name_ys  #47 (line in Coconut source)
            x = _coconut_match_set_name_x  #47 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #47 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((now, ys), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #47 (line in Coconut source)
            def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #47 (line in Coconut source)
                if TYPE_CHECKING:  #47 (line in Coconut source)
                    xs = _coconut.typing.cast(_coconut.typing.Any, None)  #47 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    try: xs = _coconut_lambda_locals_2['xs'] if 'xs' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #47 (line in Coconut source)
                    except _coconut.NameError: pass  #47 (line in Coconut source)
                if TYPE_CHECKING:  #47 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((after, [*ys, y])) for [y,  #51 (line in Coconut source)
                        after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #48 (line in Coconut source)
                else:  #47 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #47 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #47 (line in Coconut source)
                        if TYPE_CHECKING:  #47 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut.unmatched  #47 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut.unmatched  #47 (line in Coconut source)
                            y = _coconut.unmatched  #51 (line in Coconut source)
                            after = _coconut.unmatched  #51 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #51 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #47 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #47 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[0]  #47 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #47 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_3[0]  #47 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut_match_temp_3[1]  #47 (line in Coconut source)
                        if _coconut_match_kwargs:  #47 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #47 (line in Coconut source)
                        y = _coconut_match_set_name_y  #47 (line in Coconut source)
                        after = _coconut_match_set_name_after  #47 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #47 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #47 (line in Coconut source)
                        return (after, [*ys, y])  #51 (line in Coconut source)

                return _coconut_lambda_2  #47 (line in Coconut source)
            return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((after, [*ys, y])) for [y,  #51 (line in Coconut source)
                after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: xs, )))))  #48 (line in Coconut source)
                        , now.unMSF(x))  #51 (line in Coconut source)

        return _coconut_lambda_1  #47 (line in Coconut source)
    return _coconut_tail_call_of(MSF)(lambda xs: fmap(  #47 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((ys, mapMSF(after))) for [after, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: xs, ))))),  #48 (line in Coconut source)
        foldM(  #49 (line in Coconut source)
            (_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: xs, )))),  #50 (line in Coconut source)
            (asMSF(msf), []),  #53 (line in Coconut source)
            xs)))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMSF)  #42 (line in Coconut source)


__all__ = ["ListT", "widthFirst", "sequenceS", "mapMSF"]  #59 (line in Coconut source)
