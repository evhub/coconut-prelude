#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x21a3c2be

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Haxl/Prelude.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Haxl.Prelude: what to import, beside the Prelude, for writing computations.

    from prelude import *
    from prelude.Haxl.Prelude import *
    from prelude.Haxl.Prelude import operator .==, operator .&&, operator .++

The operators work on the results of computations, whose requests are made
together: +, -, *, and / do as they are, and the others have a dot. .&& and .||
only run their second computation if they need it (unlike pAnd and pOr, which
run both at the same time).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import void  #16 (line in Coconut source)
from prelude.base.foldable import forM  #17 (line in Coconut source)
from prelude.base.foldable import mapM  #17 (line in Coconut source)
from prelude.base.foldable import sequence  #17 (line in Coconut source)
from prelude.Control.Monad import foldM  #18 (line in Coconut source)
from prelude.Control.Monad.Catch import catch  #19 (line in Coconut source)
from prelude.Control.Monad.Catch import try_  #19 (line in Coconut source)
from prelude.Haxl.Core.Exception import EmptyList  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Haxl.Core.Exception import FetchError  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Haxl.Core.Exception import HaxlException  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Haxl.Core.Exception import InvalidParameter  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Haxl.Core.Exception import LogicError  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Haxl.Core.Exception import NotFound  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Haxl.Core.Exception import TransientError  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Haxl.Core.Exception import UnexpectedType  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Haxl.Core.Fetch import dataFetch  #24 (line in Coconut source)
from prelude.Haxl.Core.DataSource import DataSource  #25 (line in Coconut source)
from prelude.Haxl.Core.Memo import memo  #26 (line in Coconut source)
from prelude.Haxl.Core.Memo import memoize  #26 (line in Coconut source)
from prelude.Haxl.Core.Memo import memoize1  #26 (line in Coconut source)
from prelude.Haxl.Core.Memo import memoize2  #26 (line in Coconut source)
from prelude.Haxl.Core.Monad import GenHaxl  #27 (line in Coconut source)
from prelude.Haxl.Core.Monad import asHaxl  #27 (line in Coconut source)
from prelude.Haxl.Core.Monad import both  #27 (line in Coconut source)
from prelude.Haxl.Core.Monad import throw  #27 (line in Coconut source)
from prelude.Haxl.Core.Parallel import pAnd  #28 (line in Coconut source)
from prelude.Haxl.Core.Parallel import pOr  #28 (line in Coconut source)



@_coconut_tco  #41 (line in Coconut source)
def _coconut_op_U2e_U3e(xs, ys):  #41 (line in Coconut source)
    return _coconut_tail_call_of(both)((_coconut.operator.gt), xs, ys)  #41 (line in Coconut source)



@_coconut_tco  #44 (line in Coconut source)
def _coconut_op_U2e_U3c(xs, ys):  #44 (line in Coconut source)
    return _coconut_tail_call_of(both)((_coconut.operator.lt), xs, ys)  #44 (line in Coconut source)



@_coconut_tco  #47 (line in Coconut source)
def _coconut_op_U2e_U3e_U3d(xs, ys):  #47 (line in Coconut source)
    return _coconut_tail_call_of(both)((_coconut.operator.ge), xs, ys)  #47 (line in Coconut source)



@_coconut_tco  #50 (line in Coconut source)
def _coconut_op_U2e_U3c_U3d(xs, ys):  #50 (line in Coconut source)
    return _coconut_tail_call_of(both)((_coconut.operator.le), xs, ys)  #50 (line in Coconut source)



@_coconut_tco  #53 (line in Coconut source)
def _coconut_op_U2e_U3d_U3d(xs, ys):  #53 (line in Coconut source)
    return _coconut_tail_call_of(both)((_coconut.operator.eq), xs, ys)  #53 (line in Coconut source)



@_coconut_tco  #56 (line in Coconut source)
def _coconut_op_U2e_U2f_U3d(xs, ys):  #56 (line in Coconut source)
    return _coconut_tail_call_of(both)((_coconut.operator.ne), xs, ys)  #56 (line in Coconut source)



@_coconut_tco  #59 (line in Coconut source)
def _coconut_op_U2e_U2b_U2b(xs, ys):  #59 (line in Coconut source)
    return _coconut_tail_call_of(both)(_append, xs, ys)  #59 (line in Coconut source)



@_coconut_tco  #62 (line in Coconut source)
def _coconut_op_U2e_U26_U26(xs, ys):  #62 (line in Coconut source)
    return _coconut_tail_call_of(ifThenElse)(xs, ys, pure(False))  #62 (line in Coconut source)



@_coconut_tco  #65 (line in Coconut source)
def _coconut_op_U2e_U7c_U7c(xs, ys):  #65 (line in Coconut source)
    return _coconut_tail_call_of(ifThenElse)(xs, pure(True), ys)  #65 (line in Coconut source)



def _append(xs: T.Any, ys: T.Any) -> T.Any:  #68 (line in Coconut source)
    return xs + ys if type(xs) is type(ys) else [*xs, *ys]  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_append)  #68 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    def ifThenElse(cond: T.Any, x: T.Any, y: T.Any) -> T.Any:  #72 (line in Coconut source)
        """
    ifThenElse :: IfThenElse a b => a -> b -> b -> b
    -- if, where the condition is a bool or a computation of one
    """  #72 (line in Coconut source)

        if _coconut.isinstance(cond, bool):  #78 (line in Coconut source)
            _coconut_case_cond_0 = cond  #78 (line in Coconut source)
            return x if _coconut_case_cond_0 else y  #78 (line in Coconut source)
        return (bind)(asHaxl(cond), (lambda c: asHaxl(x if c else y)))  #79 (line in Coconut source)


else:  #72 (line in Coconut source)
    @_coconut_tco  #72 (line in Coconut source)
    @_coconut_match_params('0 cond, x, y', {"cond": 'T.Any', "x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #72 (line in Coconut source)
    def ifThenElse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
        """
    ifThenElse :: IfThenElse a b => a -> b -> b -> b
    -- if, where the condition is a bool or a computation of one
    """  #72 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #72 (line in Coconut source)
        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #78 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #78 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, bool):  #78 (line in Coconut source)
                    _coconut_match_set_name_cond = _coconut_match_temp_0  #78 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #78 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_2  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #78 (line in Coconut source)
                x = _coconut_match_set_name_x  #78 (line in Coconut source)
                y = _coconut_match_set_name_y  #78 (line in Coconut source)

                return x if cond else y  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("cond" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("cond")  #79 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #79 (line in Coconut source)
                _coconut_match_set_name_cond = _coconut_match_temp_3  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #79 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                cond = _coconut_match_set_name_cond  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)
                y = _coconut_match_set_name_y  #79 (line in Coconut source)

                return _coconut_tail_call_of((bind))(asHaxl(cond), (lambda c: asHaxl(x if c else y)))  #79 (line in Coconut source)



        if _coconut_match_check_0 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ifThenElse', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




@_coconut_tco  #82 (line in Coconut source)
def pair(xs: T.Any, ys: T.Any) -> GenHaxl:  #82 (line in Coconut source)
    """
    pair :: GenHaxl u w a -> GenHaxl u w b -> GenHaxl u w (a, b)
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(both)((_coconut_comma_op), xs, ys)  #86 (line in Coconut source)


# These make the requests of every element together, where the Prelude's do one after another:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pair)  #82 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #92 (line in Coconut source)
    """
    mapM_ :: (Traversable t, Applicative f) => (a -> f b) -> t a -> f ()
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(void)(mapM(func, xs))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def forM_(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #99 (line in Coconut source)
    """
    forM_ :: (Traversable t, Applicative f) => t a -> (a -> f b) -> f ()
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, xs)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def sequence_(xs: T.Any) -> T.Any:  #106 (line in Coconut source)
    """
    sequence_ :: (Traversable t, Applicative f) => t (f a) -> f ()
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(void)(sequence(xs))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence_)  #106 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #113 (line in Coconut source)

def filterM(pred: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], xs: _coconut.typing.Sequence[_coconut_typevar_A_0]) -> T.Any:  #113 (line in Coconut source)
    """
    filterM :: Applicative f => (a -> f Bool) -> [a] -> f [a]
    """  #116 (line in Coconut source)
    return fmap(lambda keep: [x for x, k in zip(xs, keep) if k], mapM(pred, list(xs)))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def andThen(xs: T.Any, ys: T.Any) -> T.Any:  #120 (line in Coconut source)
    """
    andThen :: Monad m => m a -> m b -> m b
    -- the second computation only starts when the first is over
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of((bind))(xs, const(ys))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(andThen)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def withDefault(default: T.Any, action: T.Any) -> GenHaxl:  #128 (line in Coconut source)
    """
    withDefault :: a -> GenHaxl u w a -> GenHaxl u w a
    -- catchAny, with a value instead of a computation
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(catchAny)(action, pure(default))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDefault)  #128 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def catchAny(action: T.Any, handler: T.Any) -> GenHaxl:  #136 (line in Coconut source)
    """
    catchAny :: GenHaxl u w a -> GenHaxl u w a -> GenHaxl u w a
    -- runs the second computation if the first throws a LogicError or a
    --  TransientError. (The others are mistakes, which should be noticed)
    """  #141 (line in Coconut source)
    def _coconut_lambda_0(_: _coconut.typing.Union[LogicError, TransientError]):  #142 (line in Coconut source)
        return handler  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_coconut": lambda: _coconut, "LogicError": lambda: LogicError, "TransientError": lambda: TransientError})  #142 (line in Coconut source)



    return _coconut_tail_call_of((catch))(action, (_coconut_lambda_0))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchAny)  #136 (line in Coconut source)


__all__ = [  #145 (line in Coconut source)
    "GenHaxl", "DataSource", "dataFetch", "memo", "memoize", "memoize1", "memoize2",  #146 (line in Coconut source)
    "pAnd", "pOr", "throw", "catch", "try_", "mapM", "forM", "sequence", "foldM",  #147 (line in Coconut source)
    "EmptyList", "FetchError", "HaxlException", "InvalidParameter", "LogicError",  #148 (line in Coconut source)
    "NotFound", "TransientError", "UnexpectedType", "_coconut_op_U2e_U3e", "_coconut_op_U2e_U3c", "_coconut_op_U2e_U3e_U3d", "_coconut_op_U2e_U3c_U3d", "_coconut_op_U2e_U3d_U3d", "_coconut_op_U2e_U2f_U3d", "_coconut_op_U2e_U26_U26", "_coconut_op_U2e_U7c_U7c", "_coconut_op_U2e_U2b_U2b",  #149 (line in Coconut source)
    "ifThenElse",  #159 (line in Coconut source)
    "pair",  #160 (line in Coconut source)
    "mapM_",  #161 (line in Coconut source)
    "forM_",  #162 (line in Coconut source)
    "sequence_",  #163 (line in Coconut source)
    "filterM",  #164 (line in Coconut source)
    "andThen",  #165 (line in Coconut source)
    "withDefault",  #166 (line in Coconut source)
    "catchAny"]  #167 (line in Coconut source)
