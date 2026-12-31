#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa63b8c99

# Compiled with Coconut version 3.4.0-post_dev121
# This file was compiled from ../../../prelude-source/Control/Exception/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Exception: throwing and catching exceptions in IO.

Haskell picks which exceptions a handler catches from the handler's type;
here, the handler's first parameter's annotation (if any) does the same,
e.g. catch(action, def (e: ZeroDivisionError) => ...) only catches
ZeroDivisionErrors, and unannotated handlers catch any Exception.

Asynchronous exceptions work as in GHC: throwTo (and killThread in
Control.Concurrent) raises an exception in another thread, and mask defers
the exceptions thrown to a thread until it unmasks (or calls the restore
function mask gives it), so bracket, finally_, and bracketOnError always
release what they acquire. Python delivers an asynchronous exception
between bytecodes, so a thread blocked in a single long call (a
time.sleep, a lock) receives it when that call returns. AsyncExceptions
are BaseExceptions, like SystemExit, so a handler that catches any
Exception doesn't catch them.

As in GHC, a thread that can never be woken gets an exception instead of
hanging: when every thread is waiting for an MVar, a transaction's TVars,
or another thread to finish (and so none can wake any of the others), the
waits raise BlockedIndefinitelyOnMVar or BlockedIndefinitelyOnSTM.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev121', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #25 (line in Coconut source)
    import typing as T  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    try:  #25 (line in Coconut source)
        T = _coconut.typing  #25 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #25 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #25 (line in Coconut source)
import inspect as _inspect  #26 (line in Coconut source)

from prelude.base.instances import defines  #28 (line in Coconut source)
from prelude.base.instances import method  #28 (line in Coconut source)
from prelude.util import unalias  #29 (line in Coconut source)
from prelude.base.types import Either  #30 (line in Coconut source)
from prelude.base.types import Maybe  #30 (line in Coconut source)
from prelude.base.types import Unit  #30 (line in Coconut source)
from prelude.base.types import ErrorCall  #30 (line in Coconut source)
from prelude.base.types import NonTermination  #30 (line in Coconut source)
from prelude.base.types import FixIOException  #30 (line in Coconut source)
from prelude.base.types import Left  #30 (line in Coconut source)
from prelude.base.types import Right  #30 (line in Coconut source)
from prelude.base.types import Just  #30 (line in Coconut source)
from prelude.base.types import nothing  #30 (line in Coconut source)
from prelude.base.io import IO  #42 (line in Coconut source)
from prelude.base.io import asIO  #42 (line in Coconut source)
from prelude.base.io import unIO  #42 (line in Coconut source)
from prelude.base.io import IOError  #42 (line in Coconut source)
from prelude.base.io import ioError  #42 (line in Coconut source)
from prelude.base.io import userError  #42 (line in Coconut source)
from prelude.base.classes import Monadic  #43 (line in Coconut source)
from prelude.base.classes import fmap  #43 (line in Coconut source)
from prelude.base.classes import bind  #43 (line in Coconut source)
from prelude.base.classes import seqM  #43 (line in Coconut source)
from prelude.base.classes import pure  #43 (line in Coconut source)
from prelude.base.masking import MaskingState  #44 (line in Coconut source)
from prelude.base.masking import Unmasked  #44 (line in Coconut source)
from prelude.base.masking import MaskedInterruptible  #44 (line in Coconut source)
from prelude.base.masking import MaskedUninterruptible  #44 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #44 (line in Coconut source)
from prelude.base.masking import _masking_state  #44 (line in Coconut source)
from prelude.base.masking import _stronger  #44 (line in Coconut source)
from prelude.base.masking import _with_mask  #44 (line in Coconut source)
from prelude.base.masking import _run_forked  #44 (line in Coconut source)
from prelude.base.masking import _throw_to  #44 (line in Coconut source)
from prelude.Data.Either import fromExpected  #56 (line in Coconut source)


SomeException = Exception  #59 (line in Coconut source)
IOException = OSError  #60 (line in Coconut source)
ArithException = ArithmeticError  #61 (line in Coconut source)
Overflow = OverflowError  #62 (line in Coconut source)
DivideByZero = ZeroDivisionError  #63 (line in Coconut source)
ArrayException = IndexError  #64 (line in Coconut source)
AssertionFailed = AssertionError  #65 (line in Coconut source)
StackOverflow = RecursionError  #66 (line in Coconut source)
HeapOverflow = MemoryError  #67 (line in Coconut source)
UserInterrupt = KeyboardInterrupt  #68 (line in Coconut source)

#: -- a match statement or a pattern-matching function that no case matched
PatternMatchFail = MatchError  #71 (line in Coconut source)
#: -- a class method that has no definition
NoMethodError = NotImplementedError  #73 (line in Coconut source)
#: -- a constructor called without all of its fields
RecConError = TypeError  #75 (line in Coconut source)
#: -- a field that the constructor doesn't have
RecSelError = AttributeError  #77 (line in Coconut source)
TypeError = RecConError  #78 (line in Coconut source)


class Underflow(ArithmeticError):  #81 (line in Coconut source)
    """
    The ArithException raised by arithmetic that goes below a type's range
    (as when a Natural would go negative).
    """  #85 (line in Coconut source)
    def __str__(self) -> str:  #86 (line in Coconut source)
        return "arithmetic underflow"  #86 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #86 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #86 (line in Coconut source)

class LossOfPrecision(ArithmeticError):  #89 (line in Coconut source)
    """An ArithException: loss of precision."""  #90 (line in Coconut source)
    def __str__(self) -> str:  #91 (line in Coconut source)
        return "loss of precision"  #91 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #91 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #91 (line in Coconut source)

class Denormal(ArithmeticError):  #94 (line in Coconut source)
    """An ArithException: a denormalized number."""  #95 (line in Coconut source)
    def __str__(self) -> str:  #96 (line in Coconut source)
        return "denormal"  #96 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #96 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #96 (line in Coconut source)

class RatioZeroDenominator(ZeroDivisionError):  #99 (line in Coconut source)
    """An ArithException: a Ratio with a zero denominator."""  #100 (line in Coconut source)
    def __str__(self) -> str:  #101 (line in Coconut source)
        return "Ratio has zero denominator"  #101 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #101 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #101 (line in Coconut source)

class NestedAtomically(Exception):  #104 (line in Coconut source)
    """The exception raised by running atomically inside a transaction (as with unsafePerformIO)."""  #105 (line in Coconut source)
    def __str__(self) -> str:  #106 (line in Coconut source)
        return "Control.Concurrent.STM.atomically was nested"  #106 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #106 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #106 (line in Coconut source)

class BlockedIndefinitelyOnMVar(Exception):  #109 (line in Coconut source)
    """The exception raised by waiting for an MVar that no thread can fill or empty any more."""  #110 (line in Coconut source)
    def __str__(self) -> str:  #111 (line in Coconut source)
        return "thread blocked indefinitely in an MVar operation"  #111 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #111 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #111 (line in Coconut source)

class BlockedIndefinitelyOnSTM(Exception):  #114 (line in Coconut source)
    """The exception raised by retrying a transaction when no thread can change its TVars any more."""  #115 (line in Coconut source)
    def __str__(self) -> str:  #116 (line in Coconut source)
        return "thread blocked indefinitely in an STM transaction"  #116 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #116 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #116 (line in Coconut source)

class Deadlock(Exception):  #119 (line in Coconut source)
    """An exception for deadlocks (GHC's runtime, and this one, raise BlockedIndefinitelyOnMVar or -STM)."""  #120 (line in Coconut source)
    def __str__(self) -> str:  #121 (line in Coconut source)
        return "<<deadlock>>"  #121 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #121 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #121 (line in Coconut source)

class SomeAsyncException(BaseException):  #124 (line in Coconut source)
    """
    data SomeAsyncException = forall e. Exception e => SomeAsyncException e
    -- the superclass of the exceptions that are thrown to other threads
    """  #128 (line in Coconut source)


class AsyncException(SomeAsyncException):  #131 (line in Coconut source)
    """
    data AsyncException = StackOverflow | HeapOverflow | ThreadKilled | UserInterrupt
    -- StackOverflow, HeapOverflow, and UserInterrupt are Python's
    --  RecursionError, MemoryError, and KeyboardInterrupt
    """  #136 (line in Coconut source)


class ThreadKilled(AsyncException):  #139 (line in Coconut source)
    """The exception killThread throws to a thread."""  #140 (line in Coconut source)
    def __str__(self) -> str:  #141 (line in Coconut source)
        return "thread killed"  #141 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #141 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #141 (line in Coconut source)

_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", bound='BaseException', infer_variance=True)  #144 (line in Coconut source)

def toException(exc: _coconut_typevar_E_0) -> _coconut_typevar_E_0:  #144 (line in Coconut source)
    """
    toException :: Exception e => e -> SomeException
    -- the identity, since SomeException is a superclass here
    """  #148 (line in Coconut source)
    return exc  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toException)  #144 (line in Coconut source)


asyncExceptionToException = toException  #152 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", bound='BaseException', infer_variance=True)  #155 (line in Coconut source)

@_coconut_tco  #163 (line in Coconut source)
def fromException(  #155 (line in Coconut source)
    exc_type: T.Type[_coconut_typevar_E_1],  #156 (line in Coconut source)
    exc: BaseException  #157 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_E_1]:  #158 (line in Coconut source)
    """
    fromException :: Exception e => SomeException -> Maybe e
    -- Just(exc) if it's an exc_type (like cast(tp, x), this takes the type
    --  that Haskell would infer)
    """  #163 (line in Coconut source)
    if (isinstance)(exc, exc_type):  #164 (line in Coconut source)
        return _coconut_tail_call_of(Just)(exc)  #164 (line in Coconut source)
    return nothing  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromException)  #155 (line in Coconut source)


asyncExceptionFromException = fromException  #167 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def displayException(exc: BaseException) -> str:  #170 (line in Coconut source)
    """
    displayException :: Exception e => e -> String
    -- a human-readable message (a __displayException__ method overrides it)
    """  #174 (line in Coconut source)
    if (defines)(exc, "__displayException__"):  # type: ignore  #175 (line in Coconut source)
        return _coconut_tail_call_of(method(exc, "__displayException__"))()  # type: ignore  #175 (line in Coconut source)
    return str(exc) or type(exc).__name__  # type: ignore  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayException)  #170 (line in Coconut source)


def _handled_type(handler: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #178 (line in Coconut source)
    """The exception type(s) a handler catches, from its first parameter's annotation."""  #179 (line in Coconut source)
    try:  #180 (line in Coconut source)
        params = (tuple)(_inspect.signature(handler).parameters)  #181 (line in Coconut source)
        hints = T.get_type_hints(handler)  #182 (line in Coconut source)
    except Exception:  #183 (line in Coconut source)
        return Exception  #184 (line in Coconut source)
    if not params or params[0] not in hints:  #185 (line in Coconut source)
        return Exception  #186 (line in Coconut source)
    ann = unalias(hints[params[0]])  #187 (line in Coconut source)
    args = T.get_args(ann)  #188 (line in Coconut source)
    return (  #189 (line in Coconut source)
        args  #190 (line in Coconut source)
        if args  #191 (line in Coconut source)
        and all(((isinstance)(a, type) and (issubclass)(a, BaseException) for a in args))  #192 (line in Coconut source)
        else ann)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_type)  #178 (line in Coconut source)


def throw(exc: BaseException) -> T.Any:  #197 (line in Coconut source)
    """
    throw :: Exception e => e -> a
    """  #200 (line in Coconut source)
    raise exc  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def throwIO(exc: BaseException) -> IO[T.Any]:  #204 (line in Coconut source)
    """
    throwIO :: Exception e => e -> IO a
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: throw(exc))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIO)  #204 (line in Coconut source)


if TYPE_CHECKING:  #211 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #211 (line in Coconut source)
    @_coconut.typing.overload  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def evaluate(x: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #211 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #211 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #211 (line in Coconut source)
    @_coconut.typing.overload  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def evaluate(x: _coconut_typevar_A_0) -> IO[_coconut_typevar_A_0]:  #211 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #211 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def evaluate(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #211 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    @_coconut_match_params('0 x')  #211 (line in Coconut source)
    def evaluate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #211 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #211 (line in Coconut source)
        if not _coconut_match_check_0:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #219 (line in Coconut source)
                if (callable)(_coconut_match_temp_0):  #219 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  #219 (line in Coconut source)
                        _coconut_match_check_0 = True  #219 (line in Coconut source)
            if _coconut_match_check_0:  #219 (line in Coconut source)
                x = _coconut_match_set_name_x  #219 (line in Coconut source)

                return _coconut_tail_call_of(IO)(x)  #219 (line in Coconut source)

        if not _coconut_match_check_0:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #220 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_0 = True  #220 (line in Coconut source)
            if _coconut_match_check_0:  #220 (line in Coconut source)
                x = _coconut_match_set_name_x  #220 (line in Coconut source)

                return _coconut_tail_call_of(IO)(lambda: x)  #220 (line in Coconut source)



        if _coconut_match_check_0 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def evaluate[A]', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




@_coconut_tco  #223 (line in Coconut source)
def _attempt(action: T.Any) -> Expected:  #223 (line in Coconut source)
    """
    safe_call(unIO, action), except that it also catches BaseExceptions
    (safe_call only catches Exceptions), so that handlers for
    KeyboardInterrupt or ThreadKilled work; the callers re-raise anything
    they don't handle
    """  #229 (line in Coconut source)
    try:  #230 (line in Coconut source)
        return Expected(unIO(action))  #231 (line in Coconut source)
    except BaseException as err:  #232 (line in Coconut source)
        return _coconut_tail_call_of(Expected)(error=err)  # type: ignore  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #223 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #236 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #241 (line in Coconut source)
def catch(action: IO[_coconut_typevar_A_1], handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_0]]) -> IO[_coconut.typing.Union[_coconut_typevar_A_1, _coconut_typevar_B_0]]:  #236 (line in Coconut source)
    """
    catch :: Exception e => IO a -> (e -> IO a) -> IO a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #241 (line in Coconut source)
    # (checked now, since the action of await m `catch` f, which is (await m) `catch` f, isn't one)
    io = asIO(action)  #243 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attempt(io).handle(_handled_type(handler), _coconut_base_compose(handler, (unIO, 0, False))).unwrap())  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #236 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #247 (line in Coconut source)
if TYPE_CHECKING:  #247 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #247 (line in Coconut source)
        __match_args__ = ('handler',)  #247 (line in Coconut source)
        def __new__(cls, handler: '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]'):  #247 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #247 (line in Coconut source)
        @_coconut.property  #247 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]':  #247 (line in Coconut source)
            raise _coconut.NotImplementedError()  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.NamedTuple("Handler", [("handler", '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #247 (line in Coconut source)
        __slots__ = ()  #247 (line in Coconut source)
class Handler(_coconut_data_fields_Handler[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #247 (line in Coconut source)
    """
    data Handler a = forall e. Exception e => Handler (e -> IO a)
    -- the exception type comes from the annotation on handler's parameter,
    --  as with catch
    """  #252 (line in Coconut source)


    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ('handler',)  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        handler: _coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #247 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #255 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #255 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def catches(action: IO[_coconut_typevar_A_3], handlers: _coconut.typing.Iterable[Handler[_coconut_typevar_B_1]]) -> IO[_coconut.typing.Union[_coconut_typevar_A_3, _coconut_typevar_B_1]]:  #255 (line in Coconut source)
    """
    catches :: IO a -> [Handler a] -> IO a
    -- handles an exception with the first handler that catches its type
    """  #259 (line in Coconut source)
    hs = tuple(handlers)  #260 (line in Coconut source)
    io = asIO(action)  #261 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attempt(io).handle(BaseException, lambda e: _first_handler(hs, e)).unwrap())  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #255 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def _first_handler(handlers: T.Tuple[Handler, ...], exc: BaseException) -> T.Any:  #265 (line in Coconut source)
    handler = next(  #266 (line in Coconut source)
        (h.handler for h in handlers if (isinstance)(exc, _handled_type(h.handler))), None)  #267 (line in Coconut source)
    if handler is None:  #269 (line in Coconut source)
        raise exc  #270 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(T.cast(IO[T.Any], handler(exc)))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #265 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", bound='BaseException', infer_variance=True)  #274 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def mapException(func: _coconut.typing.Callable[[_coconut_typevar_E_2], BaseException], thunk: _coconut.typing.Callable[[], _coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #274 (line in Coconut source)
    """
    mapException :: (Exception e1, Exception e2) => (e1 -> e2) -> a -> a
    -- the value of thunk() (Haskell's a is lazy), with func applied to any
    --  exception that it raises of the type func's parameter is annotated with
    """  #279 (line in Coconut source)
    result = safe_call(thunk)  #280 (line in Coconut source)
    if (isinstance)(result.error, _handled_type(func)):  #281 (line in Coconut source)
        raise func(T.cast(_coconut_typevar_E_2, result.error)) from result.error  #282 (line in Coconut source)
    return _coconut_tail_call_of(result.unwrap)()  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapException)  #274 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #286 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #286 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_2]], action: IO[_coconut_typevar_A_5]) -> IO[_coconut.typing.Union[_coconut_typevar_A_5, _coconut_typevar_B_2]]:  #286 (line in Coconut source)
    """
    handle :: Exception e => (e -> IO a) -> IO a -> IO a
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(catch)(action, handler)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #286 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def _catch_just(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #293 (line in Coconut source)
    result = _attempt(action)  #294 (line in Coconut source)
    if result:  #295 (line in Coconut source)
        return result.result  #296 (line in Coconut source)
    _coconut_match_to_0 = pred(result.error)  #297 (line in Coconut source)
    _coconut_match_check_1 = False  #297 (line in Coconut source)
    if TYPE_CHECKING:  #297 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_sentinel  #297 (line in Coconut source)
        b = _coconut_sentinel  #297 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #297 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #297 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #297 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_2[0]  #297 (line in Coconut source)
            _coconut_match_check_1 = True  #297 (line in Coconut source)
    if _coconut_match_check_1:  #297 (line in Coconut source)
        b = _coconut_match_set_name_b  #297 (line in Coconut source)
    if _coconut_match_check_1:  #297 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(handler(b))  #298 (line in Coconut source)
    return _coconut_tail_call_of(result.unwrap)()  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_just)  #293 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #302 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def catchJust(  #302 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_3]],  #303 (line in Coconut source)
    action: IO[_coconut_typevar_A_6],  #304 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_B_3], IO[_coconut_typevar_A_6]]  #305 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_6]:  #306 (line in Coconut source)
    """
    catchJust :: Exception e => (e -> Maybe b) -> IO a -> (b -> IO a) -> IO a
    -- pred sees every exception, AsyncExceptions included, and lets one
    --  through by returning Nothing
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _catch_just(pred, action, handler))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #302 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #315 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def handleJust(  #315 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_4]],  #316 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_B_4], IO[_coconut_typevar_A_7]],  #317 (line in Coconut source)
    action: IO[_coconut_typevar_A_7]  #318 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_7]:  #319 (line in Coconut source)
    """
    handleJust :: Exception e => (e -> Maybe b) -> (b -> IO a) -> IO a -> IO a
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, action, handler)  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #315 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def try_(action: IO[_coconut_typevar_A_8], exc_type: T.Any=Exception) -> IO[Either[T.Any, _coconut_typevar_A_8]]:  #326 (line in Coconut source)
    """
    try :: Exception e => IO a -> IO (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception); this
    --  is like Coconut's safe_call, with the Expected it returns as an
    --  Either, except that exc_type can be a BaseException
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (fromExpected)(_attempt(action).expect_error(exc_type)))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #326 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #336 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_5]], action: IO[_coconut_typevar_A_9]) -> IO[Either[_coconut_typevar_B_5, _coconut_typevar_A_9]]:  #336 (line in Coconut source)
    """
    tryJust :: Exception e => (e -> Maybe b) -> IO a -> IO (Either b a)
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #340 (line in Coconut source)
        lambda: _catch_just(  #341 (line in Coconut source)
            lambda e: fmap(Left, pred(e)), fmap(Right, action), lambda x: IO(lambda: x)))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #336 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #347 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #347 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def bracket(acquire: IO[_coconut_typevar_A_10], release: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[T.Any]], use: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[_coconut_typevar_C_0]]) -> IO[_coconut_typevar_C_0]:  #347 (line in Coconut source)
    """
    bracket :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- e.g. bracket(openFile(path, ReadMode()), hClose, hGetContents); as in
    --  base, acquire and release run masked, so an exception thrown to the
    --  thread can't come between acquiring the resource and releasing it
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore:  #354 (line in Coconut source)
        ((bind)(acquire, (lambda resource:  #355 (line in Coconut source)
            (bind)(  #357 (line in Coconut source)
            onException(restore(use(resource)), release(resource)),  #356 (line in Coconut source)
            (lambda result: (seqM)(release(resource), pure(result))))))))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #347 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #362 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def bracket_(before: IO[T.Any], after: IO[T.Any], action: IO[_coconut_typevar_C_1]) -> IO[_coconut_typevar_C_1]:  #362 (line in Coconut source)
    """
    bracket_ :: IO a -> IO b -> IO c -> IO c
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: action)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #362 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #369 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #377 (line in Coconut source)
def bracketOnError(  #369 (line in Coconut source)
    acquire: IO[_coconut_typevar_A_11],  #370 (line in Coconut source)
    release: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[T.Any]],  #371 (line in Coconut source)
    use: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[_coconut_typevar_C_2]]  #372 (line in Coconut source)
    ) -> IO[_coconut_typevar_C_2]:  #373 (line in Coconut source)
    """
    bracketOnError :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- like bracket, but only runs release if use raises an exception
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #378 (line in Coconut source)
        lambda restore: (bind)(acquire,  #379 (line in Coconut source)
            (lambda resource: onException(restore(use(resource)), release(resource)))))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #369 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #385 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def finally_(action: IO[_coconut_typevar_A_12], finalizer: IO[T.Any]) -> IO[_coconut_typevar_A_12]:  #385 (line in Coconut source)
    """
    finally :: IO a -> IO b -> IO a
    """  #388 (line in Coconut source)
    io = asIO(action)  #389 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #390 (line in Coconut source)
        lambda restore: (bind)(onException(restore(io), finalizer),  #391 (line in Coconut source)
            (lambda result: (seqM)(finalizer, pure(result)))))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #385 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #397 (line in Coconut source)

@_coconut_tco  #401 (line in Coconut source)
def onException(action: IO[_coconut_typevar_A_13], handler: IO[T.Any]) -> IO[_coconut_typevar_A_13]:  #397 (line in Coconut source)
    """
    onException :: IO a -> IO b -> IO a
    -- runs handler and re-raises if action raises an exception
    """  #401 (line in Coconut source)
    io = asIO(action)  #402 (line in Coconut source)

    def run() -> T.Any:  #404 (line in Coconut source)
        try:  #405 (line in Coconut source)
            return unIO(io)  #406 (line in Coconut source)
        except BaseException:  #407 (line in Coconut source)
            unIO(handler)  #408 (line in Coconut source)
            raise  #409 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"T": lambda: T})  #404 (line in Coconut source)


    return _coconut_tail_call_of(IO)(run)  #411 (line in Coconut source)


# Asynchronous exceptions and masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #397 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def _masking(state: MaskingState, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO]) -> T.Any:  #417 (line in Coconut source)
    old = _masking_state()  #418 (line in Coconut source)
    return _coconut_tail_call_of(_with_mask)(  #419 (line in Coconut source)
        _stronger(old, state),  #420 (line in Coconut source)
        lambda: unIO(  #421 (line in Coconut source)
            body(  #422 (line in Coconut source)
                lambda action: IO(  #423 (line in Coconut source)
                    lambda: _with_mask(old, lambda: unIO(action))))))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masking)  #417 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #431 (line in Coconut source)

@_coconut_tco  #436 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_14]]) -> IO[_coconut_typevar_A_14]:  #431 (line in Coconut source)
    """
    mask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #436 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masking(MaskedInterruptible(), body))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #431 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #440 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def mask_(action: IO[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #440 (line in Coconut source)
    """
    mask_ :: IO a -> IO a
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda _: action)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #440 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #451 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_16]]) -> IO[_coconut_typevar_A_16]:  #447 (line in Coconut source)
    """
    uninterruptibleMask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- like mask, but even waiting for an MVar can't be interrupted
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _masking(MaskedUninterruptible(), body))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #447 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #455 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def uninterruptibleMask_(action: IO[_coconut_typevar_A_17]) -> IO[_coconut_typevar_A_17]:  #455 (line in Coconut source)
    """
    uninterruptibleMask_ :: IO a -> IO a
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask)(lambda _: action)  #459 (line in Coconut source)


#: getMaskingState :: IO MaskingState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #455 (line in Coconut source)


getMaskingState: IO[MaskingState] = IO(_masking_state)  #463 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #463 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #466 (line in Coconut source)

@_coconut_tco  #470 (line in Coconut source)
def interruptible(action: IO[_coconut_typevar_A_18]) -> IO[_coconut_typevar_A_18]:  #466 (line in Coconut source)
    """
    interruptible :: IO a -> IO a
    -- runs action unmasked if the thread is masked interruptibly
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (  #471 (line in Coconut source)
        _with_mask(Unmasked(), lambda: unIO(action))  #472 (line in Coconut source)
        if (isinstance)(_masking_state(), MaskedInterruptible)  #473 (line in Coconut source)
        else unIO(action)))  #474 (line in Coconut source)


#: allowInterrupt :: IO ()
#: -- raises an exception that's been thrown to the thread, if there is one,
#: --  even inside mask
if not TYPE_CHECKING: _coconut_lazy_annotate_def(interruptible)  #466 (line in Coconut source)


allowInterrupt: IO[Unit] = IO(lambda: _interruptible_point() or ())  #481 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #481 (line in Coconut source)


def _run_thread(state: MaskingState, action: T.Any) -> None:  #484 (line in Coconut source)
    """
    Runs a forked thread's action with the given masking state (as in GHC,
    being killed or blocked indefinitely ends it quietly).
    """  #488 (line in Coconut source)
    try:  #489 (line in Coconut source)
        _run_forked(state, lambda: unIO(action))  #490 (line in Coconut source)
    except (ThreadKilled, BlockedIndefinitelyOnMVar, BlockedIndefinitelyOnSTM):  #491 (line in Coconut source)
        pass  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_thread)  #484 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def throwTo(thread: T.Any, exc: BaseException) -> IO[Unit]:  #495 (line in Coconut source)
    """
    throwTo :: Exception e => ThreadId -> e -> IO ()
    -- raises exc in thread (a Control.Concurrent ThreadId or a
    --  threading.Thread), at once if it's unmasked and when it unmasks if
    --  it's masked (if several exceptions are thrown to a masked thread, it
    --  gets the first); throwing to the current thread raises exc directly,
    --  and throwing to a thread that has finished does nothing
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #504 (line in Coconut source)
        lambda: _throw_to(  #505 (line in Coconut source)
            thread.thread if (hasattr)(thread, "thread") else thread, exc  #506 (line in Coconut source)
        ) or ())  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwTo)  #495 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #511 (line in Coconut source)

def assert_(cond: bool, x: _coconut_typevar_A_19) -> _coconut_typevar_A_19:  #511 (line in Coconut source)
    """
    assert :: Bool -> a -> a
    """  #514 (line in Coconut source)
    if not cond:  #515 (line in Coconut source)
        raise AssertionError("Assertion failed")  #516 (line in Coconut source)
    return x  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #511 (line in Coconut source)


__all__ = [  #520 (line in Coconut source)
    "SomeException",  #521 (line in Coconut source)
    "IOException",  #522 (line in Coconut source)
    "ArithException",  #523 (line in Coconut source)
    "ArrayException",  #524 (line in Coconut source)
    "AssertionFailed",  #525 (line in Coconut source)
    "StackOverflow",  #526 (line in Coconut source)
    "HeapOverflow",  #527 (line in Coconut source)
    "UserInterrupt",  #528 (line in Coconut source)
    "PatternMatchFail",  #529 (line in Coconut source)
    "NoMethodError",  #530 (line in Coconut source)
    "RecConError",  #531 (line in Coconut source)
    "RecSelError",  #532 (line in Coconut source)
    "TypeError",  #533 (line in Coconut source)
    "NestedAtomically",  #534 (line in Coconut source)
    "BlockedIndefinitelyOnMVar",  #535 (line in Coconut source)
    "BlockedIndefinitelyOnSTM",  #536 (line in Coconut source)
    "Deadlock",  #537 (line in Coconut source)
    "SomeAsyncException",  #538 (line in Coconut source)
    "AsyncException",  #539 (line in Coconut source)
    "ThreadKilled",  #540 (line in Coconut source)
    "toException",  #541 (line in Coconut source)
    "fromException",  #542 (line in Coconut source)
    "asyncExceptionToException",  #543 (line in Coconut source)
    "asyncExceptionFromException",  #544 (line in Coconut source)
    "displayException",  #545 (line in Coconut source)
    "Handler",  #546 (line in Coconut source)
    "catches",  #547 (line in Coconut source)
    "ErrorCall",  #548 (line in Coconut source)
    "NonTermination",  #549 (line in Coconut source)
    "FixIOException",  #550 (line in Coconut source)
    "Overflow",  #551 (line in Coconut source)
    "Underflow",  #552 (line in Coconut source)
    "LossOfPrecision",  #553 (line in Coconut source)
    "DivideByZero",  #554 (line in Coconut source)
    "Denormal",  #555 (line in Coconut source)
    "RatioZeroDenominator",  #556 (line in Coconut source)
    "IOError",  #557 (line in Coconut source)
    "ioError",  #558 (line in Coconut source)
    "userError",  #559 (line in Coconut source)
    "throw",  #560 (line in Coconut source)
    "throwIO",  #561 (line in Coconut source)
    "evaluate",  #562 (line in Coconut source)
    "mapException",  #563 (line in Coconut source)
    "catch",  #564 (line in Coconut source)
    "handle",  #565 (line in Coconut source)
    "catchJust",  #566 (line in Coconut source)
    "handleJust",  #567 (line in Coconut source)
    "try_",  #568 (line in Coconut source)
    "tryJust",  #569 (line in Coconut source)
    "bracket",  #570 (line in Coconut source)
    "bracket_",  #571 (line in Coconut source)
    "bracketOnError",  #572 (line in Coconut source)
    "finally_",  #573 (line in Coconut source)
    "onException",  #574 (line in Coconut source)
    "MaskingState",  #575 (line in Coconut source)
    "Unmasked",  #576 (line in Coconut source)
    "MaskedInterruptible",  #577 (line in Coconut source)
    "MaskedUninterruptible",  #578 (line in Coconut source)
    "mask",  #579 (line in Coconut source)
    "mask_",  #580 (line in Coconut source)
    "uninterruptibleMask",  #581 (line in Coconut source)
    "uninterruptibleMask_",  #582 (line in Coconut source)
    "getMaskingState",  #583 (line in Coconut source)
    "interruptible",  #584 (line in Coconut source)
    "allowInterrupt",  #585 (line in Coconut source)
    "throwTo",  #586 (line in Coconut source)
    "assert_"]  #587 (line in Coconut source)
