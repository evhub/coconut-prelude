#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3f394c35

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Control/Monad/Trans/MSF/Maybe.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.MSF.Maybe: MSFs in a MaybeT, which can end.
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

from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Unit  #8 (line in Coconut source)
from prelude.base.types import either  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.Except import exceptS  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.Except import listToMSFExcept  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.Except import maybeToExceptS  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.Except import reactimateExcept  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.Except import safe  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.Except import safely  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.MSF.Except import try_  #11 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import MSF  #14 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import AnyMSF  #14 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import arrM  #14 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import asMSF  #14 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import constM  #14 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import liftTransS  #14 (line in Coconut source)
from prelude.Data.MonadicStreamFunction.Core import morphS  #14 (line in Coconut source)


_ended: MaybeT[T.Any, T.Any] = MaybeT(pure(nothing))  #19 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #19 (line in Coconut source)


#: exit :: Monad m => MSF (MaybeT m) a b
exit: MSF[T.Any, T.Any, T.Any] = constM(_ended)  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)

@_coconut_tco  #29 (line in Coconut source)
def exitWhen(cond: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> MSF[T.Any, _coconut_typevar_A_0, _coconut_typevar_A_0]:  #26 (line in Coconut source)
    """
    exitWhen :: Monad m => (a -> Bool) -> MSF (MaybeT m) a a
    """  #29 (line in Coconut source)
    return _coconut_tail_call_of(arrM)(lambda x: _ended if cond(x) else pure(x))  #30 (line in Coconut source)


#: exitIf :: Monad m => MSF (MaybeT m) Bool ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(exitWhen)  #26 (line in Coconut source)


exitIf: MSF[T.Any, bool, Unit] = arrM(lambda found: _ended if found else pure(()))  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)

#: inMaybeT :: Monad m => MSF (MaybeT m) (Maybe a) a
#: -- ends at the first Nothing
inMaybeT: MSF[T.Any, Maybe[T.Any], T.Any] = arrM(_coconut_base_compose(pure, (MaybeT, 0, False)))  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)

#: maybeExit :: Monad m => MSF (MaybeT m) (Maybe a) a
maybeExit: MSF[T.Any, Maybe[T.Any], T.Any] = inMaybeT  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def untilMaybe(  #44 (line in Coconut source)
    msf: AnyMSF[T.Any, _coconut_typevar_A_1, _coconut_typevar_B_0],  #45 (line in Coconut source)
    cond: AnyMSF[T.Any, _coconut_typevar_B_0, bool]  #46 (line in Coconut source)
    ) -> MSF[T.Any, _coconut_typevar_A_1, _coconut_typevar_B_0]:  #47 (line in Coconut source)
    """
    untilMaybe :: Monad m => MSF m a b -> MSF m b Bool -> MSF (MaybeT m) a b
    """  #50 (line in Coconut source)
    _coconut_where_ended_0 = liftTransS(cond)  #52 (line in Coconut source)

    async def _coconut_where_check_0(y: T.Any) -> T.Any:  #54 (line in Coconut source)
        await exitIf(await _coconut_where_ended_0(y))  #55 (line in Coconut source)
        return y  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_check_0, None, lambda: {"T": lambda: T})  #54 (line in Coconut source)


    return _coconut_tail_call_of(liftTransS(msf).__andThen__)(MSF.proc(_coconut_where_check_0))  #51 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilMaybe)  #44 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #59 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #59 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def catchMaybe(  #59 (line in Coconut source)
    msf: AnyMSF[T.Any, _coconut_typevar_A_2, _coconut_typevar_B_1],  #60 (line in Coconut source)
    after: AnyMSF[T.Any, _coconut_typevar_A_2, _coconut_typevar_B_1]  #61 (line in Coconut source)
    ) -> MSF[T.Any, _coconut_typevar_A_2, _coconut_typevar_B_1]:  #62 (line in Coconut source)
    """
    catchMaybe :: Monad m => MSF (MaybeT m) a b -> MSF m a b -> MSF m a b
    -- goes on with after once msf ends
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(safely)(try_(maybeToExceptS(msf)).__bind__(const(safe(after))))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchMaybe)  #59 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def exceptToMaybeS(msf: AnyMSF[T.Any, _coconut_typevar_A_3, _coconut_typevar_B_2]) -> MSF[T.Any, _coconut_typevar_A_3, _coconut_typevar_B_2]:  #70 (line in Coconut source)
    """
    exceptToMaybeS :: Monad m => MSF (ExceptT e m) a b -> MSF (MaybeT m) a b
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(morphS)(lambda m: MaybeT(fmap(_coconut_partial(either, const(nothing), Just), runExceptT(m))), msf)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exceptToMaybeS)  #70 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def listToMaybeS(ys: _coconut.typing.Sequence[_coconut_typevar_B_3]) -> MSF[T.Any, T.Any, _coconut_typevar_B_3]:  #77 (line in Coconut source)
    """
    listToMaybeS :: Monad m => [b] -> MSF (MaybeT m) a b
    -- gives these, and ends
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(exceptToMaybeS)(listToMSFExcept(ys).runMSFExcept)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listToMaybeS)  #77 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def runMaybeS(msf: AnyMSF[T.Any, _coconut_typevar_A_4, _coconut_typevar_B_4]) -> MSF[T.Any, _coconut_typevar_A_4, Maybe[_coconut_typevar_B_4]]:  #85 (line in Coconut source)
    """
    runMaybeS :: Monad m => MSF (MaybeT m) a b -> MSF m a (Maybe b)
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(exceptS(maybeToExceptS(msf)).__fmap__)(_coconut_partial(either, const(nothing), Just))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runMaybeS)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def reactimateMaybe(msf: AnyMSF[T.Any, Unit, Unit]) -> T.Any:  #92 (line in Coconut source)
    """
    reactimateMaybe :: Monad m => MSF (MaybeT m) () () -> m ()
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(reactimateExcept)(try_(maybeToExceptS(msf)))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reactimateMaybe)  #92 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def embed_(msf: AnyMSF[T.Any, _coconut_typevar_A_5, Unit], xs: _coconut.typing.Sequence[_coconut_typevar_A_5]) -> T.Any:  #99 (line in Coconut source)
    """
    embed_ :: Monad m => MSF m a () -> [a] -> m ()
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(reactimateMaybe)(listToMaybeS(xs).__andThen__(liftTransS(asMSF(msf))))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed_)  #99 (line in Coconut source)


__all__ = [  #106 (line in Coconut source)
    "MaybeT",  #107 (line in Coconut source)
    "runMaybeT",  #108 (line in Coconut source)
    "exit",  #109 (line in Coconut source)
    "exitWhen",  #110 (line in Coconut source)
    "exitIf",  #111 (line in Coconut source)
    "maybeExit",  #112 (line in Coconut source)
    "inMaybeT",  #113 (line in Coconut source)
    "untilMaybe",  #114 (line in Coconut source)
    "catchMaybe",  #115 (line in Coconut source)
    "exceptToMaybeS",  #116 (line in Coconut source)
    "listToMaybeS",  #117 (line in Coconut source)
    "runMaybeS",  #118 (line in Coconut source)
    "reactimateMaybe",  #119 (line in Coconut source)
    "embed_"]  #120 (line in Coconut source)
