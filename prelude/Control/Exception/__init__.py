#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x97bfe1b2

# Compiled with Coconut version 3.4.0-post_dev138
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
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
from prelude.base.types import Nothing  #31 (line in Coconut source)
from prelude.base.types import nothing  #31 (line in Coconut source)
from prelude.base.io import IO  #44 (line in Coconut source)
from prelude.base.io import asIO  #44 (line in Coconut source)
from prelude.base.io import unIO  #44 (line in Coconut source)
from prelude.base.io import IOError  #44 (line in Coconut source)
from prelude.base.io import ioError  #44 (line in Coconut source)
from prelude.base.io import userError  #44 (line in Coconut source)
from prelude.base.classes import Monadic  #45 (line in Coconut source)
from prelude.base.classes import fmap  #45 (line in Coconut source)
from prelude.base.classes import bind  #45 (line in Coconut source)
from prelude.base.classes import seqM  #45 (line in Coconut source)
from prelude.base.classes import pure  #45 (line in Coconut source)
from prelude.base.masking import MaskingState  #46 (line in Coconut source)
from prelude.base.masking import Unmasked  #46 (line in Coconut source)
from prelude.base.masking import MaskedInterruptible  #46 (line in Coconut source)
from prelude.base.masking import MaskedUninterruptible  #46 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #46 (line in Coconut source)
from prelude.base.masking import _masked  #46 (line in Coconut source)
from prelude.base.masking import _masking_state  #46 (line in Coconut source)
from prelude.base.masking import _stronger  #46 (line in Coconut source)
from prelude.base.masking import _with_mask  #46 (line in Coconut source)
from prelude.base.masking import _run_forked  #46 (line in Coconut source)
from prelude.base.masking import _throw_to  #46 (line in Coconut source)


SomeException = Exception  #61 (line in Coconut source)
IOException = OSError  #62 (line in Coconut source)
ArithException = ArithmeticError  #63 (line in Coconut source)
Overflow = OverflowError  #64 (line in Coconut source)
DivideByZero = ZeroDivisionError  #65 (line in Coconut source)
ArrayException = IndexError  #66 (line in Coconut source)
AssertionFailed = AssertionError  #67 (line in Coconut source)
StackOverflow = RecursionError  #68 (line in Coconut source)
HeapOverflow = MemoryError  #69 (line in Coconut source)
UserInterrupt = KeyboardInterrupt  #70 (line in Coconut source)

#: -- a match statement or a pattern-matching function that no case matched
PatternMatchFail = MatchError  #73 (line in Coconut source)
#: -- a class method that has no definition
NoMethodError = NotImplementedError  #75 (line in Coconut source)
#: -- a constructor called without all of its fields
RecConError = TypeError  #77 (line in Coconut source)
#: -- a field that the constructor doesn't have
RecSelError = AttributeError  #79 (line in Coconut source)
TypeError = RecConError  #80 (line in Coconut source)


class Underflow(ArithmeticError):  #83 (line in Coconut source)
    """
    The ArithException raised by arithmetic that goes below a type's range
    (as when a Natural would go negative).
    """  #87 (line in Coconut source)
    def __str__(self) -> str:  #88 (line in Coconut source)
        return "arithmetic underflow"  #88 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #88 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #88 (line in Coconut source)

class LossOfPrecision(ArithmeticError):  #91 (line in Coconut source)
    """An ArithException: loss of precision."""  #92 (line in Coconut source)
    def __str__(self) -> str:  #93 (line in Coconut source)
        return "loss of precision"  #93 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #93 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #93 (line in Coconut source)

class Denormal(ArithmeticError):  #96 (line in Coconut source)
    """An ArithException: a denormalized number."""  #97 (line in Coconut source)
    def __str__(self) -> str:  #98 (line in Coconut source)
        return "denormal"  #98 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #98 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #98 (line in Coconut source)

class RatioZeroDenominator(ZeroDivisionError):  #101 (line in Coconut source)
    """An ArithException: a Ratio with a zero denominator."""  #102 (line in Coconut source)
    def __str__(self) -> str:  #103 (line in Coconut source)
        return "Ratio has zero denominator"  #103 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #103 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

class NestedAtomically(Exception):  #106 (line in Coconut source)
    """The exception raised by running atomically inside a transaction (as with unsafePerformIO)."""  #107 (line in Coconut source)
    def __str__(self) -> str:  #108 (line in Coconut source)
        return "Control.Concurrent.STM.atomically was nested"  #108 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #108 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #108 (line in Coconut source)

class BlockedIndefinitelyOnMVar(Exception):  #111 (line in Coconut source)
    """The exception raised by waiting for an MVar that no thread can fill or empty any more."""  #112 (line in Coconut source)
    def __str__(self) -> str:  #113 (line in Coconut source)
        return "thread blocked indefinitely in an MVar operation"  #113 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #113 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #113 (line in Coconut source)

class BlockedIndefinitelyOnSTM(Exception):  #116 (line in Coconut source)
    """The exception raised by retrying a transaction when no thread can change its TVars any more."""  #117 (line in Coconut source)
    def __str__(self) -> str:  #118 (line in Coconut source)
        return "thread blocked indefinitely in an STM transaction"  #118 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #118 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #118 (line in Coconut source)

class Deadlock(Exception):  #121 (line in Coconut source)
    """An exception for deadlocks (GHC's runtime, and this one, raise BlockedIndefinitelyOnMVar or -STM)."""  #122 (line in Coconut source)
    def __str__(self) -> str:  #123 (line in Coconut source)
        return "<<deadlock>>"  #123 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #123 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #123 (line in Coconut source)

class SomeAsyncException(BaseException):  #126 (line in Coconut source)
    """
    data SomeAsyncException = forall e. Exception e => SomeAsyncException e
    -- the superclass of the exceptions that are thrown to other threads
    """  #130 (line in Coconut source)


class AsyncException(SomeAsyncException):  #133 (line in Coconut source)
    """
    data AsyncException = StackOverflow | HeapOverflow | ThreadKilled | UserInterrupt
    -- StackOverflow, HeapOverflow, and UserInterrupt are Python's
    --  RecursionError, MemoryError, and KeyboardInterrupt
    """  #138 (line in Coconut source)


class ThreadKilled(AsyncException):  #141 (line in Coconut source)
    """The exception killThread throws to a thread."""  #142 (line in Coconut source)
    def __str__(self) -> str:  #143 (line in Coconut source)
        return "thread killed"  #143 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #143 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #143 (line in Coconut source)

_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", bound='BaseException', infer_variance=True)  #146 (line in Coconut source)

def toException(exc: _coconut_typevar_E_0) -> _coconut_typevar_E_0:  #146 (line in Coconut source)
    """
    toException :: Exception e => e -> SomeException
    -- the identity, since SomeException is a superclass here
    """  #150 (line in Coconut source)
    return exc  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toException)  #146 (line in Coconut source)


asyncExceptionToException = toException  #154 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", bound='BaseException', infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def fromException(  #157 (line in Coconut source)
    exc_type: T.Type[_coconut_typevar_E_1],  #158 (line in Coconut source)
    exc: BaseException  #159 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_E_1]:  #160 (line in Coconut source)
    """
    fromException :: Exception e => SomeException -> Maybe e
    -- Just(exc) if it's an exc_type (like cast(tp, x), this takes the type
    --  that Haskell would infer)
    """  #165 (line in Coconut source)
    if (isinstance)(exc, exc_type):  #166 (line in Coconut source)
        return _coconut_tail_call_of(Just)(exc)  #166 (line in Coconut source)
    return nothing  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromException)  #157 (line in Coconut source)


asyncExceptionFromException = fromException  #169 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def displayException(exc: BaseException) -> str:  #172 (line in Coconut source)
    """
    displayException :: Exception e => e -> String
    -- a human-readable message (a __displayException__ method overrides it)
    """  #176 (line in Coconut source)
    if (defines)(exc, "__displayException__"):  # type: ignore  #177 (line in Coconut source)
        return _coconut_tail_call_of(method(exc, "__displayException__"))()  # type: ignore  #177 (line in Coconut source)
    return str(exc) or type(exc).__name__  # type: ignore  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(displayException)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _handled_type(handler: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #180 (line in Coconut source)
    """The exception type(s) a handler catches, from its first parameter's annotation."""  #181 (line in Coconut source)
    # (masked, since evaluating annotations catches whatever goes wrong, and an
    #  exception from another thread would be lost in there)
    return _coconut_tail_call_of(_masked)(lambda: _annotated_type(handler))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handled_type)  #180 (line in Coconut source)


def _annotated_type(handler: _coconut.typing.Callable[..., T.Any]) -> T.Any:  #187 (line in Coconut source)
    try:  #188 (line in Coconut source)
        params = (tuple)(_inspect.signature(handler).parameters)  #189 (line in Coconut source)
        hints = T.get_type_hints(_function_of(handler))  #190 (line in Coconut source)
    except Exception:  #191 (line in Coconut source)
        return Exception  #192 (line in Coconut source)
    if not params or params[0] not in hints:  #193 (line in Coconut source)
        return Exception  #194 (line in Coconut source)
    ann = unalias(hints[params[0]])  #195 (line in Coconut source)
    args = T.get_args(ann)  #196 (line in Coconut source)
    return (  #197 (line in Coconut source)
        args  #198 (line in Coconut source)
        if args  #199 (line in Coconut source)
        and all(((_coconut.isinstance)(a, type) and (_coconut.issubclass)(a, BaseException) for a in args))  #200 (line in Coconut source)
        else ann)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_annotated_type)  #187 (line in Coconut source)


if TYPE_CHECKING:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def _function_of(func: T.Any) -> T.Any:  #205 (line in Coconut source)
        """What a partial application, as in f$(x), applies."""  #205 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_partial, _coconut.typing.cast(_partial, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #208 (line in Coconut source)
        if _coconut.is_instance(func, _coconut_case_instance_0):  #208 (line in Coconut source)
            _coconut_case_func_0 = func  #208 (line in Coconut source)
            return _function_of(_coconut_case_func_0.func)  #208 (line in Coconut source)
        return func  #209 (line in Coconut source)


else:  #205 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    @_coconut_match_params('0 func', {"func": 'T.Any', "return": 'T.Any'})  #205 (line in Coconut source)
    def _function_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)
        """What a partial application, as in f$(x), applies."""  #205 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #205 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #205 (line in Coconut source)
        while True:  #205 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #205 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #205 (line in Coconut source)
            if not _coconut_match_check_0:  #208 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #208 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, _partial):  #208 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_0  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_0 = True  #208 (line in Coconut source)
                if _coconut_match_check_0:  #208 (line in Coconut source)
                    func = _coconut_match_set_name_func  #208 (line in Coconut source)

                    try:  #208 (line in Coconut source)
                        _coconut_tre_check_0 = _function_of is _coconut_recursive_func_0  #208 (line in Coconut source)
                    except _coconut.NameError:  #208 (line in Coconut source)
                        _coconut_tre_check_0 = False  #208 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #208 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(func.func)  #208 (line in Coconut source)
                        continue  #208 (line in Coconut source)
                    else:  #208 (line in Coconut source)
                        return _coconut_tail_call_of(_function_of)(func.func)  #208 (line in Coconut source)


            if not _coconut_match_check_0:  #209 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #209 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_1  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_0 = True  #209 (line in Coconut source)
                if _coconut_match_check_0:  #209 (line in Coconut source)
                    func = _coconut_match_set_name_func  #209 (line in Coconut source)

                    return func  #209 (line in Coconut source)



            if _coconut_match_check_0 is False:  #205 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _function_of', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)
            return None  #205 (line in Coconut source)

    _coconut_recursive_func_0 = _function_of  #205 (line in Coconut source)



def throw(exc: BaseException) -> T.Any:  #212 (line in Coconut source)
    """
    throw :: Exception e => e -> a
    """  #215 (line in Coconut source)
    raise exc  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throw)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def throwIO(exc: BaseException) -> IO[T.Any]:  #219 (line in Coconut source)
    """
    throwIO :: Exception e => e -> IO a
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(throw, exc))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIO)  #219 (line in Coconut source)


if TYPE_CHECKING:  #226 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #226 (line in Coconut source)
    @_coconut.typing.overload  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def evaluate(x: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #226 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #226 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #226 (line in Coconut source)
    @_coconut.typing.overload  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def evaluate(x: _coconut_typevar_A_0) -> IO[_coconut_typevar_A_0]:  #226 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #226 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def evaluate(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #226 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #226 (line in Coconut source)
else:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    @_coconut_match_params('0 x')  #226 (line in Coconut source)
    def evaluate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
        """
    evaluate :: a -> IO a
    -- since Python is strict, x is already evaluated; if x is a
    --  zero-argument function, evaluate calls it when the action is run
    """  #226 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #226 (line in Coconut source)
        if not _coconut_match_check_1:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #234 (line in Coconut source)
                if (callable)(_coconut_match_temp_2):  #234 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #234 (line in Coconut source)
                    if not _coconut_match_kwargs:  #234 (line in Coconut source)
                        _coconut_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_match_check_1:  #234 (line in Coconut source)
                x = _coconut_match_set_name_x  #234 (line in Coconut source)

                return _coconut_tail_call_of(IO)(x)  #234 (line in Coconut source)

        if not _coconut_match_check_1:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #235 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #235 (line in Coconut source)
                if not _coconut_match_kwargs:  #235 (line in Coconut source)
                    _coconut_match_check_1 = True  #235 (line in Coconut source)
            if _coconut_match_check_1:  #235 (line in Coconut source)
                x = _coconut_match_set_name_x  #235 (line in Coconut source)

                return _coconut_tail_call_of(IO)(const(x))  #235 (line in Coconut source)



        if _coconut_match_check_1 is False:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def evaluate[A]', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def _recovering(action: _coconut.typing.Callable[[], _coconut_typevar_A_1], handle: _coconut.typing.Callable[[BaseException], _coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #238 (line in Coconut source)
    """
    What action gives, or handle, given an exception that it raised (any one,
    so that handlers of KeyboardInterrupt or ThreadKilled work). As in GHC,
    that's masked, so nothing comes between the exception and its handler, or
    ends that early unless it waits. (Something else that has been thrown to
    this thread meanwhile is raised after that.)
    """  #245 (line in Coconut source)
    try:  #246 (line in Coconut source)
        return action()  #247 (line in Coconut source)
    except BaseException as err:  #248 (line in Coconut source)
        exc = err  #249 (line in Coconut source)
    return _coconut_tail_call_of(_masked)(lambda: handle(exc))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_recovering)  #238 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def _catching(io: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #253 (line in Coconut source)
    return _coconut_tail_call_of(_recovering)(lambda: unIO(io), lambda exc: _handling(handler, exc))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catching)  #253 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def _handling(handler: _coconut.typing.Callable[[T.Any], T.Any], exc: BaseException) -> T.Any:  #257 (line in Coconut source)
    if not (isinstance)(exc, _handled_type(handler)):  #258 (line in Coconut source)
        raise exc  #259 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(handler(exc))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handling)  #257 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #263 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def catch(action: IO[_coconut_typevar_A_2], handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_0]]) -> IO[_coconut.Union[_coconut_typevar_A_2, _coconut_typevar_B_0]]:  #263 (line in Coconut source)
    """
    catch :: Exception e => IO a -> (e -> IO a) -> IO a
    -- catches the exception type that handler's parameter is annotated with
    --  (any Exception if it isn't). As in GHC, handler runs masked, so go on
    --  with something long after the catch, not in it, or use try_
    """  #269 (line in Coconut source)
    # (checked now, since the action of await m `catch` f, which is (await m) `catch` f, isn't one)
    return _coconut_tail_call_of(IO)(_coconut_partial(_catching, asIO(action), handler))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catch)  #263 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #274 (line in Coconut source)
if TYPE_CHECKING:  #274 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.typing.Tuple['_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_3]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3]):  #274 (line in Coconut source)
        __match_args__ = ('handler',)  #274 (line in Coconut source)
        def __new__(cls, handler: '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_3]]'):  #274 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #274 (line in Coconut source)
        @_coconut.property  #274 (line in Coconut source)
        def handler(self) -> '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_3]]':  #274 (line in Coconut source)
            raise _coconut.NotImplementedError()  #274 (line in Coconut source)
else:  #274 (line in Coconut source)
    class _coconut_data_fields_Handler(_coconut.NamedTuple("Handler", [("handler", '_coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_3]]')]), _coconut.typing.Generic[_coconut_typevar_A_3]):  #274 (line in Coconut source)
        __slots__ = ()  #274 (line in Coconut source)
class Handler(_coconut_data_fields_Handler[_coconut_typevar_A_3], _coconut.typing.Generic[_coconut_typevar_A_3]):  #274 (line in Coconut source)
    """
    data Handler a = forall e. Exception e => Handler (e -> IO a)
    -- the exception type comes from the annotation on handler's parameter,
    --  as with catch
    """  #279 (line in Coconut source)


    __slots__ = ()  #274 (line in Coconut source)
    _coconut_is_data = True  #274 (line in Coconut source)
    __match_args__ = ('handler',)  #274 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #274 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #274 (line in Coconut source)
    def __eq__(self, other):  #274 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #274 (line in Coconut source)
    def __hash__(self):  #274 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #274 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        handler: _coconut.typing.Callable[[T.Any], Monadic[_coconut_typevar_A_3]]  #274 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #274 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #274 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #274 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #274 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #274 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #274 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #274 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #274 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #282 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def catches(action: IO[_coconut_typevar_A_4], handlers: _coconut.typing.Iterable[Handler[_coconut_typevar_B_1]]) -> IO[_coconut.Union[_coconut_typevar_A_4, _coconut_typevar_B_1]]:  #282 (line in Coconut source)
    """
    catches :: IO a -> [Handler a] -> IO a
    -- handles an exception with the first handler that catches its type
    """  #286 (line in Coconut source)
    hs = tuple(handlers)  #287 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_lambda_partial(_catch_just, lambda e: _first_handler(hs, e), asIO(action), lambda h: h()))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catches)  #282 (line in Coconut source)


def _first_handler(handlers: T.Tuple[Handler, ...], exc: BaseException) -> Maybe[T.Any]:  #291 (line in Coconut source)
    """The first handler for exc's type, given exc."""  #292 (line in Coconut source)
    return next((  #293 (line in Coconut source)
            Just(_coconut_partial(h.handler, exc))  #295 (line in Coconut source)
            for h in handlers  #296 (line in Coconut source)
            if (isinstance)(exc, _handled_type(h.handler))),  #297 (line in Coconut source)
        nothing)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_handler)  #291 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", bound='BaseException', infer_variance=True)  #303 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #308 (line in Coconut source)
def mapException(func: _coconut.typing.Callable[[_coconut_typevar_E_2], BaseException], thunk: _coconut.typing.Callable[[], _coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #303 (line in Coconut source)
    """
    mapException :: (Exception e1, Exception e2) => (e1 -> e2) -> a -> a
    -- the value of thunk() (Haskell's a is lazy), with func applied to any
    --  exception that it raises of the type func's parameter is annotated with
    """  #308 (line in Coconut source)
    result = safe_call(thunk)  #309 (line in Coconut source)
    if (isinstance)(result.error, _handled_type(func)):  #310 (line in Coconut source)
        raise func(T.cast(_coconut_typevar_E_2, result.error)) from result.error  #311 (line in Coconut source)
    return _coconut_tail_call_of(result.unwrap)()  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapException)  #303 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #315 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #318 (line in Coconut source)
def handle(handler: _coconut.typing.Callable[[T.Any], IO[_coconut_typevar_B_2]], action: IO[_coconut_typevar_A_6]) -> IO[_coconut.Union[_coconut_typevar_A_6, _coconut_typevar_B_2]]:  #315 (line in Coconut source)
    """
    handle :: Exception e => (e -> IO a) -> IO a -> IO a
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(catch)(action, handler)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def _catch_just(pred: _coconut.typing.Callable[[T.Any], T.Any], action: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #322 (line in Coconut source)
    return _coconut_tail_call_of(_recovering)(lambda: unIO(action), lambda exc: _handling_just(pred(exc), handler, exc))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catch_just)  #322 (line in Coconut source)


if TYPE_CHECKING:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    def _handling_just(found: Maybe[T.Any], handler: _coconut.typing.Callable[[T.Any], T.Any], exc: BaseException) -> T.Any:  #326 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #326 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #326 (line in Coconut source)
                pass  #326 (line in Coconut source)
            else:  #326 (line in Coconut source)
                _coconut.match_must_be_total(found)  #326 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #329 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #328 (line in Coconut source)
            b = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #328 (line in Coconut source)
            return unIO(handler(b))  #328 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #329 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_1):  #329 (line in Coconut source)
            raise exc  #330 (line in Coconut source)


        raise _coconut.NotImplementedError  #326 (line in Coconut source)
else:  #326 (line in Coconut source)
    @_coconut_tco  #326 (line in Coconut source)
    @_coconut_match_params('1 found, handler, exc', {"found": 'Maybe[T.Any]', "handler": '_coconut.typing.Callable[[T.Any], T.Any]', "exc": 'BaseException', "return": 'T.Any'})  #326 (line in Coconut source)
    def _handling_just(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #326 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
        if not _coconut_match_check_2:  #328 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("handler" not in _coconut_match_kwargs):  #328 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #328 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_args[1]  #328 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #328 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #328 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_5[0]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_2 = True  #328 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #328 (line in Coconut source)
                        _coconut_match_check_2 = None  #328 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #328 (line in Coconut source)
            if _coconut_match_check_2:  #328 (line in Coconut source)
                b = _coconut_match_set_name_b  #328 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #328 (line in Coconut source)

                return _coconut_tail_call_of(unIO)(handler(b))  #328 (line in Coconut source)

        if not _coconut_match_check_2:  #329 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("exc" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #329 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("exc")  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #329 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #329 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_7  #329 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_2 = True  #329 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #329 (line in Coconut source)
                        _coconut_match_check_2 = None  #329 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #329 (line in Coconut source)
            if _coconut_match_check_2:  #329 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #329 (line in Coconut source)

                raise exc  #330 (line in Coconut source)



        if not _coconut_match_check_2:  #326 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handling_just', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #326 (line in Coconut source)




_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #333 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #342 (line in Coconut source)
def catchJust(  #333 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_3]],  #334 (line in Coconut source)
    action: IO[_coconut_typevar_A_7],  #335 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_B_3], IO[_coconut_typevar_A_7]]  #336 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_7]:  #337 (line in Coconut source)
    """
    catchJust :: Exception e => (e -> Maybe b) -> IO a -> (b -> IO a) -> IO a
    -- pred sees every exception, AsyncExceptions included, and lets one
    --  through by returning Nothing
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_catch_just, pred, action, handler))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchJust)  #333 (line in Coconut source)


_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #346 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def handleJust(  #346 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_4]],  #347 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_B_4], IO[_coconut_typevar_A_8]],  #348 (line in Coconut source)
    action: IO[_coconut_typevar_A_8]  #349 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_8]:  #350 (line in Coconut source)
    """
    handleJust :: Exception e => (e -> Maybe b) -> (b -> IO a) -> IO a -> IO a
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(catchJust)(pred, action, handler)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleJust)  #346 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def _trying(action: T.Any, exc_type: T.Any) -> Either[T.Any, T.Any]:  #357 (line in Coconut source)
    return _coconut_tail_call_of(_recovering)(lambda: Right(unIO(action)), lambda exc: _left(exc_type, exc))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trying)  #357 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def _left(exc_type: T.Any, exc: BaseException) -> Either[T.Any, T.Any]:  #361 (line in Coconut source)
    if not (isinstance)(exc, exc_type):  #362 (line in Coconut source)
        raise exc  #363 (line in Coconut source)
    return _coconut_tail_call_of(Left)(exc)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_left)  #361 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #367 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def try_(action: IO[_coconut_typevar_A_9], exc_type: T.Any=Exception) -> IO[Either[T.Any, _coconut_typevar_A_9]]:  #367 (line in Coconut source)
    """
    try :: Exception e => IO a -> IO (Either e a)
    -- catches exceptions of type exc_type (by default, any Exception); this
    --  is like Coconut's safe_call, with the Expected it returns as an
    --  Either, except that exc_type can be a BaseException
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_trying, action, exc_type))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(try_)  #367 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #377 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #380 (line in Coconut source)
def tryJust(pred: _coconut.typing.Callable[[T.Any], Maybe[_coconut_typevar_B_5]], action: IO[_coconut_typevar_A_10]) -> IO[Either[_coconut_typevar_B_5, _coconut_typevar_A_10]]:  #377 (line in Coconut source)
    """
    tryJust :: Exception e => (e -> Maybe b) -> IO a -> IO (Either b a)
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_lambda_partial(_catch_just, lambda e: fmap(Left, pred(e)), fmap(Right, action), IO.__pure__))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryJust)  #377 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def _calling(  #384 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #385 (line in Coconut source)
    *args: T.Any,  #386 (line in Coconut source)
    throw: _coconut.typing.Callable[[BaseException], T.Any]=throwIO  #387 (line in Coconut source)
    ) -> T.Any:  #388 (line in Coconut source)
    """
    func(*args), or, if that raises an exception itself, rather than in the
    action that it returns, an action that does. In Haskell, that's how it is
    by itself, because func(x) is only worked out when it's run.
    """  #393 (line in Coconut source)
    try:  #394 (line in Coconut source)
        return func(*args)  #395 (line in Coconut source)
    except BaseException as err:  #396 (line in Coconut source)
        return _coconut_tail_call_of(throw)(err)  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_calling)  #384 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #400 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #400 (line in Coconut source)

@_coconut_tco  #406 (line in Coconut source)
def bracket(acquire: IO[_coconut_typevar_A_11], release: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[T.Any]], use: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[_coconut_typevar_C_0]]) -> IO[_coconut_typevar_C_0]:  #400 (line in Coconut source)
    """
    bracket :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- e.g. bracket(openFile(path, ReadMode()), hClose, hGetContents); as in
    --  base, acquire and release run masked, so an exception thrown to the
    --  thread can't come between acquiring the resource and releasing it
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore:  #407 (line in Coconut source)
        ((bind)(acquire, (lambda resource:  #408 (line in Coconut source)
            (bind)(  #410 (line in Coconut source)
            onException(restore(_calling(use, resource)), release(resource)),  #409 (line in Coconut source)
            (lambda result: (seqM)(release(resource), pure(result))))))))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #400 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #415 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def bracket_(before: IO[T.Any], after: IO[T.Any], action: IO[_coconut_typevar_C_1]) -> IO[_coconut_typevar_C_1]:  #415 (line in Coconut source)
    """
    bracket_ :: IO a -> IO b -> IO c -> IO c
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(before, lambda _: after, lambda _: action)  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket_)  #415 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #422 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #422 (line in Coconut source)

@_coconut_tco  #430 (line in Coconut source)
def bracketOnError(  #422 (line in Coconut source)
    acquire: IO[_coconut_typevar_A_12],  #423 (line in Coconut source)
    release: _coconut.typing.Callable[[_coconut_typevar_A_12], IO[T.Any]],  #424 (line in Coconut source)
    use: _coconut.typing.Callable[[_coconut_typevar_A_12], IO[_coconut_typevar_C_2]]  #425 (line in Coconut source)
    ) -> IO[_coconut_typevar_C_2]:  #426 (line in Coconut source)
    """
    bracketOnError :: IO a -> (a -> IO b) -> (a -> IO c) -> IO c
    -- like bracket, but only runs release if use raises an exception
    """  #430 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #431 (line in Coconut source)
        lambda restore: (bind)(acquire,  #432 (line in Coconut source)
            (lambda resource: onException(restore(_calling(use, resource)), release(resource)))))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketOnError)  #422 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #438 (line in Coconut source)

@_coconut_tco  #441 (line in Coconut source)
def finally_(action: IO[_coconut_typevar_A_13], finalizer: IO[T.Any]) -> IO[_coconut_typevar_A_13]:  #438 (line in Coconut source)
    """
    finally :: IO a -> IO b -> IO a
    """  #441 (line in Coconut source)
    io = asIO(action)  #442 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #443 (line in Coconut source)
        lambda restore: (bind)(onException(restore(io), finalizer),  #444 (line in Coconut source)
            (lambda result: (seqM)(finalizer, pure(result)))))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finally_)  #438 (line in Coconut source)


def _on_exception(io: T.Any, handler: T.Any) -> T.Any:  #450 (line in Coconut source)
    try:  #451 (line in Coconut source)
        return unIO(io)  #452 (line in Coconut source)
    except BaseException:  #453 (line in Coconut source)
        unIO(handler)  #454 (line in Coconut source)
        raise  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_exception)  #450 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #458 (line in Coconut source)

@_coconut_tco  #462 (line in Coconut source)
def onException(action: IO[_coconut_typevar_A_14], handler: IO[T.Any]) -> IO[_coconut_typevar_A_14]:  #458 (line in Coconut source)
    """
    onException :: IO a -> IO b -> IO a
    -- runs handler and re-raises if action raises an exception
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_on_exception, asIO(action), handler))  #463 (line in Coconut source)


# Asynchronous exceptions and masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onException)  #458 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def _running_with_mask(state: MaskingState, action: T.Any) -> T.Any:  #469 (line in Coconut source)
    return _coconut_tail_call_of(_with_mask)(state, lambda: unIO(action))  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running_with_mask)  #469 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def _masking(state: MaskingState, body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO]) -> T.Any:  #473 (line in Coconut source)
    old = _masking_state()  #474 (line in Coconut source)
    return _coconut_tail_call_of(_with_mask)(  #475 (line in Coconut source)
        _stronger(old, state),  #476 (line in Coconut source)
        lambda: unIO(body(lambda action: IO(_coconut_partial(_running_with_mask, old, action)))))  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masking)  #473 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #481 (line in Coconut source)

@_coconut_tco  #486 (line in Coconut source)
def mask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_15]]) -> IO[_coconut_typevar_A_15]:  #481 (line in Coconut source)
    """
    mask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- runs body with asynchronous exceptions deferred; body gets a restore
    --  function that runs an action with the masking state from outside
    """  #486 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_masking, MaskedInterruptible(), body))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask)  #481 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #490 (line in Coconut source)

@_coconut_tco  #493 (line in Coconut source)
def mask_(action: IO[_coconut_typevar_A_16]) -> IO[_coconut_typevar_A_16]:  #490 (line in Coconut source)
    """
    mask_ :: IO a -> IO a
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda _: action)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mask_)  #490 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #497 (line in Coconut source)

@_coconut_tco  #501 (line in Coconut source)
def uninterruptibleMask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[_coconut_typevar_A_17]]) -> IO[_coconut_typevar_A_17]:  #497 (line in Coconut source)
    """
    uninterruptibleMask :: ((forall a. IO a -> IO a) -> IO b) -> IO b
    -- like mask, but even waiting for an MVar can't be interrupted
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_masking, MaskedUninterruptible(), body))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask)  #497 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #505 (line in Coconut source)

@_coconut_tco  #508 (line in Coconut source)
def uninterruptibleMask_(action: IO[_coconut_typevar_A_18]) -> IO[_coconut_typevar_A_18]:  #505 (line in Coconut source)
    """
    uninterruptibleMask_ :: IO a -> IO a
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(uninterruptibleMask)(lambda _: action)  #509 (line in Coconut source)


#: getMaskingState :: IO MaskingState
if not TYPE_CHECKING: _coconut_lazy_annotate_def(uninterruptibleMask_)  #505 (line in Coconut source)


getMaskingState: IO[MaskingState] = IO(_masking_state)  #513 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #513 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def _interruptible(action: T.Any) -> T.Any:  #516 (line in Coconut source)
    if (isinstance)(_masking_state(), MaskedInterruptible):  #518 (line in Coconut source)
        return _coconut_tail_call_of(_with_mask)(Unmasked(), lambda: unIO(action))  #517 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(action)  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interruptible)  #516 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #523 (line in Coconut source)

@_coconut_tco  #527 (line in Coconut source)
def interruptible(action: IO[_coconut_typevar_A_19]) -> IO[_coconut_typevar_A_19]:  #523 (line in Coconut source)
    """
    interruptible :: IO a -> IO a
    -- runs action unmasked if the thread is masked interruptibly
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_interruptible, action))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interruptible)  #523 (line in Coconut source)


def _allow_interrupt() -> Unit:  #531 (line in Coconut source)
    return _interruptible_point() or ()  #531 (line in Coconut source)


#: allowInterrupt :: IO ()
#: -- raises an exception that's been thrown to the thread, if there is one,
#: --  even inside mask
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allow_interrupt)  #531 (line in Coconut source)


allowInterrupt: IO[Unit] = IO(_allow_interrupt)  #537 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #537 (line in Coconut source)


def _run_thread(state: MaskingState, action: T.Any) -> None:  #540 (line in Coconut source)
    """
    Runs a forked thread's action with the given masking state (as in GHC,
    being killed or blocked indefinitely ends it quietly).
    """  #544 (line in Coconut source)
    try:  #545 (line in Coconut source)
        _run_forked(state, lambda: unIO(action))  #546 (line in Coconut source)
    except (ThreadKilled, BlockedIndefinitelyOnMVar, BlockedIndefinitelyOnSTM):  #547 (line in Coconut source)
        pass  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_thread)  #540 (line in Coconut source)


def _throw_to_thread(thread: T.Any, exc: BaseException) -> Unit:  #551 (line in Coconut source)
    return _throw_to(thread.thread if (hasattr)(thread, "thread") else thread, exc) or ()  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throw_to_thread)  #551 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def throwTo(thread: T.Any, exc: BaseException) -> IO[Unit]:  #555 (line in Coconut source)
    """
    throwTo :: Exception e => ThreadId -> e -> IO ()
    -- raises exc in thread (a Control.Concurrent ThreadId or a
    --  threading.Thread), at once if it's unmasked and when it unmasks if
    --  it's masked (if several exceptions are thrown to a masked thread, it
    --  gets the first); throwing to the current thread raises exc directly,
    --  and throwing to a thread that has finished does nothing
    """  #563 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_throw_to_thread, thread, exc))  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwTo)  #555 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #567 (line in Coconut source)

def assert_(cond: bool, x: _coconut_typevar_A_20) -> _coconut_typevar_A_20:  #567 (line in Coconut source)
    """
    assert :: Bool -> a -> a
    """  #570 (line in Coconut source)
    if not cond:  #571 (line in Coconut source)
        raise AssertionError("Assertion failed")  #572 (line in Coconut source)
    return x  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assert_)  #567 (line in Coconut source)


__all__ = [  #576 (line in Coconut source)
    "SomeException",  #577 (line in Coconut source)
    "IOException",  #578 (line in Coconut source)
    "ArithException",  #579 (line in Coconut source)
    "ArrayException",  #580 (line in Coconut source)
    "AssertionFailed",  #581 (line in Coconut source)
    "StackOverflow",  #582 (line in Coconut source)
    "HeapOverflow",  #583 (line in Coconut source)
    "UserInterrupt",  #584 (line in Coconut source)
    "PatternMatchFail",  #585 (line in Coconut source)
    "NoMethodError",  #586 (line in Coconut source)
    "RecConError",  #587 (line in Coconut source)
    "RecSelError",  #588 (line in Coconut source)
    "TypeError",  #589 (line in Coconut source)
    "NestedAtomically",  #590 (line in Coconut source)
    "BlockedIndefinitelyOnMVar",  #591 (line in Coconut source)
    "BlockedIndefinitelyOnSTM",  #592 (line in Coconut source)
    "Deadlock",  #593 (line in Coconut source)
    "SomeAsyncException",  #594 (line in Coconut source)
    "AsyncException",  #595 (line in Coconut source)
    "ThreadKilled",  #596 (line in Coconut source)
    "toException",  #597 (line in Coconut source)
    "fromException",  #598 (line in Coconut source)
    "asyncExceptionToException",  #599 (line in Coconut source)
    "asyncExceptionFromException",  #600 (line in Coconut source)
    "displayException",  #601 (line in Coconut source)
    "Handler",  #602 (line in Coconut source)
    "catches",  #603 (line in Coconut source)
    "ErrorCall",  #604 (line in Coconut source)
    "NonTermination",  #605 (line in Coconut source)
    "FixIOException",  #606 (line in Coconut source)
    "Overflow",  #607 (line in Coconut source)
    "Underflow",  #608 (line in Coconut source)
    "LossOfPrecision",  #609 (line in Coconut source)
    "DivideByZero",  #610 (line in Coconut source)
    "Denormal",  #611 (line in Coconut source)
    "RatioZeroDenominator",  #612 (line in Coconut source)
    "IOError",  #613 (line in Coconut source)
    "ioError",  #614 (line in Coconut source)
    "userError",  #615 (line in Coconut source)
    "throw",  #616 (line in Coconut source)
    "throwIO",  #617 (line in Coconut source)
    "evaluate",  #618 (line in Coconut source)
    "mapException",  #619 (line in Coconut source)
    "catch",  #620 (line in Coconut source)
    "handle",  #621 (line in Coconut source)
    "catchJust",  #622 (line in Coconut source)
    "handleJust",  #623 (line in Coconut source)
    "try_",  #624 (line in Coconut source)
    "tryJust",  #625 (line in Coconut source)
    "bracket",  #626 (line in Coconut source)
    "bracket_",  #627 (line in Coconut source)
    "bracketOnError",  #628 (line in Coconut source)
    "finally_",  #629 (line in Coconut source)
    "onException",  #630 (line in Coconut source)
    "MaskingState",  #631 (line in Coconut source)
    "Unmasked",  #632 (line in Coconut source)
    "MaskedInterruptible",  #633 (line in Coconut source)
    "MaskedUninterruptible",  #634 (line in Coconut source)
    "mask",  #635 (line in Coconut source)
    "mask_",  #636 (line in Coconut source)
    "uninterruptibleMask",  #637 (line in Coconut source)
    "uninterruptibleMask_",  #638 (line in Coconut source)
    "getMaskingState",  #639 (line in Coconut source)
    "interruptible",  #640 (line in Coconut source)
    "allowInterrupt",  #641 (line in Coconut source)
    "throwTo",  #642 (line in Coconut source)
    "assert_"]  #643 (line in Coconut source)
