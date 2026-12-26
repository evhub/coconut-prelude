#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfeabfba6

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Exception/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Exception.Lens: catching the exceptions that match a prism.

    catching(_DivideByZero, evaluate(() => 1 // 0), _ => pure(0))
    trying(_ErrorCall, action)      # Left(the message) if action calls error

A prism from exception(cls) matches the exceptions of any class.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.Control.Exception import catchJust  #15 (line in Coconut source)
from prelude.Control.Exception import handleJust  #15 (line in Coconut source)
from prelude.Control.Exception import tryJust  #15 (line in Coconut source)
from prelude.Control.Exception import throw  #15 (line in Coconut source)
from prelude.Control.Exception import throwIO  #15 (line in Coconut source)
from prelude.Control.Exception import throwTo  #15 (line in Coconut source)
from prelude.Control.Exception import IOException  #15 (line in Coconut source)
from prelude.Control.Exception import ArithException  #15 (line in Coconut source)
from prelude.Control.Exception import ArrayException  #15 (line in Coconut source)
from prelude.Control.Exception import AsyncException  #15 (line in Coconut source)
from prelude.Control.Exception import ErrorCall  #15 (line in Coconut source)
from prelude.Control.Exception import AssertionFailed  #15 (line in Coconut source)
from prelude.Control.Exception import PatternMatchFail  #15 (line in Coconut source)
from prelude.Control.Exception import NoMethodError  #15 (line in Coconut source)
from prelude.Control.Exception import RecConError  #15 (line in Coconut source)
from prelude.Control.Exception import RecSelError  #15 (line in Coconut source)
from prelude.Control.Exception import TypeError  #15 (line in Coconut source)
from prelude.Control.Exception import Overflow  #15 (line in Coconut source)
from prelude.Control.Exception import Underflow  #15 (line in Coconut source)
from prelude.Control.Exception import LossOfPrecision  #15 (line in Coconut source)
from prelude.Control.Exception import DivideByZero  #15 (line in Coconut source)
from prelude.Control.Exception import Denormal  #15 (line in Coconut source)
from prelude.Control.Exception import RatioZeroDenominator  #15 (line in Coconut source)
from prelude.Control.Exception import StackOverflow  #15 (line in Coconut source)
from prelude.Control.Exception import HeapOverflow  #15 (line in Coconut source)
from prelude.Control.Exception import ThreadKilled  #15 (line in Coconut source)
from prelude.Control.Exception import UserInterrupt  #15 (line in Coconut source)
from prelude.Control.Exception import NonTermination  #15 (line in Coconut source)
from prelude.Control.Exception import NestedAtomically  #15 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnMVar  #15 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnSTM  #15 (line in Coconut source)
from prelude.Control.Exception import Deadlock  #15 (line in Coconut source)
from prelude.Control.Lens.Fold import preview  #49 (line in Coconut source)
from prelude.Control.Lens.Prism import prism_  #50 (line in Coconut source)
from prelude.Control.Lens.Review import review  #51 (line in Coconut source)
from prelude.Control.Lens.Type import Fold  #52 (line in Coconut source)
from prelude.Control.Lens.Type import Prism  #52 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def exception(cls: type) -> Prism:  #55 (line in Coconut source)
    """
    exception :: Exception a => Prism' SomeException a
    -- takes the type, which Haskell infers
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(prism_)(ident, lambda exc: Just(exc) if (isinstance)(exc, cls) else nothing)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exception)  #55 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def catching(l: Fold, action: IO[T.Any], handler: _coconut.typing.Callable[[T.Any], IO[T.Any]]) -> IO[T.Any]:  #63 (line in Coconut source)
    """
    catching :: MonadCatch m => Getting (First a) SomeException a -> m r -> (a -> m r) -> m r
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(_coconut_partial(preview, l), action, handler)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catching)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def catching_(l: Fold, action: IO[T.Any], recover: IO[T.Any]) -> IO[T.Any]:  #70 (line in Coconut source)
    """
    catching_ :: MonadCatch m => Getting (First a) SomeException a -> m r -> m r -> m r
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(catching)(l, action, const(recover))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catching_)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def handling(l: Fold, handler: _coconut.typing.Callable[[T.Any], IO[T.Any]], action: IO[T.Any]) -> IO[T.Any]:  #77 (line in Coconut source)
    """
    handling :: MonadCatch m => Getting (First a) SomeException a -> (a -> m r) -> m r -> m r
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(handleJust)(_coconut_partial(preview, l), handler, action)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handling)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def handling_(l: Fold, recover: IO[T.Any], action: IO[T.Any]) -> IO[T.Any]:  #84 (line in Coconut source)
    """
    handling_ :: MonadCatch m => Getting (First a) SomeException a -> m r -> m r -> m r
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(catching_)(l, action, recover)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handling_)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def trying(l: Fold, action: IO[T.Any]) -> IO[Either[T.Any, T.Any]]:  #91 (line in Coconut source)
    """
    trying :: MonadCatch m => Getting (First a) SomeException a -> m r -> m (Either a r)
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(tryJust)(_coconut_partial(preview, l), action)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trying)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def trying_(l: Fold, action: IO[T.Any]) -> IO[T.Any]:  #98 (line in Coconut source)
    """
    trying_ :: MonadCatch m => Getting (First a) SomeException a -> m r -> m (Maybe r)
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(either, const(nothing), Just), trying(l, action))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trying_)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def throwing(p: Prism, x: T.Any) -> T.Any:  #105 (line in Coconut source)
    """
    throwing :: AReview SomeException b -> b -> r
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(throw)(review(p, x))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwing)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def throwing_(p: Prism) -> T.Any:  #112 (line in Coconut source)
    """
    throwing_ :: AReview SomeException () -> m x
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(throwing)(p, ())  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwing_)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def throwingM(p: Prism, x: T.Any) -> IO[T.Any]:  #119 (line in Coconut source)
    """
    throwingM :: MonadThrow m => AReview SomeException b -> b -> m r
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(review(p, x))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwingM)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def throwingTo(thread: T.Any, p: Prism, x: T.Any) -> IO[Unit]:  #126 (line in Coconut source)
    """
    throwingTo :: MonadIO m => ThreadId -> AReview SomeException b -> b -> m ()
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(throwTo)(thread, review(p, x))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwingTo)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _message(cls: type) -> Prism:  #133 (line in Coconut source)
    """The prism for an exception that only holds a message."""  #134 (line in Coconut source)
    return _coconut_tail_call_of(prism_)(  #135 (line in Coconut source)
        cls,  #136 (line in Coconut source)
        lambda exc: Just(  #137 (line in Coconut source)
            str(exc.args[0]) if exc.args else ""  #138 (line in Coconut source)
        ) if (isinstance)(exc, cls) else nothing)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message)  #133 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _blank(cls: type) -> Prism:  #143 (line in Coconut source)
    """The prism for an exception that holds nothing."""  #144 (line in Coconut source)
    return _coconut_tail_call_of(prism_)(lambda _: cls(), lambda exc: Just(()) if (isinstance)(exc, cls) else nothing)  #145 (line in Coconut source)


# These focus on the exception itself:

#: _IOException :: Prism' SomeException IOException
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_blank)  #143 (line in Coconut source)


_IOException: Prism = exception(IOException)  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)
#: _ArithException :: Prism' SomeException ArithException
_ArithException: Prism = exception(ArithException)  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
#: _ArrayException :: Prism' SomeException ArrayException
_ArrayException: Prism = exception(ArrayException)  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)
#: _AsyncException :: Prism' SomeException AsyncException
_AsyncException: Prism = exception(AsyncException)  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)

# These focus on the exception's message:

#: _ErrorCall :: Prism' SomeException String
_ErrorCall: Prism = _message(ErrorCall)  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)
#: _AssertionFailed :: Prism' SomeException String
_AssertionFailed: Prism = _message(AssertionFailed)  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)
#: _PatternMatchFail :: Prism' SomeException String
_PatternMatchFail: Prism = _message(PatternMatchFail)  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)
#: _NoMethodError :: Prism' SomeException String
_NoMethodError: Prism = _message(NoMethodError)  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)
#: _RecConError :: Prism' SomeException String
_RecConError: Prism = _message(RecConError)  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)
#: _RecSelError :: Prism' SomeException String
_RecSelError: Prism = _message(RecSelError)  #172 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #172 (line in Coconut source)
#: _TypeError :: Prism' SomeException String
_TypeError: Prism = _message(TypeError)  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #174 (line in Coconut source)

# These have nothing to focus on but ():

#: _Overflow :: Prism' SomeException ()
_Overflow: Prism = _blank(Overflow)  #179 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #179 (line in Coconut source)
#: _Underflow :: Prism' SomeException ()
_Underflow: Prism = _blank(Underflow)  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #181 (line in Coconut source)
#: _LossOfPrecision :: Prism' SomeException ()
_LossOfPrecision: Prism = _blank(LossOfPrecision)  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)
#: _DivideByZero :: Prism' SomeException ()
_DivideByZero: Prism = _blank(DivideByZero)  #185 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #185 (line in Coconut source)
#: _Denormal :: Prism' SomeException ()
_Denormal: Prism = _blank(Denormal)  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)
#: _RatioZeroDenominator :: Prism' SomeException ()
_RatioZeroDenominator: Prism = _blank(RatioZeroDenominator)  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
#: _StackOverflow :: Prism' SomeException ()
_StackOverflow: Prism = _blank(StackOverflow)  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)
#: _HeapOverflow :: Prism' SomeException ()
_HeapOverflow: Prism = _blank(HeapOverflow)  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)
#: _ThreadKilled :: Prism' SomeException ()
_ThreadKilled: Prism = _blank(ThreadKilled)  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)
#: _UserInterrupt :: Prism' SomeException ()
_UserInterrupt: Prism = _blank(UserInterrupt)  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)
#: _NonTermination :: Prism' SomeException ()
_NonTermination: Prism = _blank(NonTermination)  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)
#: _NestedAtomically :: Prism' SomeException ()
_NestedAtomically: Prism = _blank(NestedAtomically)  #201 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #201 (line in Coconut source)
#: _BlockedIndefinitelyOnMVar :: Prism' SomeException ()
_BlockedIndefinitelyOnMVar: Prism = _blank(BlockedIndefinitelyOnMVar)  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)
#: _BlockedIndefinitelyOnSTM :: Prism' SomeException ()
_BlockedIndefinitelyOnSTM: Prism = _blank(BlockedIndefinitelyOnSTM)  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)
#: _Deadlock :: Prism' SomeException ()
_Deadlock: Prism = _blank(Deadlock)  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)


__all__ = [  #210 (line in Coconut source)
    "exception",  #211 (line in Coconut source)
    "catching",  #212 (line in Coconut source)
    "catching_",  #213 (line in Coconut source)
    "handling",  #214 (line in Coconut source)
    "handling_",  #215 (line in Coconut source)
    "trying",  #216 (line in Coconut source)
    "trying_",  #217 (line in Coconut source)
    "throwing",  #218 (line in Coconut source)
    "throwing_",  #219 (line in Coconut source)
    "throwingM",  #220 (line in Coconut source)
    "throwingTo",  #221 (line in Coconut source)
    "_IOException",  #222 (line in Coconut source)
    "_ArithException",  #223 (line in Coconut source)
    "_ArrayException",  #224 (line in Coconut source)
    "_AsyncException",  #225 (line in Coconut source)
    "_ErrorCall",  #226 (line in Coconut source)
    "_AssertionFailed",  #227 (line in Coconut source)
    "_PatternMatchFail",  #228 (line in Coconut source)
    "_NoMethodError",  #229 (line in Coconut source)
    "_RecConError",  #230 (line in Coconut source)
    "_RecSelError",  #231 (line in Coconut source)
    "_TypeError",  #232 (line in Coconut source)
    "_Overflow",  #233 (line in Coconut source)
    "_Underflow",  #234 (line in Coconut source)
    "_LossOfPrecision",  #235 (line in Coconut source)
    "_DivideByZero",  #236 (line in Coconut source)
    "_Denormal",  #237 (line in Coconut source)
    "_RatioZeroDenominator",  #238 (line in Coconut source)
    "_StackOverflow",  #239 (line in Coconut source)
    "_HeapOverflow",  #240 (line in Coconut source)
    "_ThreadKilled",  #241 (line in Coconut source)
    "_UserInterrupt",  #242 (line in Coconut source)
    "_NonTermination",  #243 (line in Coconut source)
    "_NestedAtomically",  #244 (line in Coconut source)
    "_BlockedIndefinitelyOnMVar",  #245 (line in Coconut source)
    "_BlockedIndefinitelyOnSTM",  #246 (line in Coconut source)
    "_Deadlock"]  #247 (line in Coconut source)
