#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1e992a33

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/MSF/Except.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.MSF.Except: MSFs in an ExceptT, which end when they throw
something, and MSFExcept, a monad for what comes next.

An MSFExcept is an MSF with a result, which is what it throws. In a do block,
each goes on, for as many inputs as it likes, until it has one, and then the next
one takes over (for the same input). safely gives an MSF again, if the last one
never ends.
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.classes import asActionOf  #13 (line in Coconut source)
from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import lift  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Monad import mapM_  #25 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #27 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import arrM  #28 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import constM  #28 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import liftTransS  #28 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import morphS  #28 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import MSF  #29 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import AnyMSF  #29 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import asMSF  #29 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import feedback  #29 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.InternalCore import reactimate  #29 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Util import mapMaybeS  #32 (line in Coconut source)


# Throwing:


#: throwS :: Monad m => MSF (ExceptT e m) e a
#: -- throws its input
throwS: MSF[T.Any, T.Any, T.Any] = arrM(throwE)  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def throw(err: T.Any) -> MSF[T.Any, T.Any, T.Any]:  #43 (line in Coconut source)
    """
    throw :: Monad m => e -> MSF (ExceptT e m) a b
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(constM)(throwE(err))  #47 (line in Coconut source)


#: pass :: Monad m => MSF (ExceptT e m) a a
#: -- doesn't throw anything
if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #43 (line in Coconut source)


pass_: MSF[T.Any, T.Any, T.Any] = asMSF(ident)  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #55 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def throwOnCond(cond: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any], err: T.Any) -> MSF[T.Any, _coconut_typevar_A_0, _coconut_typevar_A_0]:  #55 (line in Coconut source)
    """
    throwOnCond :: Monad m => (a -> Bool) -> e -> MSF (ExceptT e m) a a
    -- throws err for the first input that cond is true of
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(arrM)(lambda x: throwE(err) if cond(x) else pure(x))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwOnCond)  #55 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def throwOnCondM(cond: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any], err: T.Any) -> MSF[T.Any, _coconut_typevar_A_1, _coconut_typevar_A_1]:  #63 (line in Coconut source)
    """
    throwOnCondM :: Monad m => (a -> m Bool) -> e -> MSF (ExceptT e m) a a
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(arrM)(lambda x: (bind)(lift(cond(x)), (lambda found: throwE(err) if found else pure(x))))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwOnCondM)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def throwOn(err: T.Any) -> MSF[T.Any, bool, Unit]:  #70 (line in Coconut source)
    """
    throwOn :: Monad m => e -> MSF (ExceptT e m) Bool ()
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(arrM)(lambda found: throwE(err) if found else pure(()))  #74 (line in Coconut source)


#: throwOn' :: Monad m => MSF (ExceptT e m) (Bool, e) ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwOn)  #70 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(throwE(err) if found else pure(())) for [found, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #79 (line in Coconut source)
else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #78 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #78 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #78 (line in Coconut source)
            found = _coconut.unmatched  #79 (line in Coconut source)
            err = _coconut.unmatched  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((found, err))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #78 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((found, err))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_match_temp_0[0]  #78 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_match_temp_0[1]  #78 (line in Coconut source)
        if _coconut_match_kwargs:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((found, err))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
        found = _coconut_match_set_name_found  #78 (line in Coconut source)
        err = _coconut_match_set_name_err  #78 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #78 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((found, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
        if found:  #79 (line in Coconut source)
            return _coconut_tail_call_of(throwE)(err)  #79 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #79 (line in Coconut source)

throwOn_: MSF[T.Any, (_coconut.typing.Tuple[bool, T.Any]), Unit] = arrM(  #78 (line in Coconut source)
    ((lambda _coconut_lambda_arg_0: ([(throwE(err) if found else pure(())) for [found, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

#: throwMaybe :: Monad m => MSF (ExceptT e m) (Maybe e) (Maybe a)
throwMaybe: MSF[T.Any, Maybe[T.Any], Maybe[T.Any]] = mapMaybeS(throwS)  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def maybeToExceptS(msf: AnyMSF[T.Any, _coconut_typevar_A_2, _coconut_typevar_B_0]) -> MSF[T.Any, _coconut_typevar_A_2, _coconut_typevar_B_0]:  #86 (line in Coconut source)
    """
    maybeToExceptS :: Monad m => MSF (MaybeT m) a b -> MSF (ExceptT () m) a b
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(morphS)(lambda m: ExceptT(fmap(_coconut_partial(maybe, Left(()), Right), runMaybeT(m))), msf)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maybeToExceptS)  #86 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #93 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #93 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def untilE(  #93 (line in Coconut source)
    msf: AnyMSF[T.Any, _coconut_typevar_A_3, _coconut_typevar_B_1],  #94 (line in Coconut source)
    ending: AnyMSF[T.Any, _coconut_typevar_B_1, Maybe[T.Any]]  #95 (line in Coconut source)
    ) -> MSF[T.Any, _coconut_typevar_A_3, _coconut_typevar_B_1]:  #96 (line in Coconut source)
    """
    untilE :: Monad m => MSF m a b -> MSF m b (Maybe e) -> MSF (ExceptT e m) a b
    -- until ending gives something for an output, which is thrown
    """  #100 (line in Coconut source)
    _coconut_where_ended_0 = liftTransS(ending)  #102 (line in Coconut source)

    async def _coconut_where_check_0(y: T.Any) -> T.Any:  #104 (line in Coconut source)
        await throwMaybe(await _coconut_where_ended_0(y))  #105 (line in Coconut source)
        return y  #106 (line in Coconut source)


    #: inExceptT :: Monad m => MSF (ExceptT e m) (ExceptT e m a) a

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_check_0, None, lambda: {"T": lambda: T})  #104 (line in Coconut source)


    return _coconut_tail_call_of(liftTransS(msf).__andThen__)(MSF.proc(_coconut_where_check_0))  #101 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilE)  #93 (line in Coconut source)


inExceptT: MSF[T.Any, T.Any, T.Any] = arrM(ident)  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)


# Catching:


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def catchS(msf: AnyMSF[T.Any, _coconut_typevar_A_4, _coconut_typevar_B_2], handler: _coconut.typing.Callable[[T.Any], T.Any]) -> MSF[T.Any, _coconut_typevar_A_4, _coconut_typevar_B_2]:  #116 (line in Coconut source)
    """
    catchS :: Monad m => MSF (ExceptT e m) a b -> (e -> MSF m a b) -> MSF m a b
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(safely)(try_(msf).__bind__(_coconut_base_compose(handler, (safe, 0, False))))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchS)  #116 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #123 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #127 (line in Coconut source)
def exceptS(msf: AnyMSF[T.Any, _coconut_typevar_A_5, _coconut_typevar_B_3]) -> MSF[T.Any, _coconut_typevar_A_5, Either[T.Any, _coconut_typevar_B_3]]:  #123 (line in Coconut source)
    """
    exceptS :: Monad m => MSF (ExceptT e m) a b -> MSF m a (Either e b)
    -- it stays where it was when it throws something
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(transG)(pure, lambda _, m: fmap(_kept, runExceptT(m)), msf)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptS)  #123 (line in Coconut source)


if TYPE_CHECKING:  #131 (line in Coconut source)
    def _kept(found: Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]) -> (_coconut.typing.Tuple[Either[T.Any, T.Any], Maybe[T.Any]]):  #131 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut.isinstance(found, Right) and _coconut.bool():  #133 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(found))[0]  #133 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #133 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #133 (line in Coconut source)
            y = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
            after = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
            return (Right(y), Just(after))  #133 (line in Coconut source)
        ended = found  #134 (line in Coconut source)
        return (ended, nothing)  #134 (line in Coconut source)


else:  #131 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": 'Either[T.Any, (_coconut.typing.Tuple[T.Any, T.Any])]', "return": '(_coconut.typing.Tuple[Either[T.Any, T.Any], Maybe[T.Any]])'})  #131 (line in Coconut source)
    def _kept(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        if not _coconut_match_check_0:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #133 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #133 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[0]  #133 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #133 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_3[0]  #133 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_3[1]  #133 (line in Coconut source)
                            if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                _coconut_match_check_0 = True  #133 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #133 (line in Coconut source)
                        _coconut_match_check_0 = None  #133 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, Right, 'Right', 1, ())  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                y = _coconut_match_set_name_y  #133 (line in Coconut source)
                after = _coconut_match_set_name_after  #133 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #133 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Right((y, after)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)

                return (Right(y), Just(after))  #133 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("ended" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ended")  #134 (line in Coconut source)
                _coconut_match_set_name_ended = _coconut_match_temp_4  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                ended = _coconut_match_set_name_ended  #134 (line in Coconut source)

                return (ended, nothing)  #134 (line in Coconut source)



        if not _coconut_match_check_0:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _kept', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #131 (line in Coconut source)




_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #137 (line in Coconut source)

def tagged(msf: AnyMSF[T.Any, _coconut_typevar_A_6, _coconut_typevar_B_4]) -> MSF[T.Any, (_coconut.typing.Tuple[_coconut_typevar_A_6, T.Any]), _coconut_typevar_B_4]:  #137 (line in Coconut source)
    """
    tagged :: Monad m => MSF (ExceptT e1 m) a b -> MSF (ExceptT e2 m) (a, e2) b
    -- throws the second part of the input instead
    """  #141 (line in Coconut source)
    return try_(asMSF(_coconut.operator.itemgetter((0))).__andThen__(msf)).__bind__(  #142 (line in Coconut source)
        lambda _: currentInput.__fmap__(_coconut.operator.itemgetter((1)))  #143 (line in Coconut source)
        ).runMSFExcept  #144 (line in Coconut source)


# MSFExcept:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagged)  #137 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #158 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #163 (line in Coconut source)
if TYPE_CHECKING:  #150 (line in Coconut source)
    class _coconut_data_fields_MSFExcept(_coconut.typing.Tuple['MSF[T.Any, _coconut_typevar_A_7, _coconut_typevar_B_5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_7, _coconut_typevar_B_5, _coconut_typevar_E_0]):  #150 (line in Coconut source)
        __match_args__ = ('runMSFExcept',)  #150 (line in Coconut source)
        def __new__(cls, runMSFExcept: 'MSF[T.Any, _coconut_typevar_A_7, _coconut_typevar_B_5]') -> 'MSFExcept[_coconut.typing.Any, _coconut_typevar_A_7, _coconut_typevar_B_5, _coconut.typing.Any]':  #150 (line in Coconut source)
            raise _coconut.NotImplementedError()  #150 (line in Coconut source)
        @_coconut.property  #150 (line in Coconut source)
        def runMSFExcept(self) -> 'MSF[T.Any, _coconut_typevar_A_7, _coconut_typevar_B_5]':  #150 (line in Coconut source)
            raise _coconut.NotImplementedError()  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    class _coconut_data_fields_MSFExcept(_coconut.NamedTuple("MSFExcept", [("runMSFExcept", 'MSF[T.Any, _coconut_typevar_A_7, _coconut_typevar_B_5]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_7, _coconut_typevar_B_5, _coconut_typevar_E_0]):  #150 (line in Coconut source)
        __slots__ = ()  #150 (line in Coconut source)
class MSFExcept(_coconut_data_fields_MSFExcept[_coconut_typevar_M_0, _coconut_typevar_A_7, _coconut_typevar_B_5, _coconut_typevar_E_0], Monadic[_coconut_typevar_E_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_7, _coconut_typevar_B_5, _coconut_typevar_E_0]):  #150 (line in Coconut source)
    """
    newtype MSFExcept m a b e = MSFExcept {runMSFExcept :: MSF (ExceptT e m) a b}
    -- a monad over e, which is what the MSF throws at its end
    """  #154 (line in Coconut source)
    __slots__ = ()  #150 (line in Coconut source)
    _coconut_is_data = True  #150 (line in Coconut source)
    __match_args__ = ('runMSFExcept',)  #150 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #150 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #150 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #150 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #150 (line in Coconut source)
    def __eq__(self, other):  #150 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #150 (line in Coconut source)
    def __hash__(self):  #150 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #150 (line in Coconut source)
    if not TYPE_CHECKING:  #150 (line in Coconut source)
        runMSFExcept: MSF[T.Any, _coconut_typevar_A_7, _coconut_typevar_B_5]  #150 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #150 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #150 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #150 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #150 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #150 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runMSFExcept,) = _coconut.data_field_getters(1)  #150 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #150 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #150 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #150 (line in Coconut source)
        __iter_getitem__ = None  #150 (line in Coconut source)

    @staticmethod  #155 (line in Coconut source)
    def __pure__(x: _coconut_typevar_C_0) -> MSFExcept[T.Any, T.Any, T.Any, _coconut_typevar_C_0]:  #156 (line in Coconut source)
        return MSFExcept(throw(x))  #156 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_E_0], MSFExcept[_coconut_typevar_M_0, _coconut_typevar_A_7, _coconut_typevar_B_5, _coconut_typevar_C_1]]) -> MSFExcept[_coconut_typevar_M_0, _coconut_typevar_A_7, _coconut_typevar_B_5, _coconut_typevar_C_1]:  #158 (line in Coconut source)
        return MSFExcept(  #159 (line in Coconut source)
            handleExceptT(self.runMSFExcept, _coconut_base_compose(func, (_as_except, 0, False), (((lambda _coconut_obj: _coconut_obj.runMSFExcept) if TYPE_CHECKING else _coconut.operator.attrgetter("runMSFExcept")), 0, False))))  #160 (line in Coconut source)


    @_coconut_tco  #163 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_E_0], _coconut_typevar_C_2]) -> MSFExcept[_coconut_typevar_M_0, _coconut_typevar_A_7, _coconut_typevar_B_5, _coconut_typevar_C_2]:  #163 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(_coconut_base_compose(func, (MSFExcept.__pure__, 0, False)))  #164 (line in Coconut source)


    def __repr__(self) -> str:  #166 (line in Coconut source)
        return "<MSFExcept>"  #166 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runMSFExcept',))  #166 (line in Coconut source)

_null_except: MSFExcept[T.Any, T.Any, T.Any, T.Any] = MSFExcept.__pure__(None)  #169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #169 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _as_except(m: T.Any) -> MSFExcept[T.Any, T.Any, T.Any, T.Any]:  #172 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _null_except)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_except)  #172 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #176 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #176 (line in Coconut source)

def try_(msf: AnyMSF[T.Any, _coconut_typevar_A_8, _coconut_typevar_B_6]) -> MSFExcept[T.Any, _coconut_typevar_A_8, _coconut_typevar_B_6, T.Any]:  #176 (line in Coconut source)
    """
    try :: MSF (ExceptT e m) a b -> MSFExcept m a b e
    """  #179 (line in Coconut source)
    return MSFExcept(asMSF(msf))  #180 (line in Coconut source)


#: currentInput :: Monad m => MSFExcept m e b e
if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #176 (line in Coconut source)


currentInput: MSFExcept[T.Any, T.Any, T.Any, T.Any] = try_(throwS)  #184 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #184 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def handleExceptT(  #187 (line in Coconut source)
    msf: AnyMSF[T.Any, T.Any, T.Any],  #188 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], MSF[T.Any, T.Any, T.Any]]  #189 (line in Coconut source)
    ) -> MSF[T.Any, T.Any, T.Any]:  #190 (line in Coconut source)
    """
    handleExceptT :: Monad m => MSF (ExceptT e1 m) a b -> (e1 -> MSF (ExceptT e2 m) a b) -> MSF (ExceptT e2 m) a b
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(handleGen)(lambda x, m: (bind)(lift(runExceptT(m)), (lambda found: (  #194 (line in Coconut source)
        pure((found.x[0], handleExceptT(found.x[1], handler)))  #195 (line in Coconut source)
        if (isinstance)(found, Right) else asMSF(handler(found.x)).unMSF(x))))  #196 (line in Coconut source)
        , msf)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleExceptT)  #187 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #200 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def safely(m: MSFExcept[T.Any, _coconut_typevar_A_9, _coconut_typevar_B_7, T.Any]) -> MSF[T.Any, _coconut_typevar_A_9, _coconut_typevar_B_7]:  #200 (line in Coconut source)
    """
    safely :: Monad m => MSFExcept m a b Void -> MSF m a b
    -- an MSF, if it never ends
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(morphS)(  #205 (line in Coconut source)
        lambda inner: fmap(  #206 (line in Coconut source)
            lambda found: (  #207 (line in Coconut source)
                found.x if (isinstance)(found, Right) else error("safely: Received `Left`")),  #208 (line in Coconut source)
            runExceptT(inner)),  #210 (line in Coconut source)
        _as_except(m).runMSFExcept)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safely)  #200 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #216 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #216 (line in Coconut source)

@_coconut_tco  #220 (line in Coconut source)
def safe(msf: AnyMSF[T.Any, _coconut_typevar_A_10, _coconut_typevar_B_8]) -> MSFExcept[T.Any, _coconut_typevar_A_10, _coconut_typevar_B_8, T.Any]:  #216 (line in Coconut source)
    """
    safe :: Monad m => MSF m a b -> MSFExcept m a b e
    -- one that never ends
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(try_)(liftTransS(msf))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safe)  #216 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def once(func: _coconut.typing.Callable[[_coconut_typevar_A_11], T.Any]) -> MSFExcept[T.Any, _coconut_typevar_A_11, T.Any, T.Any]:  #224 (line in Coconut source)
    """
    once :: Monad m => (a -> m e) -> MSFExcept m a b e
    -- ends at once, without an output
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(try_)(arrM(_coconut_base_compose(func, (lift, 0, False))).__andThen__(throwS))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #224 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def once_(m: T.Any) -> MSFExcept[T.Any, T.Any, T.Any, T.Any]:  #232 (line in Coconut source)
    """
    once_ :: Monad m => m e -> MSFExcept m a b e
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(once)(const(m))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once_)  #232 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #239 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def step(func: _coconut.typing.Callable[[_coconut_typevar_A_12], T.Any]) -> MSFExcept[T.Any, _coconut_typevar_A_12, T.Any, T.Any]:  #239 (line in Coconut source)
    """
    step :: Monad m => (a -> m (b, e)) -> MSFExcept m a b e
    -- one output, and then a result
    """  #243 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #244 (line in Coconut source)
        else:  #244 (line in Coconut source)
            try: x = _coconut_lambda_locals_0['x'] if 'x' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #244 (line in Coconut source)
            except _coconut.NameError: pass  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((y, throw(e))) for [y, e] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #244 (line in Coconut source)
        else:  #244 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #244 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
                if TYPE_CHECKING:  #244 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #244 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut.unmatched  #244 (line in Coconut source)
                    y = _coconut.unmatched  #244 (line in Coconut source)
                    e = _coconut.unmatched  #244 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #244 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, e))', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #244 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #244 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, e))', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5[0]  #244 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_5[1]  #244 (line in Coconut source)
                if _coconut_match_kwargs:  #244 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, e))', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)
                y = _coconut_match_set_name_y  #244 (line in Coconut source)
                e = _coconut_match_set_name_e  #244 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #244 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, e))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #244 (line in Coconut source)
                return (y, throw(e))  #244 (line in Coconut source)

        return _coconut_lambda_1  #244 (line in Coconut source)
    return _coconut_tail_call_of(try_)(MSF(lambda x: lift(func(x)).__fmap__(((lambda _coconut_lambda_arg_0: ([((y, throw(e))) for [y, e] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, )))))))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #239 (line in Coconut source)


_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #247 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def step_(y: _coconut_typevar_B_9) -> MSFExcept[T.Any, T.Any, _coconut_typevar_B_9, Unit]:  #247 (line in Coconut source)
    """
    step_ :: Monad m => b -> MSFExcept m a b ()
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(step)(const(pure((y, ()))))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step_)  #247 (line in Coconut source)


_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def listToMSFExcept(ys: _coconut.typing.Sequence[_coconut_typevar_B_10]) -> MSFExcept[T.Any, T.Any, _coconut_typevar_B_10, Unit]:  #254 (line in Coconut source)
    """
    listToMSFExcept :: Monad m => [b] -> MSFExcept m a b ()
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_as_except)(mapM_(step_, ys))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listToMSFExcept)  #254 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def performOnFirstSample(action: T.Any) -> MSF[T.Any, T.Any, T.Any]:  #261 (line in Coconut source)
    """
    performOnFirstSample :: Monad m => m (MSF m a b) -> MSF m a b
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(safely)(once_(action).__bind__(safe))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performOnFirstSample)  #261 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def reactimateExcept(m: MSFExcept[T.Any, Unit, Unit, T.Any]) -> T.Any:  #268 (line in Coconut source)
    """
    reactimateExcept :: Monad m => MSFExcept m () () e -> m e
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #272 (line in Coconut source)
        lambda found: (  #273 (line in Coconut source)
            found.x if (isinstance)(found, Left)  #274 (line in Coconut source)
            else error("reactimateExcept: Received `Right`")),  #275 (line in Coconut source)
        runExceptT(reactimate(_as_except(m).runMSFExcept)))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reactimateExcept)  #268 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def reactimateB(msf: AnyMSF[T.Any, Unit, bool]) -> T.Any:  #281 (line in Coconut source)
    """
    reactimateB :: Monad m => MSF m () Bool -> m ()
    -- until it gives True
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(reactimateExcept)(try_(liftTransS(msf).__andThen__(throwOn(()))))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reactimateB)  #281 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #289 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #289 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def switch(  #289 (line in Coconut source)
    msf: AnyMSF[T.Any, _coconut_typevar_A_13, (_coconut.typing.Tuple[_coconut_typevar_B_11, Maybe[T.Any]])],  #290 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #291 (line in Coconut source)
    ) -> MSF[T.Any, _coconut_typevar_A_13, _coconut_typevar_B_11]:  #292 (line in Coconut source)
    """
    switch :: Monad m => MSF m a (b, Maybe c) -> (c -> MSF m a b) -> MSF m a b
    -- goes on with func of the first Just, already for the same input
    """  #296 (line in Coconut source)
    if TYPE_CHECKING:  #297 (line in Coconut source)
        _coconut_lambda_2 = (  #298 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #297 (line in Coconut source)
            throwE(found.x) if (isinstance)(found, Just) else pure(y))) for  #298 (line in Coconut source)
            [y, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #297 (line in Coconut source)
    else:  #297 (line in Coconut source)
        @_coconut_tco  #297 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #297 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)
            if TYPE_CHECKING:  #297 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #297 (line in Coconut source)
                _coconut_match_set_name_found = _coconut.unmatched  #297 (line in Coconut source)
                y = _coconut.unmatched  #297 (line in Coconut source)
                found = _coconut.unmatched  #297 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #297 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, found))', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_args[0]  #297 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #297 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, found))', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_6[0]  #297 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_6[1]  #297 (line in Coconut source)
            if _coconut_match_kwargs:  #297 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, found))', _coconut_match_args, _coconut_match_kwargs)  #297 (line in Coconut source)
            y = _coconut_match_set_name_y  #297 (line in Coconut source)
            found = _coconut_match_set_name_found  #297 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #297 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, found))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #297 (line in Coconut source)
            if (isinstance)(found, Just):  #298 (line in Coconut source)
                return _coconut_tail_call_of(throwE)(found.x)  #298 (line in Coconut source)
            return _coconut_tail_call_of(pure)(y)  #298 (line in Coconut source)

    return _coconut_tail_call_of(catchS)(liftTransS(msf).__andThen__(arrM(((lambda _coconut_lambda_arg_0: ([((  #297 (line in Coconut source)
        throwE(found.x) if (isinstance)(found, Just) else pure(y))) for  #298 (line in Coconut source)
        [y, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #297 (line in Coconut source)
        , func)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switch)  #289 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #302 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #309 (line in Coconut source)
def dSwitch(  #302 (line in Coconut source)
    msf: AnyMSF[T.Any, _coconut_typevar_A_14, (_coconut.typing.Tuple[_coconut_typevar_B_12, Maybe[T.Any]])],  #303 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #304 (line in Coconut source)
    ) -> MSF[T.Any, _coconut_typevar_A_14, _coconut_typevar_B_12]:  #305 (line in Coconut source)
    """
    dSwitch :: Monad m => MSF m a (b, Maybe c) -> (c -> MSF m a b) -> MSF m a b
    -- goes on with it from the next input on
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(catchS)(feedback(nothing, _unless_found(liftTransS(msf))), func)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dSwitch)  #302 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def _unless_found(msf: MSF[T.Any, T.Any, T.Any]) -> MSF[T.Any, T.Any, T.Any]:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #313 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)
        if TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #313 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #313 (line in Coconut source)
            x = _coconut.unmatched  #313 (line in Coconut source)
            found = _coconut.unmatched  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, found))', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[0]  #313 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, found))', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_match_temp_7[0]  #313 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_match_temp_7[1]  #313 (line in Coconut source)
        if _coconut_match_kwargs:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, found))', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)
        x = _coconut_match_set_name_x  #313 (line in Coconut source)
        found = _coconut_match_set_name_found  #313 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #313 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, found))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #313 (line in Coconut source)
        if TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([((y, _unless_found(after))) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #316 (line in Coconut source)
        else:  #313 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #313 (line in Coconut source)
            def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)
                if TYPE_CHECKING:  #313 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #313 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #313 (line in Coconut source)
                    y = _coconut.unmatched  #316 (line in Coconut source)
                    after = _coconut.unmatched  #316 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #316 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #313 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #313 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #313 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_8[0]  #313 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_8[1]  #313 (line in Coconut source)
                if _coconut_match_kwargs:  #313 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)
                y = _coconut_match_set_name_y  #313 (line in Coconut source)
                after = _coconut_match_set_name_after  #313 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #313 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #313 (line in Coconut source)
                return (y, _unless_found(after))  #316 (line in Coconut source)

        if (isinstance)(found, Just):  #315 (line in Coconut source)
            return _coconut_tail_call_of(throwE)(found.x)  #315 (line in Coconut source)
        return _coconut_tail_call_of(msf.unMSF(x).__fmap__)(((lambda _coconut_lambda_arg_0: ([((y, _unless_found(after))) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4))  #316 (line in Coconut source)

    return _coconut_tail_call_of(MSF)(_coconut_lambda_3)  #313 (line in Coconut source)


# In general:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless_found)  #313 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def transG(  #324 (line in Coconut source)
    change_input: _coconut.typing.Callable[[T.Any], T.Any],  #325 (line in Coconut source)
    change_output: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #326 (line in Coconut source)
    msf: AnyMSF[T.Any, T.Any, T.Any]  #327 (line in Coconut source)
    ) -> MSF[T.Any, T.Any, T.Any]:  #328 (line in Coconut source)
    """
    transG :: (Monad m1, Monad m2) => (a2 -> m1 a1) -> (forall c. a2 -> m1 (b1, c) -> m2 (b2, Maybe c)) -> MSF m1 a1 b1 -> MSF m2 a2 b2
    -- change_output gives Nothing in place of what comes next to stay as it is
    """  #332 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #333 (line in Coconut source)
        if TYPE_CHECKING:  #333 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #333 (line in Coconut source)
        else:  #333 (line in Coconut source)
            try: x = _coconut_lambda_locals_1['x'] if 'x' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #333 (line in Coconut source)
            except _coconut.NameError: pass  #333 (line in Coconut source)
        if TYPE_CHECKING:  #333 (line in Coconut source)
            _coconut_lambda_5 = (  #335 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #334 (line in Coconut source)
                    (y, transG(change_input, change_output, maybe(msf, ident, found))))) for  #335 (line in Coconut source)
                [y, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #334 (line in Coconut source)
        else:  #333 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #333 (line in Coconut source)
            def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #333 (line in Coconut source)
                if TYPE_CHECKING:  #333 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #333 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut.unmatched  #333 (line in Coconut source)
                    y = _coconut.unmatched  #333 (line in Coconut source)
                    found = _coconut.unmatched  #333 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #335 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #333 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #333 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, found))', _coconut_match_args, _coconut_match_kwargs)  #333 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #333 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #333 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, found))', _coconut_match_args, _coconut_match_kwargs)  #333 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_9[0]  #333 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_9[1]  #333 (line in Coconut source)
                if _coconut_match_kwargs:  #333 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, found))', _coconut_match_args, _coconut_match_kwargs)  #333 (line in Coconut source)
                y = _coconut_match_set_name_y  #333 (line in Coconut source)
                found = _coconut_match_set_name_found  #333 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #333 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, found))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #333 (line in Coconut source)
                return ((y, transG(change_input, change_output, maybe(msf, ident, found))))  #335 (line in Coconut source)

        return _coconut_lambda_5  #333 (line in Coconut source)
    return _coconut_tail_call_of(MSF)(lambda x: fmap(  #333 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((  #334 (line in Coconut source)
            (y, transG(change_input, change_output, maybe(msf, ident, found))))) for  #335 (line in Coconut source)
        [y, found] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or  #334 (line in Coconut source)
        (lambda: (lambda: x, ))))), change_output(x, (bind)(change_input(x), asMSF(msf).unMSF))))  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transG)  #324 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def handleGen(  #341 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #342 (line in Coconut source)
    msf: AnyMSF[T.Any, T.Any, T.Any]  #343 (line in Coconut source)
    ) -> MSF[T.Any, T.Any, T.Any]:  #344 (line in Coconut source)
    """
    handleGen :: (a -> m1 (b1, MSF m1 a b1) -> m2 (b2, MSF m2 a b2)) -> MSF m1 a b1 -> MSF m2 a b2
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(MSF)(lambda x: handler(x, asMSF(msf).unMSF(x)))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleGen)  #341 (line in Coconut source)


__all__ = [  #351 (line in Coconut source)
    "ExceptT",  #352 (line in Coconut source)
    "runExceptT",  #353 (line in Coconut source)
    "throwE",  #354 (line in Coconut source)
    "throwS",  #355 (line in Coconut source)
    "throw",  #356 (line in Coconut source)
    "pass_",  #357 (line in Coconut source)
    "throwOnCond",  #358 (line in Coconut source)
    "throwOnCondM",  #359 (line in Coconut source)
    "throwOn",  #360 (line in Coconut source)
    "throwOn_",  #361 (line in Coconut source)
    "throwMaybe",  #362 (line in Coconut source)
    "maybeToExceptS",  #363 (line in Coconut source)
    "untilE",  #364 (line in Coconut source)
    "inExceptT",  #365 (line in Coconut source)
    "catchS",  #366 (line in Coconut source)
    "exceptS",  #367 (line in Coconut source)
    "tagged",  #368 (line in Coconut source)
    "MSFExcept",  #369 (line in Coconut source)
    "try_",  #370 (line in Coconut source)
    "currentInput",  #371 (line in Coconut source)
    "handleExceptT",  #372 (line in Coconut source)
    "safely",  #373 (line in Coconut source)
    "safe",  #374 (line in Coconut source)
    "once",  #375 (line in Coconut source)
    "once_",  #376 (line in Coconut source)
    "step",  #377 (line in Coconut source)
    "step_",  #378 (line in Coconut source)
    "listToMSFExcept",  #379 (line in Coconut source)
    "performOnFirstSample",  #380 (line in Coconut source)
    "reactimateExcept",  #381 (line in Coconut source)
    "reactimateB",  #382 (line in Coconut source)
    "switch",  #383 (line in Coconut source)
    "dSwitch",  #384 (line in Coconut source)
    "transG",  #385 (line in Coconut source)
    "handleGen"]  #386 (line in Coconut source)
