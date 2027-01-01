#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf48b0f66

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/MSF/Writer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.MSF.Writer: MSFs in a WriterT, whose log can be an output.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #8 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #8 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import MSF  #9 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import AnyMSF  #9 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import morphGS  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #12 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #12 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #12 (line in Coconut source)

@_coconut_tco  #15 (line in Coconut source)
def writerS(msf: AnyMSF[T.Any, _coconut_typevar_A_0, (_coconut.typing.Tuple[_coconut_typevar_W_0, _coconut_typevar_B_0])]) -> MSF[T.Any, _coconut_typevar_A_0, _coconut_typevar_B_0]:  #12 (line in Coconut source)
    """
    writerS :: (Monad m, Monoid w) => MSF m a (w, b) -> MSF (WriterT w m) a b
    """  #15 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #16 (line in Coconut source)
        if TYPE_CHECKING:  #16 (line in Coconut source)
            f = x = _coconut.typing.cast(_coconut.typing.Any, None)  #17 (line in Coconut source)
        else:  #16 (line in Coconut source)
            try: f = _coconut_lambda_locals_0['f'] if 'f' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #16 (line in Coconut source)
            except _coconut.NameError: pass  #16 (line in Coconut source)
            try: x = _coconut_lambda_locals_0['x'] if 'x' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #16 (line in Coconut source)
            except _coconut.NameError: pass  #16 (line in Coconut source)
        if TYPE_CHECKING:  #16 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(((y, after), w)) for [_coconut_lambda_arg_0_0, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [w, y] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #17 (line in Coconut source)
        else:  #16 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #16 (line in Coconut source)
            def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #16 (line in Coconut source)
                if TYPE_CHECKING:  #16 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut.unmatched  #16 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #16 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #16 (line in Coconut source)
                    w = _coconut.unmatched  #17 (line in Coconut source)
                    y = _coconut.unmatched  #17 (line in Coconut source)
                    after = _coconut.unmatched  #17 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #16 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #16 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #16 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((w, y), after))', _coconut_match_args, _coconut_match_kwargs)  #16 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #16 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #16 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((w, y), after))', _coconut_match_args, _coconut_match_kwargs)  #16 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #16 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_0[1]  #16 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #16 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((w, y), after))', _coconut_match_args, _coconut_match_kwargs)  #16 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_1[0]  #16 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1[1]  #16 (line in Coconut source)
                if _coconut_match_kwargs:  #16 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((w, y), after))', _coconut_match_args, _coconut_match_kwargs)  #16 (line in Coconut source)
                w = _coconut_match_set_name_w  #16 (line in Coconut source)
                y = _coconut_match_set_name_y  #16 (line in Coconut source)
                after = _coconut_match_set_name_after  #16 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #16 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((w, y), after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #16 (line in Coconut source)
                return ((y, after), w)  #17 (line in Coconut source)

        return _coconut_lambda_0  #16 (line in Coconut source)
    return _coconut_tail_call_of(morphGS)(  #16 (line in Coconut source)
        lambda f, x: WriterT(fmap((((lambda _coconut_lambda_arg_0: ([(((y, after), w)) for [_coconut_lambda_arg_0_0, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [w, y] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: f, lambda: x, ))))), f(x))), msf)  #17 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writerS)  #12 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #21 (line in Coconut source)

@_coconut_tco  #24 (line in Coconut source)
def runWriterS(msf: AnyMSF[T.Any, _coconut_typevar_A_1, _coconut_typevar_B_1]) -> MSF[T.Any, _coconut_typevar_A_1, (_coconut.typing.Tuple[T.Any, _coconut_typevar_B_1])]:  #21 (line in Coconut source)
    """
    runWriterS :: Monad m => MSF (WriterT s m) a b -> MSF m a (s, b)
    """  #24 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #25 (line in Coconut source)
        if TYPE_CHECKING:  #25 (line in Coconut source)
            f = x = _coconut.typing.cast(_coconut.typing.Any, None)  #26 (line in Coconut source)
        else:  #25 (line in Coconut source)
            try: f = _coconut_lambda_locals_1['f'] if 'f' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #25 (line in Coconut source)
            except _coconut.NameError: pass  #25 (line in Coconut source)
            try: x = _coconut_lambda_locals_1['x'] if 'x' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #25 (line in Coconut source)
            except _coconut.NameError: pass  #25 (line in Coconut source)
        if TYPE_CHECKING:  #25 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(((w, y), after)) for [_coconut_lambda_arg_0_0, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [y, after] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #26 (line in Coconut source)
        else:  #25 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #25 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)
                if TYPE_CHECKING:  #25 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #25 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #25 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut.unmatched  #25 (line in Coconut source)
                    y = _coconut.unmatched  #26 (line in Coconut source)
                    after = _coconut.unmatched  #26 (line in Coconut source)
                    w = _coconut.unmatched  #26 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #25 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((y, after), w))', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #25 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #25 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((y, after), w))', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_temp_2[0]  #25 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_temp_2[1]  #25 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #25 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((y, after), w))', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3[0]  #25 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_3[1]  #25 (line in Coconut source)
                if _coconut_match_kwargs:  #25 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((y, after), w))', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)
                y = _coconut_match_set_name_y  #25 (line in Coconut source)
                after = _coconut_match_set_name_after  #25 (line in Coconut source)
                w = _coconut_match_set_name_w  #25 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #25 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((y, after), w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #25 (line in Coconut source)
                return ((w, y), after)  #26 (line in Coconut source)

        return _coconut_lambda_1  #25 (line in Coconut source)
    return _coconut_tail_call_of(morphGS)(  #25 (line in Coconut source)
        lambda f, x: fmap((((lambda _coconut_lambda_arg_0: ([(((w, y), after)) for [_coconut_lambda_arg_0_0, w] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [y, after] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: f, lambda: x, ))))), runWriterT(f(x))), msf)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWriterS)  #21 (line in Coconut source)


__all__ = ["WriterT", "runWriterT", "writerS", "runWriterS"]  #30 (line in Coconut source)
