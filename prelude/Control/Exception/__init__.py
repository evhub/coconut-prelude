#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12a80373

# Compiled with Coconut version 3.4.0-post_dev130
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
    _coconut_header_info = ('3.4.0-post_dev130', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from functools import partial as _partial  #26 (line in Coconut source)
import inspect as _inspect  #27 (line in Coconut source)

from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.util import unalias  #30 (line in Coconut source)
from prelude.base.types import Either  #31 (line in Coconut source)
from prelude.base.types import Maybe  #31 (line in Coconut source)
from prelude.base.types import Unit  #31 (line in Coconut source)
from prelude.base.types import ErrorCall  #31 (line in Coconut source)
from prelude.base.types import NonTermination  #31 (line in Coconut source)
from prelude.base.types import FixIOException  #31 (line in Coconut source)
from prelude.base.types import Left  #31 (line in Coconut source)
from prelude.base.types import Right  #31 (line in Coconut source)
from prelude.base.types import Just  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.base.io import IO  #43 (line in Coconut source)
from prelude.base.io import asIO  #43 (line in Coconut source)
from prelude.base.io import unIO  #43 (line in Coconut source)
from prelude.base.io import IOError  #43 (line in Coconut source)
from prelude.base.io import ioError  #43 (line in Coconut source)
from prelude.base.io import userError  #43 (line in Coconut source)
from prelude.base.classes import Monadic  #44 (line in Coconut source)
from prelude.base.classes import fmap  #44 (line in Coconut source)
from prelude.base.classes import bind  #44 (line in Coconut source)
from prelude.base.classes import seqM  #44 (line in Coconut source)
from prelude.base.classes import pure  #44 (line in Coconut source)
from prelude.base.masking import MaskingState  #45 (line in Coconut source)
from prelude.base.masking import Unmasked  #45 (line in Coconut source)
from prelude.base.masking import MaskedInterruptible  #45 (line in Coconut source)
from prelude.base.masking import MaskedUninterruptible  #45 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #45 (line in Coconut source)
from prelude.base.masking import _masking_state  #45 (line in Coconut source)
from prelude.base.masking import _stronger  #45 (line in Coconut source)
from prelude.base.masking import _with_mask  #45 (line in Coconut source)
from prelude.base.masking import _run_forked  #45 (line in Coconut source)
from prelude.base.masking import _throw_to  #45 (line in Coconut source)
from prelude.Data.Either import fromExpected  #57 (line in Coconut source)


SomeException = Exception  #60 (line in Coconut source)
IOException = OSError  #61 (line in Coconut source)
ArithException = ArithmeticError  #62 (line in Coconut source)
Overflow = OverflowError  #63 (line in Coconut source)
DivideByZero = ZeroDivisionError  #64 (line in Coconut source)
ArrayException = IndexError  #65 (line in Coconut source)
AssertionFailed = AssertionError  #66 (line in Coconut source)
StackOverflow = RecursionError  #67 (line in Coconut source)
HeapOverflow = MemoryError  #68 (line in Coconut source)
UserInterrupt = KeyboardInterrupt  #69 (line in Coconut source)

#: -- a match statement or a pattern-matching function that no case matched
PatternMatchFail = MatchError  #72 (line in Coconut source)
#: -- a class method that has no definition
NoMethodError = NotImplementedError  #74 (line in Coconut source)
#: -- a constructor called without all of its fields
RecConError = TypeError  #76 (line in Coconut source)
#: -- a field that the constructor doesn't have
RecSelError = AttributeError  #78 (line in Coconut source)
TypeError = RecConError  #79 (line in Coconut source)


class Underflow(ArithmeticError):  #82 (line in Coconut source)
    """
    The ArithException raised by arithmetic that goes below a type's range
    (as when a Natural would go negative).
    """  #86 (line in Coconut source)
    def __str__(self) -> str:  #87 (line in Coconut source)
        return "arithmetic underflow"  #87 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #87 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #87 (line in Coconut source)

class LossOfPrecision(ArithmeticError):  #90 (line in Coconut source)
    """An ArithException: loss of precision."""  #91 (line in Coconut source)
    def __str__(self) -> str:  #92 (line in Coconut source)
        return "loss of precision"  #92 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #92 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #92 (line in Coconut source)

class Denormal(ArithmeticError):  #95 (line in Coconut source)
    """An ArithException: a denormalized number."""  #96 (line in Coconut source)
    def __str__(self) -> str:  #97 (line in Coconut source)
        return "denormal"  #97 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #97 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #97 (line in Coconut source)

class RatioZeroDenominator(ZeroDivisionError):  #100 (line in Coconut source)
    """An ArithException: a Ratio with a zero denominator."""  #101 (line in Coconut source)
    def __str__(self) -> str:  #102 (line in Coconut source)
        return "Ratio has zero denominator"  #102 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #102 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #102 (line in Coconut source)

class NestedAtomically(Exception):  #105 (line in Coconut source)
    """The exception raised by running atomically inside a transaction (as with unsafePerformIO)."""  #106 (line in Coconut source)
    def __str__(self) -> str:  #107 (line in Coconut source)
        return "Control.Concurrent.STM.atomically was nested"  #107 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #107 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #107 (line in Coconut source)

class BlockedIndefinitelyOnMVar(Exception):  #110 (line in Coconut source)
    """The exception raised by waiting for an MVar that no thread can fill or empty any more."""  #111 (line in Coconut source)
    def __str__(self) -> str:  #112 (line in Coconut source)
        return "thread blocked indefinitely in an MVar operation"  #112 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #112 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #112 (line in Coconut source)

class BlockedIndefinitelyOnSTM(Exception):  #115 (line in Coconut source)
    """The exception raised by retrying a transaction when no thread can change its TVars any more."""  #116 (line in Coconut source)
    def __str__(self) -> str:  #117 (line in Coconut source)
        return "thread blocked indefinitely in an STM transaction"  #117 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #117 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #117 (line in Coconut source)

class Deadlock(Exception):  #120 (line in Coconut source)
    """An exception for deadlocks (GHC's runtime, and this one, raise BlockedIndefinitelyOnMVar or -STM)."""  #121 (line in Coconut source)
    def __str__(self) -> str:  #122 (line in Coconut source)
        return "<<deadlock>>"  #122 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #122 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #122 (line in Coconut source)

class SomeAsyncException(BaseException):  #125 (line in Coconut source)
    """
    data SomeAsyncException = forall e. Exception e => SomeAsyncException e
    -- the superclass of the exceptions that are thrown to other threads
    """  #129 (line in Coconut source)


class AsyncException(SomeAsyncException):  #132 (line in Coconut source)
    """
    data AsyncException = StackOverflow | HeapOverflow | ThreadKilled | UserInterrupt
    -- StackOverflow, HeapOverflow, and UserInterrupt are Python's
    --  RecursionError, MemoryError, and KeyboardInterrupt
    """  #137 (line in Coconut source)


class ThreadKilled(AsyncException):  #140 (line in Coconut source)
    """The exception killThread throws to a thread."""  #141 (line in Coconut source)
    def __str__(self) -> str:  #142 (line in Coconut source)
        return "thread killed"  #142 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #142 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #142 (line in Coconut source)

_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", bound='BaseException', infer_variance=True)  #145 (line in Coconut source)

def toException(exc: _coconut_typevar_E_0) -> _coconut_typevar_E_0:  #145 (line in Coconut source)
    """
    toException :: Exception e => e -> SomeException
    -- the identity, since SomeException is a superclass here
    """  #149 (line in Coconut source)
    return exc  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toException)  #145 (line in Coconut source)


asyncExceptionToException = toException  #153 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", bound='BaseException', infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def fromException(  #156 (line in Coconut source)
    exc_type: T.Type[_coconut_typevar_E_1],  #157 (line in Coconut source)
    exc: BaseException  #158 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_E_1]:  #159 (line in Coconut source)
    """
    fromException :: Exception e => SomeException -> Maybe e
    -- Just(exc) if it's an exc_type (like cast(tp, x), this takes the type
    --  that Haskell would infer)
    """  #164 (line in Coconut source)
    if (isinstance)(exc, exc_type):  #165 (line in Coconut source)
        return _coconut_tail_call_of(Just)(exc)  #165 (line in Coconut source)
    return nothing  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromException)  #156 (line in Coconut source)


asyncExceptionFromException = fromException  #168 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def displayException(exc: BaseException) -> str:  #171 (line in Coconut source)
    """
    displayException :: Exception e => e -> String
    -- a human-readable message (a __displayException__ method overrides it)
    """  #175 (line in Coconut source)
    if (defines)(exc, "__displayException__"):  # type: ignore  #176 (line in Coconut source)
        return _coconut_tail_call_of(method(exc, "__displayException__"))()  # type: ignore  #176 (line in Coconut source)
    return str(exc) or type(exc).__name__  # type: ignore  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayException)  #171 (line in Coconut source)


def _handled_type(handler: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #179 (line in Coconut source)
    """The exception type(s) a handler catches, from its first parameter's annotation."""  #180 (line in Coconut source)
    try:  #181 (line in Coconut source)
        params = (tuple)(_inspect.signature(handler).parameters)  #182 (line in Coconut source)
        hints = T.get_type_hints(_function_of(handler))  #183 (line in Coconut source)
    except Exception:  #184 (line in Coconut source)
        return Exception  #185 (line in Coconut source)
    if not params or params[0] not in hints:  #186 (line in Coconut source)
        return Exception  #187 (line in Coconut source)
    ann = unalias(hints[params[0]])  #188 (line in Coconut source)
    args = T.get_args(ann)  #189 (line in Coconut source)
    return (  #190 (line in Coconut source)
        args  #191 (line in Coconut source)
        if args  #192 (line in Coconut source)
        and all(((isinstance)(a, type) and (issubclass)(a, BaseException) for a in args))  #193 (line in Coconut source)
        else ann)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_type)  #179 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def _function_of(func: T.Any) -> T.Any:  #198 (line in Coconut source)
        """What a partial application, as in f$(x), applies."""  #198 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_partial, _coconut.typing.cast(_partial, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #201 (line in Coconut source)
        if _coconut.is_instance(func, _coconut_case_instance_0):  #201 (line in Coconut source)
            _coconut_case_func_0 = func  #201 (line in Coconut source)
            return _function_of(_coconut_case_func_0.func)  #201 (line in Coconut source)
        return func  #202 (line in Coconut source)


else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('0 func', {"func": 'T.Any', "return": 'T.Any'})  #198 (line in Coconut source)
    def _function_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
        """What a partial application, as in f$(x), applies."""  #198 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #198 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #198 (line in Coconut source)
        while True:  #198 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #198 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #198 (line in Coconut source)
            if not _coconut_match_check_0:  #201 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #201 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, _partial):  #201 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_0  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_0 = True  #201 (line in Coconut source)
                if _coconut_match_check_0:  #201 (line in Coconut source)
                    func = _coconut_match_set_name_func  #201 (line in Coconut source)

                    try:  #201 (line in Coconut source)
                        _coconut_tre_check_0 = _function_of is _coconut_recursive_func_0  #201 (line in Coconut source)
                    except _coconut.NameError:  #201 (line in Coconut source)
                        _coconut_tre_check_0 = False  #201 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #201 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func.func)  #201 (line in Coconut source)
                        continue  #201 (line in Coconut source)
                    else:  #201 (line in Coconut source)
                        return _coconut_tail_call_of(_function_of)(func.func)  #201 (line in Coconut source)


            if not _coconut_match_check_0:  #202 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #202 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #202 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1  #202 (line in Coconut source)
                    if not _coconut_match_kwargs:  #202 (line in Coconut source)
                        _coconut_match_check_0 = True  #202 (line in Coconut source)
                if _coconut_match_check_0:  #202 (line in Coconut source)
                    func = _coconut_match_set_name_func  #202 (line in Coconut source)

                    return func  #202 (line in Coconut source)



            if _coconut_match_check_0 is False:  #198 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _function_of', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)
            return None  #198 (line in Coconut source)

    _coconut_recursive_func_0 = _function_of  #198 (line in Coconut source)



def throw(exc: BaseException) -> T.Any:  #205 (line in Coconut source)
    """
    throw :: Exception e => e -> a
    """  #208 (line in Coconut source)
    raise exc  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def throwIO(exc: BaseException) -> IO[T.Any]:  #212 (line in Coconut source)
    """
    throwIO :: Exception e => e -> IO a
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(throw, exc))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIO)  #212 (line in Coconut source)


if TYPE_CHECKING:  #219 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #219 (line in Coconut source)
    @_coconut.typing.overload  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def evaluate(x: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #219 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #219 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #219 (line in Coconut source)
    @_coconut.typing.overload  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def evaluate(x: _coconut_typevar_A_0) -> IO[_coconut_typevar_A_0]:  #219 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #219 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    def evaluate(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #219 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    @_coconut_tco  #219 (line in Coconut source)
    @_coconut_match_params('0 x')  #219 (line in Coconut source)
    def evaluate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #219 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #219 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #219 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #219 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #219 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #219 (line in Coconut source)
        if not _coconut_match_check_1:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #227 (line in Coconut source)
                if (callable)(_coconut_match_temp_2):  #227 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #227 (line in Coconut source)
                    if not _coconut_match_kwargs:  #227 (line in Coconut source)
                        _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)
                x = _coconut_match_set_name_x  #227 (line in Coconut source)

                return _coconut_tail_call_of(IO)(x)  #227 (line in Coconut source)

        if not _coconut_match_check_1:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #228 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_1 = True  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                x = _coconut_match_set_name_x  #228 (line in Coconut source)

                return _coconut_tail_call_of(IO)(const(x))  #228 (line in Coconut source)



        if _coconut_match_check_1 is False:  #219 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def evaluate[A]', _coconut_match_args, _coconut_match_kwargs)  #219 (line in Coconut source)




@_coconut_tco  #231 (line in Coconut source)
def _attempt(action: T.Any) -> Expected:  #231 (line in Coconut source)
    """
    safe_call(unIO, action), except that it also catches BaseExceptions
    (safe_call only catches Exceptions), so that handlers for
    KeyboardInterrupt or ThreadKilled work; the callers re-raise anything
    they don't handle
    """  #237 (line in Coconut source)
    try:  #238 (line in Coconut source)
        return Expected(unIO(action))  #239 (line in Coconut source)
    except BaseException as err:  #240 (line in Coconut source)
        return _coconut_tail_call_of(Expected)(error=err)  # type: ignore  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #231 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def _catching(io: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #244 (line in Coconut source)
    return _coconut_tail_call_of(_attempt(io).handle(_handled_type(handler), _coconut_base_compose(handler, (unIO, 0, False))).unwrap)()  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catching)  #244 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #248 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #248 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def catch(action: IO[_coconut_typevar_A_1], handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_0]]) -> IO[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_0]]:  #248 (line in Coconut source)
    """
    catch :: Exception e => IO a -> (e -> IO a) -> IO a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't)
    """  #253 (line in Coconut source)
    # (checked now, since the action of await m `catch` f, which is (await m) `catch` f, isn't one)
    return _coconut_tail_call_of(IO)(_coconut_partial(_catching, asIO(action), handler))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #248 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #258 (line in Coconut source)
if TYPE_CHECKING:  #258 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #258 (line in Coconut source)
        __match_args__ = ('handler',)  #258 (line in Coconut source)
        def __new__(cls, handler: '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]'):  #258 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #258 (line in Coconut source)
        @_coconut.property  #258 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]':  #258 (line in Coconut source)
            raise _coconut.NotImplementedError()  #258 (line in Coconut source)
else:  #258 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.NamedTuple("Handler", [("handler", '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #258 (line in Coconut source)
        __slots__ = ()  #258 (line in Coconut source)
class Handler(_coconut_data_fields_Handler[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #258 (line in Coconut source)
    """
    data Handler a = forall e. Exception e => Handler (e -> IO a)
    -- the exception type comes from the annotation on handler's parameter,
    --  as with catch
    """  #263 (line in Coconut source)


    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ('handler',)  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        handler: _coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_2]]  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #258 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #266 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #270 (line in Coconut source)
def catches(action: IO[_coconut_typevar_A_3], handlers: _coconut.typing.Iterable[Handler[_coconut_typevar_B_1]]) -> IO[_coconut.Union[_coconut_typevar_A_3, _coconut_typevar_B_1]]:  #266 (line in Coconut source)
    """
    catches :: IO a -> [Handler a] -> IO a
    -- handles an exception with the first handler that catches its type
    """  #270 (line in Coconut source)
    hs = tuple(handlers)  #271 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_lambda_partial(_catch_just, lambda e: _first_handler(hs, e), asIO(action), lambda h: h()))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #266 (line in Coconut source)


def _first_handler(handlers: T.Tuple[Handler, ...], exc: BaseException) -> Maybe[T.Any]:  #275 (line in Coconut source)
    """The first handler for exc's type, given exc."""  #276 (line in Coconut source)
    return next((  #277 (line in Coconut source)
            Just(_coconut_partial(h.handler, exc))  #279 (line in Coconut source)
            for h in handlers  #280 (line in Coconut source)
            if (isinstance)(exc, _handled_type(h.handler))),  #281 (line in Coconut source)
        nothing)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #275 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", bound='BaseException', infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def mapException(func: _coconut.typing.Callable[[_coconut_typevar_E_2], BaseException], thunk: _coconut.typing.Callable[[], _coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #287 (line in Coconut source)
    """
    mapException :: (Exception e1, Exception e2) => (e1 -> e2) -> a -> a
    -- the value of thunk() (Haskell's a is lazy), with func applied to any
    --  exception that it raises of the type func's parameter is annotated with
    """  #292 (line in Coconut source)
    result = safe_call(thunk)  #293 (line in Coconut source)
    if (isinstance)(result.error, _handled_type(func)):  #294 (line in Coconut source)
        raise func(T.cast(_coconut_typevar_E_2, result.error)) from result.error  #295 (line in Coconut source)
    return _coconut_tail_call_of(result.unwrap)()  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapException)  #287 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #299 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_2]], action: IO[_coconut_typevar_A_5]) -> IO[_coconut.Union[_coconut_typevar_A_5, _coconut_typevar_B_2]]:  #299 (line in Coconut source)
    """
    handle :: Exception e => (e -> IO a) -> IO a -> IO a
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(catch)(action, handler)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _catch_just(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #306 (line in Coconut source)
    result = _attempt(action)  #307 (line in Coconut source)
    if result:  #308 (line in Coconut source)
        return result.result  #309 (line in Coconut source)
    _coconut_match_to_0 = pred(result.error)  #310 (line in Coconut source)
    _coconut_match_check_2 = False  #310 (line in Coconut source)
    if TYPE_CHECKING:  #310 (line in Coconut source)
        _coconut_match_set_name_b = _coconut_sentinel  #310 (line in Coconut source)
        b = _coconut_sentinel  #310 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Just):  #310 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #310 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_4[0]  #310 (line in Coconut source)
            _coconut_match_check_2 = True  #310 (line in Coconut source)
    if _coconut_match_check_2:  #310 (line in Coconut source)
        b = _coconut_match_set_name_b  #310 (line in Coconut source)
    if _coconut_match_check_2:  #310 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(handler(b))  #311 (line in Coconut source)
    return _coconut_tail_call_of(result.unwrap)()  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_just)  #306 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #315 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def catchJust(  #315 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_3]],  #316 (line in Coconut source)
    action: IO[_coconut_typevar_A_6],  #317 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_B_3], IO[_coconut_typevar_A_6]]  #318 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_6]:  #319 (line in Coconut source)
    """
    catchJust :: Exception e => (e -> Maybe b) -> IO a -> (b -> IO a) -> IO a
    -- pred sees every exception, AsyncExceptions included, and lets one
    --  through by returning Nothing
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_catch_just, pred, action, handler))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #315 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #328 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #328 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def handleJust(  #328 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_4]],  #329 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_B_4], IO[_coconut_typevar_A_7]],  #330 (line in Coconut source)
    action: IO[_coconut_typevar_A_7]  #331 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_7]:  #332 (line in Coconut source)
    """
    handleJust :: Exception e => (e -> Maybe b) -> (b -> IO a) -> IO a -> IO a
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, action, handler)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #328 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _trying(action: T.Any, exc_type: T.Any) -> Either[T.Any, T.Any]:  #339 (line in Coconut source)
    return _coconut_tail_call_of((fromExpected))(_attempt(action).expect_error(exc_type))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trying)  #339 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #349 (line in Coconut source)
def try_(action: IO[_coconut_typevar_A_8], exc_type: T.Any=Exception) -> IO[Either[T.Any, _coconut_typevar_A_8]]:  #343 (line in Coconut source)
    """
    try :: Exception e => IO a -> IO (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception); this
    --  is like Coconut's safe_call, with the Expected it returns as an
    --  Either, except that exc_type can be a BaseException
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_trying, action, exc_type))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #343 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #353 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #356 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_5]], action: IO[_coconut_typevar_A_9]) -> IO[Either[_coconut_typevar_B_5, _coconut_typevar_A_9]]:  #353 (line in Coconut source)
    """
    tryJust :: Exception e => (e -> Maybe b) -> IO a -> IO (Either b a)
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_lambda_partial(_catch_just, lambda e: fmap(Left, pred(e)), fmap(Right, action), IO.__pure__))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #353 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #360 (line in Coconut source)

@_coconut_tco  #366 (line in Coconut source)
def bracket(acquire: IO[_coconut_typevar_A_10], release: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[T.Any]], use: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[_coconut_typevar_C_0]]) -> IO[_coconut_typevar_C_0]:  #360 (line in Coconut source)
    """
    bracket :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- e.g. bracket(openFile(path, ReadMode()), hClose, hGetContents); as in
    --  base, acquire and release run masked, so an exception thrown to the
    --  thread can't come between acquiring the resource and releasing it
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore:  #367 (line in Coconut source)
        ((bind)(acquire, (lambda resource:  #368 (line in Coconut source)
            (bind)(  #370 (line in Coconut source)
            onException(restore(use(resource)), release(resource)),  #369 (line in Coconut source)
            (lambda result: (seqM)(release(resource), pure(result))))))))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #360 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #375 (line in Coconut source)

@_coconut_tco  #378 (line in Coconut source)
def bracket_(before: IO[T.Any], after: IO[T.Any], action: IO[_coconut_typevar_C_1]) -> IO[_coconut_typevar_C_1]:  #375 (line in Coconut source)
    """
    bracket_ :: IO a -> IO b -> IO c -> IO c
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: action)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #375 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #382 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #390 (line in Coconut source)
def bracketOnError(  #382 (line in Coconut source)
    acquire: IO[_coconut_typevar_A_11],  #383 (line in Coconut source)
    release: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[T.Any]],  #384 (line in Coconut source)
    use: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[_coconut_typevar_C_2]]  #385 (line in Coconut source)
    ) -> IO[_coconut_typevar_C_2]:  #386 (line in Coconut source)
    """
    bracketOnError :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- like bracket, but only runs release if use raises an exception
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #391 (line in Coconut source)
        lambda restore: (bind)(acquire,  #392 (line in Coconut source)
            (lambda resource: onException(restore(use(resource)), release(resource)))))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #382 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #401 (line in Coconut source)
def finally_(action: IO[_coconut_typevar_A_12], finalizer: IO[T.Any]) -> IO[_coconut_typevar_A_12]:  #398 (line in Coconut source)
    """
    finally :: IO a -> IO b -> IO a
    """  #401 (line in Coconut source)
    io = asIO(action)  #402 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #403 (line in Coconut source)
        lambda restore: (bind)(onException(restore(io), finalizer),  #404 (line in Coconut source)
            (lambda result: (seqM)(finalizer, pure(result)))))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #398 (line in Coconut source)


def _on_exception(io: T.Any, handler: T.Any) -> T.Any:  #410 (line in Coconut source)
    try:  #411 (line in Coconut source)
        return unIO(io)  #412 (line in Coconut source)
    except BaseException:  #413 (line in Coconut source)
        unIO(handler)  #414 (line in Coconut source)
        raise  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_exception)  #410 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #422 (line in Coconut source)
def onException(action: IO[_coconut_typevar_A_13], handler: IO[T.Any]) -> IO[_coconut_typevar_A_13]:  #418 (line in Coconut source)
    """
    onException :: IO a -> IO b -> IO a
    -- runs handler and re-raises if action raises an exception
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_on_exception, asIO(action), handler))  #423 (line in Coconut source)


# Asynchronous exceptions and masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #418 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def _running_with_mask(state: MaskingState, action: T.Any) -> T.Any:  #429 (line in Coconut source)
    return _coconut_tail_call_of(_with_mask)(state, lambda: unIO(action))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running_with_mask)  #429 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def _masking(state: MaskingState, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO]) -> T.Any:  #433 (line in Coconut source)
    old = _masking_state()  #434 (line in Coconut source)
    return _coconut_tail_call_of(_with_mask)(  #435 (line in Coconut source)
        _stronger(old, state),  #436 (line in Coconut source)
        lambda: unIO(body(lambda action: IO(_coconut_partial(_running_with_mask, old, action)))))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masking)  #433 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #441 (line in Coconut source)

@_coconut_tco  #446 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_14]]) -> IO[_coconut_typevar_A_14]:  #441 (line in Coconut source)
    """
    mask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_masking, MaskedInterruptible(), body))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #441 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #450 (line in Coconut source)

@_coconut_tco  #453 (line in Coconut source)
def mask_(action: IO[_coconut_typevar_A_15]) -> IO[_coconut_typevar_A_15]:  #450 (line in Coconut source)
    """
    mask_ :: IO a -> IO a
    """  #453 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda _: action)  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #450 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #457 (line in Coconut source)

@_coconut_tco  #461 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_16]]) -> IO[_coconut_typevar_A_16]:  #457 (line in Coconut source)
    """
    uninterruptibleMask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- like mask, but even waiting for an MVar can't be interrupted
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_masking, MaskedUninterruptible(), body))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #457 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #465 (line in Coconut source)

@_coconut_tco  #468 (line in Coconut source)
def uninterruptibleMask_(action: IO[_coconut_typevar_A_17]) -> IO[_coconut_typevar_A_17]:  #465 (line in Coconut source)
    """
    uninterruptibleMask_ :: IO a -> IO a
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask)(lambda _: action)  #469 (line in Coconut source)


#: getMaskingState :: IO MaskingState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #465 (line in Coconut source)


getMaskingState: IO[MaskingState] = IO(_masking_state)  #473 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #473 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def _interruptible(action: T.Any) -> T.Any:  #476 (line in Coconut source)
    if (isinstance)(_masking_state(), MaskedInterruptible):  #478 (line in Coconut source)
        return _coconut_tail_call_of(_with_mask)(Unmasked(), lambda: unIO(action))  #477 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(action)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interruptible)  #476 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #483 (line in Coconut source)

@_coconut_tco  #487 (line in Coconut source)
def interruptible(action: IO[_coconut_typevar_A_18]) -> IO[_coconut_typevar_A_18]:  #483 (line in Coconut source)
    """
    interruptible :: IO a -> IO a
    -- runs action unmasked if the thread is masked interruptibly
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_interruptible, action))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interruptible)  #483 (line in Coconut source)


def _allow_interrupt() -> Unit:  #491 (line in Coconut source)
    return _interruptible_point() or ()  #491 (line in Coconut source)


#: allowInterrupt :: IO ()
#: -- raises an exception that's been thrown to the thread, if there is one,
#: --  even inside mask
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allow_interrupt)  #491 (line in Coconut source)


allowInterrupt: IO[Unit] = IO(_allow_interrupt)  #497 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #497 (line in Coconut source)


def _run_thread(state: MaskingState, action: T.Any) -> None:  #500 (line in Coconut source)
    """
    Runs a forked thread's action with the given masking state (as in GHC,
    being killed or blocked indefinitely ends it quietly).
    """  #504 (line in Coconut source)
    try:  #505 (line in Coconut source)
        _run_forked(state, lambda: unIO(action))  #506 (line in Coconut source)
    except (ThreadKilled, BlockedIndefinitelyOnMVar, BlockedIndefinitelyOnSTM):  #507 (line in Coconut source)
        pass  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_thread)  #500 (line in Coconut source)


def _throw_to_thread(thread: T.Any, exc: BaseException) -> Unit:  #511 (line in Coconut source)
    return _throw_to(thread.thread if (hasattr)(thread, "thread") else thread, exc) or ()  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_to_thread)  #511 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def throwTo(thread: T.Any, exc: BaseException) -> IO[Unit]:  #515 (line in Coconut source)
    """
    throwTo :: Exception e => ThreadId -> e -> IO ()
    -- raises exc in thread (a Control.Concurrent ThreadId or a
    --  threading.Thread), at once if it's unmasked and when it unmasks if
    --  it's masked (if several exceptions are thrown to a masked thread, it
    --  gets the first); throwing to the current thread raises exc directly,
    --  and throwing to a thread that has finished does nothing
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_throw_to_thread, thread, exc))  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwTo)  #515 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #527 (line in Coconut source)

def assert_(cond: bool, x: _coconut_typevar_A_19) -> _coconut_typevar_A_19:  #527 (line in Coconut source)
    """
    assert :: Bool -> a -> a
    """  #530 (line in Coconut source)
    if not cond:  #531 (line in Coconut source)
        raise AssertionError("Assertion failed")  #532 (line in Coconut source)
    return x  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #527 (line in Coconut source)


__all__ = [  #536 (line in Coconut source)
    "SomeException",  #537 (line in Coconut source)
    "IOException",  #538 (line in Coconut source)
    "ArithException",  #539 (line in Coconut source)
    "ArrayException",  #540 (line in Coconut source)
    "AssertionFailed",  #541 (line in Coconut source)
    "StackOverflow",  #542 (line in Coconut source)
    "HeapOverflow",  #543 (line in Coconut source)
    "UserInterrupt",  #544 (line in Coconut source)
    "PatternMatchFail",  #545 (line in Coconut source)
    "NoMethodError",  #546 (line in Coconut source)
    "RecConError",  #547 (line in Coconut source)
    "RecSelError",  #548 (line in Coconut source)
    "TypeError",  #549 (line in Coconut source)
    "NestedAtomically",  #550 (line in Coconut source)
    "BlockedIndefinitelyOnMVar",  #551 (line in Coconut source)
    "BlockedIndefinitelyOnSTM",  #552 (line in Coconut source)
    "Deadlock",  #553 (line in Coconut source)
    "SomeAsyncException",  #554 (line in Coconut source)
    "AsyncException",  #555 (line in Coconut source)
    "ThreadKilled",  #556 (line in Coconut source)
    "toException",  #557 (line in Coconut source)
    "fromException",  #558 (line in Coconut source)
    "asyncExceptionToException",  #559 (line in Coconut source)
    "asyncExceptionFromException",  #560 (line in Coconut source)
    "displayException",  #561 (line in Coconut source)
    "Handler",  #562 (line in Coconut source)
    "catches",  #563 (line in Coconut source)
    "ErrorCall",  #564 (line in Coconut source)
    "NonTermination",  #565 (line in Coconut source)
    "FixIOException",  #566 (line in Coconut source)
    "Overflow",  #567 (line in Coconut source)
    "Underflow",  #568 (line in Coconut source)
    "LossOfPrecision",  #569 (line in Coconut source)
    "DivideByZero",  #570 (line in Coconut source)
    "Denormal",  #571 (line in Coconut source)
    "RatioZeroDenominator",  #572 (line in Coconut source)
    "IOError",  #573 (line in Coconut source)
    "ioError",  #574 (line in Coconut source)
    "userError",  #575 (line in Coconut source)
    "throw",  #576 (line in Coconut source)
    "throwIO",  #577 (line in Coconut source)
    "evaluate",  #578 (line in Coconut source)
    "mapException",  #579 (line in Coconut source)
    "catch",  #580 (line in Coconut source)
    "handle",  #581 (line in Coconut source)
    "catchJust",  #582 (line in Coconut source)
    "handleJust",  #583 (line in Coconut source)
    "try_",  #584 (line in Coconut source)
    "tryJust",  #585 (line in Coconut source)
    "bracket",  #586 (line in Coconut source)
    "bracket_",  #587 (line in Coconut source)
    "bracketOnError",  #588 (line in Coconut source)
    "finally_",  #589 (line in Coconut source)
    "onException",  #590 (line in Coconut source)
    "MaskingState",  #591 (line in Coconut source)
    "Unmasked",  #592 (line in Coconut source)
    "MaskedInterruptible",  #593 (line in Coconut source)
    "MaskedUninterruptible",  #594 (line in Coconut source)
    "mask",  #595 (line in Coconut source)
    "mask_",  #596 (line in Coconut source)
    "uninterruptibleMask",  #597 (line in Coconut source)
    "uninterruptibleMask_",  #598 (line in Coconut source)
    "getMaskingState",  #599 (line in Coconut source)
    "interruptible",  #600 (line in Coconut source)
    "allowInterrupt",  #601 (line in Coconut source)
    "throwTo",  #602 (line in Coconut source)
    "assert_"]  #603 (line in Coconut source)
