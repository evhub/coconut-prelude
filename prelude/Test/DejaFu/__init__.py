#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1cefb518

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/DejaFu/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.DejaFu: testing concurrent programs, by trying the ways in which their
threads could be interleaved (the dejafu package).

    @do
    async def example() -> IO[int]:
        var = await newEmptyMVar
        await forkIO(putMVar(var, 1))
        await forkIO(putMVar(var, 2))
        return readMVar(var)

    autocheck(example())
    -- [pass] Successful
    -- [fail] Deterministic
    --     1 S0----S1--S0--
    --
    --     2 S0----S2--S0--

A program is any IO action, whatever it uses to make threads and have them talk:
there's no MonadConc to write it with, as there is in Haskell. MVars, IORefs,
TVars, exceptions, masking, and threadDelay (which doesn't wait here) are all
under the scheduler's control, and with them everything that's made from them,
such as Chan, Async, and timeout. Any other IO is done for real, in one step,
so it has to give the same results every time.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import os as _os  #27 (line in Coconut source)
import sys as _sys  #28 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #29 (line in Coconut source)

from prelude.base.classes import fmap  #31 (line in Coconut source)
from prelude.base.io import IO  #32 (line in Coconut source)
from prelude.base.io import putStrLn  #32 (line in Coconut source)
from prelude.base.io import unIO  #32 (line in Coconut source)
from prelude.base.types import Either  #33 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.base.types import Left  #33 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import Right  #33 (line in Coconut source)
from prelude.base.types import either  #33 (line in Coconut source)
from prelude.base.types import nothing  #33 (line in Coconut source)
from prelude.Test.DejaFu.Conc import Invariant  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import Program  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import WithSetup  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import WithSetupAndTeardown  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import inspectIORef  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import inspectMVar  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import inspectTVar  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import registerInvariant  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import showCondition  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import showTrace  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import withSetup  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import withSetupAndTeardown  #34 (line in Coconut source)
from prelude.Test.DejaFu.Conc import withTeardown  #34 (line in Coconut source)
from prelude.Test.DejaFu.SCT import runSCTWithSettings  #49 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.DejaFu.Settings")  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Test.DejaFu.Settings import *  # NOQA (re-exported)  #50 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #50 (line in Coconut source)
from prelude.Test.DejaFu.Types import Abort  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import CommitIORef  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import Condition  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import Deadlock  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import InvariantFailure  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import Start  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import SwitchTo  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import Trace  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import UncaughtException  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import isAbort  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import isDeadlock  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import isInvariantFailure  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import isUncaughtException  #51 (line in Coconut source)
from prelude.Test.DejaFu.Types import sameResult  #51 (line in Coconut source)
from prelude.Test.HUnit import _shown  #67 (line in Coconut source)


# Predicates:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #86 (line in Coconut source)
if TYPE_CHECKING:  #73 (line in Coconut source)
    class _coconut_data_fields_Result(_coconut.typing.Tuple['bool', 'T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_0], Trace])]', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #73 (line in Coconut source)
        __match_args__ = ('passed', 'failures', 'failureMsg')  #73 (line in Coconut source)
        def __new__(cls,  #73 (line in Coconut source)
            passed: 'bool',  #74 (line in Coconut source)
            failures: 'T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_0], Trace])]',  #75 (line in Coconut source)
            failureMsg: 'str'):  #76 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def passed(self) -> 'bool':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def failures(self) -> 'T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_0], Trace])]':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
        @_coconut.property  #73 (line in Coconut source)
        def failureMsg(self) -> 'str':  #73 (line in Coconut source)
            raise _coconut.NotImplementedError()  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    class _coconut_data_fields_Result(_coconut.NamedTuple("Result", [("passed", 'bool'), ("failures", 'T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_0], Trace])]'), ("failureMsg", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #73 (line in Coconut source)
        __slots__ = ()  #73 (line in Coconut source)
class Result(_coconut_data_fields_Result[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #73 (line in Coconut source)
    """
    data Result a
    -- whether a test passed, the results that say why not, and maybe a message
    """  #81 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('passed', 'failures', 'failureMsg')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        passed: bool  #73 (line in Coconut source)
        failures: T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_0], Trace])]  #73 (line in Coconut source)
        failureMsg: str  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (passed, failures, failureMsg,) = _coconut.data_field_getters(3)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    def __new__(cls,  #73 (line in Coconut source)
        passed: bool,  #74 (line in Coconut source)
        failures: T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_0], Trace])]=[],  #75 (line in Coconut source)
        failureMsg: str=""):  #76 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (passed, failures, failureMsg))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #73 (line in Coconut source)
        _field_defaults = {"failures": __new__.__defaults__[0], "failureMsg": __new__.__defaults__[1]}  #73 (line in Coconut source)
    __record_syntax__ = True  #82 (line in Coconut source)

    def __bool__(self) -> bool:  #84 (line in Coconut source)
        return self.passed  #84 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Result[_coconut_typevar_B_0]:  #86 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(failures=[(fmap(func, x), trace) for x, trace in self.failures])  # type: ignore  #87 (line in Coconut source)


    def __toList__(self) -> T.List[_coconut_typevar_A_0]:  #89 (line in Coconut source)
        return [x.x for x, _ in self.failures if (isinstance)(x, Right)]  #90 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('passed', 'failures', 'failureMsg'))  #90 (line in Coconut source)

def defaultPass() -> Result[T.Any]:  #93 (line in Coconut source)
    """
    defaultPass :: Result a
    """  #96 (line in Coconut source)
    return Result(True)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultPass)  #93 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #100 (line in Coconut source)

def defaultFail(failures: T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_1], Trace])]) -> Result[_coconut_typevar_A_1]:  #100 (line in Coconut source)
    """
    defaultFail :: [(Either Condition a, Trace)] -> Result a
    """  #103 (line in Coconut source)
    return Result(False, failures)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultFail)  #100 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #127 (line in Coconut source)
if TYPE_CHECKING:  #107 (line in Coconut source)
    class _coconut_data_fields_ProPredicate(_coconut.typing.Tuple['_coconut.typing.Callable[[Either[Condition, _coconut_typevar_A_2]], _coconut.typing.Optional[Discard]]', '_coconut.typing.Callable[[T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_2], Trace])]], Result[_coconut_typevar_B_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_1]):  #107 (line in Coconut source)
        __match_args__ = ('pdiscard', 'peval')  #107 (line in Coconut source)
        def __new__(cls,  #107 (line in Coconut source)
            pdiscard: '_coconut.typing.Callable[[Either[Condition, _coconut_typevar_A_2]], _coconut.typing.Optional[Discard]]',  #108 (line in Coconut source)
            peval: '_coconut.typing.Callable[[T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_2], Trace])]], Result[_coconut_typevar_B_1]]'):  #109 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #107 (line in Coconut source)
        @_coconut.property  #107 (line in Coconut source)
        def pdiscard(self) -> '_coconut.typing.Callable[[Either[Condition, _coconut_typevar_A_2]], _coconut.typing.Optional[Discard]]':  #107 (line in Coconut source)
            raise _coconut.NotImplementedError()  #107 (line in Coconut source)
        @_coconut.property  #107 (line in Coconut source)
        def peval(self) -> '_coconut.typing.Callable[[T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_2], Trace])]], Result[_coconut_typevar_B_1]]':  #107 (line in Coconut source)
            raise _coconut.NotImplementedError()  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    class _coconut_data_fields_ProPredicate(_coconut.NamedTuple("ProPredicate", [("pdiscard", '_coconut.typing.Callable[[Either[Condition, _coconut_typevar_A_2]], _coconut.typing.Optional[Discard]]'), ("peval", '_coconut.typing.Callable[[T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_2], Trace])]], Result[_coconut_typevar_B_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_1]):  #107 (line in Coconut source)
        __slots__ = ()  #107 (line in Coconut source)
class ProPredicate(_coconut_data_fields_ProPredicate[_coconut_typevar_A_2, _coconut_typevar_B_1], _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_1]):  #107 (line in Coconut source)
    """
    data ProPredicate a b
    -- a test of all of a program's results: what it needs of each, and how to
    --  tell whether it passes. It's a Predicate if it doesn't change them
    """  #115 (line in Coconut source)

    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('pdiscard', 'peval')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        pdiscard: _coconut.typing.Callable[[Either[Condition, _coconut_typevar_A_2]], _coconut.typing.Optional[Discard]]  #107 (line in Coconut source)
        peval: _coconut.typing.Callable[[T.List[(_coconut.typing.Tuple[Either[Condition, _coconut_typevar_A_2], Trace])]], Result[_coconut_typevar_B_1]]  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pdiscard, peval,) = _coconut.data_field_getters(2)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)

    def __dimap__(  #117 (line in Coconut source)
        self,  #118 (line in Coconut source)
        f: _coconut.typing.Callable[[T.Any], T.Any],  #119 (line in Coconut source)
        g: _coconut.typing.Callable[[T.Any], T.Any]  #120 (line in Coconut source)
        ) -> ProPredicate[T.Any, T.Any]:  #121 (line in Coconut source)
        return ProPredicate(  #122 (line in Coconut source)
            lambda result: self.pdiscard(fmap(f, result)),  #123 (line in Coconut source)
            lambda found: fmap(g, self.peval([(fmap(f, x), trace) for x, trace in found])))  #124 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_0]) -> ProPredicate[_coconut_typevar_A_2, _coconut_typevar_C_0]:  #127 (line in Coconut source)
        return ProPredicate(self.pdiscard, _coconut_base_compose(self.peval, (_coconut_partial(fmap, func), 0, False)))  #128 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pdiscard', 'peval'))  #128 (line in Coconut source)

_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #131 (line in Coconut source)
if TYPE_CHECKING:  #131 (line in Coconut source)
    Predicate = _coconut.TypeAliasType("Predicate", 'ProPredicate[_coconut_typevar_A_3, _coconut_typevar_A_3]', type_params=(_coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    Predicate = _coconut_type_alias('Predicate', 'ProPredicate[_coconut_typevar_A_3, _coconut_typevar_A_3]', _coconut.globals(), None, None, (_coconut_typevar_A_3,))  #131 (line in Coconut source)



def _complexity(found: (_coconut.typing.Tuple[T.Any, Trace])) -> (_coconut.typing.Tuple[int, int, int, int]):  #134 (line in Coconut source)
    """How hard an execution is to follow: its interruptions, commits, steps, and starts."""  #135 (line in Coconut source)
    _, trace = found  #136 (line in Coconut source)
    count_of = lambda cls: sum((1 for decision, _, _ in trace if (isinstance)(decision, cls)))  #137 (line in Coconut source)
    commits = sum((1 for _, _, action in trace if (isinstance)(action, CommitIORef)))  #138 (line in Coconut source)
    return (count_of(SwitchTo), commits, len(trace), count_of(Start))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_complexity)  #134 (line in Coconut source)


def _simplests_by(  #142 (line in Coconut source)
    same: _coconut.typing.Callable[[T.Any, T.Any], bool],  #143 (line in Coconut source)
    found: _coconut.typing.Iterable[((_coconut.typing.Tuple[T.Any, Trace]))]  #144 (line in Coconut source)
    ) -> T.List[T.Any]:  #145 (line in Coconut source)
    """The simplest execution with each different result."""  #146 (line in Coconut source)

    def add(groups: T.List[T.List[T.Any]], x: T.Any) -> T.List[T.List[T.Any]]:  #148 (line in Coconut source)
        i = next((i for i, group in enumerate(groups) if same(x[0], group[0][0])), None)  #149 (line in Coconut source)
        return [*groups, [x,]] if i is None else [  #150 (line in Coconut source)
            *groups[:i], [x, *groups[i]], *groups[i + 1:]]  #151 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(add, None, lambda: {"T": lambda: T})  #148 (line in Coconut source)


    return [min(group, key=_complexity) for group in reduce(add, found, [])]  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simplests_by)  #142 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #157 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #161 (line in Coconut source)
def representative(pred: ProPredicate[_coconut_typevar_A_4, _coconut_typevar_B_2]) -> ProPredicate[_coconut_typevar_A_4, _coconut_typevar_B_2]:  #157 (line in Coconut source)
    """
    representative :: Eq b => ProPredicate a b -> ProPredicate a b
    -- with only the simplest execution for each different result
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(pred._replace)(peval=_coconut_base_compose(pred.peval,  #162 (line in Coconut source)
        ((lambda result: result._replace(failures=_simplests_by(sameResult, result.failures))), 0, False)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(representative)  #157 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #167 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #167 (line in Coconut source)

def alwaysNothing(  #167 (line in Coconut source)
    func: _coconut.typing.Callable[[Either[Condition, _coconut_typevar_A_5]], Maybe[Either[Condition, _coconut_typevar_B_3]]]  #168 (line in Coconut source)
    ) -> ProPredicate[_coconut_typevar_A_5, _coconut_typevar_B_3]:  #169 (line in Coconut source)
    """
    alwaysNothing :: (Either Condition a -> Maybe (Either Condition b)) -> ProPredicate a b
    -- passes if func gives Nothing for every result, and fails with what it gives otherwise
    """  #173 (line in Coconut source)
    return ProPredicate(  #174 (line in Coconut source)
        lambda result: DiscardResultAndTrace() if func(result) == nothing else None,  #175 (line in Coconut source)
        lambda found: ((lambda failures: Result(not failures, failures)))(_changed(func, found)))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alwaysNothing)  #167 (line in Coconut source)


def _changed(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], found: T.List[T.Any]) -> T.List[T.Any]:  #180 (line in Coconut source)
    return [  #181 (line in Coconut source)
        (new.x, trace)  #182 (line in Coconut source)
        for new, trace in ((func(x), trace) for x, trace in found)  #183 (line in Coconut source)
        if (isinstance)(new, Just)]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed)  #180 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #188 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #188 (line in Coconut source)

def somewhereNothing(  #188 (line in Coconut source)
    func: _coconut.typing.Callable[[Either[Condition, _coconut_typevar_A_6]], Maybe[Either[Condition, _coconut_typevar_B_4]]]  #189 (line in Coconut source)
    ) -> ProPredicate[_coconut_typevar_A_6, _coconut_typevar_B_4]:  #190 (line in Coconut source)
    """
    somewhereNothing :: (Either Condition a -> Maybe (Either Condition b)) -> ProPredicate a b
    -- passes if func gives Nothing for any result
    """  #194 (line in Coconut source)
    return ProPredicate(  #195 (line in Coconut source)
        lambda result: DiscardTrace() if func(result) == nothing else None,  #196 (line in Coconut source)
        lambda found:  #197 (line in Coconut source)
            ((lambda failures: Result(len(failures) < len(found), failures)))(  #198 (line in Coconut source)
        _changed(func, found)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(somewhereNothing)  #188 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #203 (line in Coconut source)

@_coconut_tco  #206 (line in Coconut source)
def alwaysTrue(pred: _coconut.typing.Callable[[Either[Condition, _coconut_typevar_A_7]], bool]) -> ProPredicate[_coconut_typevar_A_7, _coconut_typevar_A_7]:  #203 (line in Coconut source)
    """
    alwaysTrue :: (Either Condition a -> Bool) -> Predicate a
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(alwaysNothing)(lambda result: nothing if pred(result) else Just(result))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alwaysTrue)  #203 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #210 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def somewhereTrue(pred: _coconut.typing.Callable[[Either[Condition, _coconut_typevar_A_8]], bool]) -> ProPredicate[_coconut_typevar_A_8, _coconut_typevar_A_8]:  #210 (line in Coconut source)
    """
    somewhereTrue :: (Either Condition a -> Bool) -> Predicate a
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(somewhereNothing)(lambda result: nothing if pred(result) else Just(result))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(somewhereTrue)  #210 (line in Coconut source)


def _failed(pred: _coconut.typing.Callable[[Condition], bool]) -> _coconut.typing.Callable[[T.Any], bool]:  #217 (line in Coconut source)
    return _coconut_partial(either, pred, const(False))  #217 (line in Coconut source)


#: successful :: Predicate a
#: -- there's a result however it goes
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #217 (line in Coconut source)


successful: ProPredicate[T.Any, T.Any] = alwaysTrue(_coconut_partial(either, const(False), const(True)))  #222 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)

abortsNever: ProPredicate[T.Any, T.Any] = alwaysTrue(_coconut_base_compose(_failed(isAbort), ((_coconut.operator.not_), 0, False)))  #224 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)
abortsAlways: ProPredicate[T.Any, T.Any] = alwaysTrue(_failed(isAbort))  #225 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #225 (line in Coconut source)
abortsSometimes: ProPredicate[T.Any, T.Any] = somewhereTrue(_failed(isAbort))  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)
deadlocksNever: ProPredicate[T.Any, T.Any] = alwaysTrue(_coconut_base_compose(_failed(isDeadlock), ((_coconut.operator.not_), 0, False)))  #227 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #227 (line in Coconut source)
deadlocksAlways: ProPredicate[T.Any, T.Any] = alwaysTrue(_failed(isDeadlock))  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)
deadlocksSometimes: ProPredicate[T.Any, T.Any] = somewhereTrue(_failed(isDeadlock))  #229 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #229 (line in Coconut source)
exceptionsNever: ProPredicate[T.Any, T.Any] = alwaysTrue(  #230 (line in Coconut source)
    _coconut_base_compose(_failed(isUncaughtException), ((_coconut.operator.not_), 0, False)))  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)
exceptionsAlways: ProPredicate[T.Any, T.Any] = alwaysTrue(_failed(isUncaughtException))  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)
exceptionsSometimes: ProPredicate[T.Any, T.Any] = somewhereTrue(  #234 (line in Coconut source)
    _failed(isUncaughtException))  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)


def _by_outcome(found: T.List[T.Any]) -> (_coconut.typing.Tuple[T.List[T.Any], T.List[T.Any]]):  #239 (line in Coconut source)
    """The simplest executions that failed in each way, and all of those that didn't."""  #240 (line in Coconut source)
    return (  #241 (line in Coconut source)
        _simplests_by(sameResult, [f for f in found if (isinstance)(f[0], Left)]),  #242 (line in Coconut source)
        [f for f in found if (isinstance)(f[0], Right)])  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_outcome)  #239 (line in Coconut source)


def _comparing(same: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> _coconut.typing.Callable[[T.Any, T.Any], bool]:  #247 (line in Coconut source)
    """Compares two results that are both Right."""  #248 (line in Coconut source)
    return lambda x, y: same(x.x, y.x)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comparing)  #247 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #252 (line in Coconut source)

def alwaysSameBy(same: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_A_9], bool]) -> ProPredicate[_coconut_typevar_A_9, _coconut_typevar_A_9]:  #252 (line in Coconut source)
    """
    alwaysSameBy :: (a -> a -> Bool) -> Predicate a
    """  #255 (line in Coconut source)

    @_coconut_tco  #257 (line in Coconut source)
    def evaluate(found: T.List[T.Any]) -> Result[_coconut_typevar_A_9]:  #257 (line in Coconut source)
        failures, successes = _by_outcome(found)  #258 (line in Coconut source)
        distinct = _simplests_by(_comparing(same), successes)  #259 (line in Coconut source)
        if not failures and len(distinct) <= 1:  #261 (line in Coconut source)
            return _coconut_tail_call_of(defaultPass)()  #261 (line in Coconut source)
        return _coconut_tail_call_of(defaultFail)([*failures, *distinct])  #262 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluate, None, lambda: {"T": lambda: T, "Result": lambda: Result, "_coconut_typevar_A_9": lambda: _coconut_typevar_A_9})  #257 (line in Coconut source)


    return ProPredicate(const(None), evaluate)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alwaysSameBy)  #252 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #268 (line in Coconut source)

@_coconut_tco  #271 (line in Coconut source)
def alwaysSameOn(func: _coconut.typing.Callable[[_coconut_typevar_A_10], T.Any]) -> ProPredicate[_coconut_typevar_A_10, _coconut_typevar_A_10]:  #268 (line in Coconut source)
    """
    alwaysSameOn :: Eq b => (a -> b) -> Predicate a
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(alwaysSameBy)(lambda x, y: func(x) == func(y))  #272 (line in Coconut source)


#: alwaysSame :: Eq a => Predicate a
#: -- there's a result however it goes, and it's always the same one
if not TYPE_CHECKING: _coconut_lazy_annotate_def(alwaysSameOn)  #268 (line in Coconut source)


alwaysSame: ProPredicate[T.Any, T.Any] = alwaysSameBy((_coconut.operator.eq))  #277 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #277 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #280 (line in Coconut source)

def notAlwaysSameBy(same: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_A_11], bool]) -> ProPredicate[_coconut_typevar_A_11, _coconut_typevar_A_11]:  #280 (line in Coconut source)
    """
    notAlwaysSameBy :: (a -> a -> Bool) -> Predicate a
    """  #283 (line in Coconut source)

    @_coconut_tco  #285 (line in Coconut source)
    def evaluate(found: T.List[T.Any]) -> Result[_coconut_typevar_A_11]:  #285 (line in Coconut source)
        failures, successes = _by_outcome(found)  #286 (line in Coconut source)
        if len(successes) == 1:  #287 (line in Coconut source)
            return _coconut_tail_call_of(defaultFail)([*successes, *failures])  #288 (line in Coconut source)
        pairs = list(zip(successes, successes[1:]))  #289 (line in Coconut source)
        alike = [_comparing(same)(x[0], y[0]) for x, y in pairs]  #290 (line in Coconut source)
        repeated = [  #291 (line in Coconut source)
            one for pair, is_same in zip(pairs, alike) if is_same for one in pair]  #292 (line in Coconut source)
        return Result(not failures and not all(alike), [*failures, *repeated])  #294 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluate, None, lambda: {"T": lambda: T, "Result": lambda: Result, "_coconut_typevar_A_11": lambda: _coconut_typevar_A_11})  #285 (line in Coconut source)


    return ProPredicate(const(None), evaluate)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notAlwaysSameBy)  #280 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #299 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def notAlwaysSameOn(func: _coconut.typing.Callable[[_coconut_typevar_A_12], T.Any]) -> ProPredicate[_coconut_typevar_A_12, _coconut_typevar_A_12]:  #299 (line in Coconut source)
    """
    notAlwaysSameOn :: Eq b => (a -> b) -> Predicate a
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(notAlwaysSameBy)(lambda x, y: func(x) == func(y))  #303 (line in Coconut source)


#: notAlwaysSame :: Eq a => Predicate a
#: -- there's a result however it goes, but not always the same one
if not TYPE_CHECKING: _coconut_lazy_annotate_def(notAlwaysSameOn)  #299 (line in Coconut source)


notAlwaysSame: ProPredicate[T.Any, T.Any] = notAlwaysSameBy((_coconut.operator.eq))  #308 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #308 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def _is_in(x: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> bool:  #311 (line in Coconut source)
    return _coconut_tail_call_of(any)((sameResult(x, y) for y in xs))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in)  #311 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #314 (line in Coconut source)

def gives(expected: T.List[Either[Condition, _coconut_typevar_A_13]]) -> ProPredicate[_coconut_typevar_A_13, _coconut_typevar_A_13]:  #314 (line in Coconut source)
    """
    gives :: (Eq a, Show a) => [Either Condition a] -> Predicate a
    -- the results are exactly these
    """  #318 (line in Coconut source)

    def evaluate(found: T.List[T.Any]) -> Result[_coconut_typevar_A_13]:  #320 (line in Coconut source)
        unexpected = [f for f in found if not _is_in(f[0], expected)]  #321 (line in Coconut source)
        missing = [x for x in expected if not _is_in(x, (y for y, _ in found))]  #322 (line in Coconut source)
        return Result(  #323 (line in Coconut source)
            not unexpected and not missing,  #324 (line in Coconut source)
            unexpected,  #325 (line in Coconut source)
            "" if unexpected else "\n".join([f"Expected: {_shown(_coconut_comp_x)}" for _coconut_comp_x in missing]))  #326 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(evaluate, None, lambda: {"T": lambda: T, "Result": lambda: Result, "_coconut_typevar_A_13": lambda: _coconut_typevar_A_13})  #320 (line in Coconut source)


    return ProPredicate(lambda x: DiscardTrace() if _is_in(x, expected) else None, evaluate)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gives)  #314 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def gives_(expected: T.List[_coconut_typevar_A_14]) -> ProPredicate[_coconut_typevar_A_14, _coconut_typevar_A_14]:  #332 (line in Coconut source)
    """
    gives' :: (Eq a, Show a) => [a] -> Predicate a
    -- gives, for a program that always has a result
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of((gives))(  #337 (line in Coconut source)
        (list)(  #340 (line in Coconut source)
        (map)(Right, expected)))  #339 (line in Coconut source)


# Testing:


#: from what's kept of a result to nothing of it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(gives_)  #332 (line in Coconut source)


_STRENGTHS: T.List[_coconut.typing.Optional[Discard]] = [None, DiscardTrace(), DiscardResultAndTrace()]  #349 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #349 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _most(*discards: _coconut.typing.Optional[Discard]) -> _coconut.typing.Optional[Discard]:  #352 (line in Coconut source)
    return _coconut_tail_call_of(max)(discards, key=_STRENGTHS.index)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_most)  #352 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def _least(*discards: _coconut.typing.Optional[Discard]) -> _coconut.typing.Optional[Discard]:  #355 (line in Coconut source)
    return _coconut_tail_call_of(min)(discards, key=_STRENGTHS.index)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_least)  #355 (line in Coconut source)


def _without(discard: _coconut.typing.Callable[[T.Any], _coconut.typing.Optional[Discard]], found: T.List[T.Any]) -> T.List[T.Any]:  #358 (line in Coconut source)
    """Results without what a predicate doesn't need of them."""  #359 (line in Coconut source)
    return [  #360 (line in Coconut source)
        (result, trace if keep is None else ())  #361 (line in Coconut source)
        for result, trace, keep in ((x, trace, discard(x)) for x, trace in found)  #362 (line in Coconut source)
        if keep != DiscardResultAndTrace()]  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #358 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def _run_tests(  #367 (line in Coconut source)
    settings: Settings[T.Any],  #368 (line in Coconut source)
    preds: T.List[ProPredicate[T.Any, T.Any]],  #369 (line in Coconut source)
    program: Program[T.Any]  #370 (line in Coconut source)
    ) -> IO[T.List[Result[T.Any]]]:  #371 (line in Coconut source)
    """The result of each predicate, which all look at the same executions."""  #372 (line in Coconut source)
    return _coconut_tail_call_of(runSCTWithSettings(  #373 (line in Coconut source)
        settings._replace(discard=(lambda x: _most(  #374 (line in Coconut source)
            None if settings.discard is None else settings.discard(x),  #375 (line in Coconut source)
            _least(*(pred.pdiscard(x) for pred in preds))))),  #376 (line in Coconut source)
        program  #378 (line in Coconut source)
        ).__fmap__)(  #379 (line in Coconut source)
        lambda found: [pred.peval(_without(pred.pdiscard, found)) for pred in preds])  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_tests)  #367 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #384 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #384 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def runTestWithSettings(  #384 (line in Coconut source)
    settings: Settings[_coconut_typevar_A_15],  #385 (line in Coconut source)
    pred: ProPredicate[_coconut_typevar_A_15, _coconut_typevar_B_5],  #386 (line in Coconut source)
    program: Program[_coconut_typevar_A_15]  #387 (line in Coconut source)
    ) -> IO[Result[_coconut_typevar_B_5]]:  #388 (line in Coconut source)
    """
    runTestWithSettings :: MonadDejaFu n => Settings n a -> ProPredicate a b -> Program pty n a
        -> n (Result b)
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(_run_tests(settings, [pred,], program).__fmap__)(_coconut.operator.itemgetter((0)))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTestWithSettings)  #384 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #396 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #396 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def runTest(pred: ProPredicate[_coconut_typevar_A_16, _coconut_typevar_B_6], program: Program[_coconut_typevar_A_16]) -> IO[Result[_coconut_typevar_B_6]]:  #396 (line in Coconut source)
    """
    runTest :: MonadDejaFu n => ProPredicate a b -> Program pty n a -> n (Result b)
    -- the result of a test, without printing anything
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(runTestWithSettings)(defaultSettings, pred, program)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTest)  #396 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #404 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #404 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def runTestWay(  #404 (line in Coconut source)
    way: Way,  #405 (line in Coconut source)
    memtype: MemType,  #406 (line in Coconut source)
    pred: ProPredicate[_coconut_typevar_A_17, _coconut_typevar_B_7],  #407 (line in Coconut source)
    program: Program[_coconut_typevar_A_17]  #408 (line in Coconut source)
    ) -> IO[Result[_coconut_typevar_B_7]]:  #409 (line in Coconut source)
    """
    runTestWay :: MonadDejaFu n => Way -> MemType -> ProPredicate a b -> Program pty n a
        -> n (Result b)
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(runTestWithSettings)(fromWayAndMemType(way, memtype), pred, program)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runTestWay)  #404 (line in Coconut source)


def _show_failures(result: Result[T.Any]) -> str:  #417 (line in Coconut source)
    """The message and the first few failures of a test."""  #418 (line in Coconut source)
    failures = [  #419 (line in Coconut source)
        "    " + either(showCondition, _shown, x) + " " + showTrace(trace)  #420 (line in Coconut source)
        for x, trace in result.failures[:5]]  #421 (line in Coconut source)
    return "\n".join([  #423 (line in Coconut source)
        *([result.failureMsg,] if result.failureMsg else []),  #424 (line in Coconut source)
        *(["\n\n".join(failures),] if failures else []),  #425 (line in Coconut source)
        *(["    ...",] if len(result.failures) > 5 else [])])  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_failures)  #417 (line in Coconut source)


def _show_result(name: str, result: Result[T.Any]) -> str:  #430 (line in Coconut source)
    colored = _sys.stdout.isatty() and "DEJAFU_DOCTEST" not in _os.environ  #431 (line in Coconut source)
    word, color = ("[pass]", 32) if result.passed else ("[fail]", 31)  #432 (line in Coconut source)
    return "\n".join([  #433 (line in Coconut source)
        (f"\033[{color}m{word}\033[0m " if colored else word + " ") + name,  #434 (line in Coconut source)
        *([_show_failures(result),] if not result.passed else [])])  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_result)  #430 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #447 (line in Coconut source)
def dejafusWithSettings(  #439 (line in Coconut source)
    settings: Settings[_coconut_typevar_A_18],  #440 (line in Coconut source)
    tests: T.List[(_coconut.typing.Tuple[str, ProPredicate[_coconut_typevar_A_18, T.Any]])],  #441 (line in Coconut source)
    program: Program[_coconut_typevar_A_18]  #442 (line in Coconut source)
    ) -> IO[bool]:  #443 (line in Coconut source)
    """
    dejafusWithSettings :: (MonadDejaFu n, MonadIO n, Show b) => Settings n a
        -> [(String, ProPredicate a b)] -> Program pty n a -> n Bool
    """  #447 (line in Coconut source)

    @_coconut_tco  #449 (line in Coconut source)
    def run() -> bool:  #449 (line in Coconut source)
        results = unIO(_run_tests(settings, [pred for _, pred in tests], program))  #450 (line in Coconut source)
        shown = "\n".join(  #451 (line in Coconut source)
            [_show_result(name, result) for (name, _coconut_comp__), result in zip(tests, results)])  #452 (line in Coconut source)
        unIO(putStrLn(shown))  #454 (line in Coconut source)
        return _coconut_tail_call_of(all)(results)  #455 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(run, None, lambda: {"bool": lambda: bool})  #449 (line in Coconut source)


    return _coconut_tail_call_of(IO)(run)  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dejafusWithSettings)  #439 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #460 (line in Coconut source)

@_coconut_tco  #468 (line in Coconut source)
def dejafus(  #460 (line in Coconut source)
    tests: T.List[(_coconut.typing.Tuple[str, ProPredicate[_coconut_typevar_A_19, T.Any]])],  #461 (line in Coconut source)
    program: Program[_coconut_typevar_A_19]  #462 (line in Coconut source)
    ) -> IO[bool]:  #463 (line in Coconut source)
    """
    dejafus :: (MonadDejaFu n, MonadIO n, Show b) => [(String, ProPredicate a b)]
        -> Program pty n a -> n Bool
    -- tests a program in a few ways, prints how it went, and gives whether it passed them all
    """  #468 (line in Coconut source)
    return _coconut_tail_call_of(dejafusWithSettings)(defaultSettings, tests, program)  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dejafus)  #460 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #472 (line in Coconut source)

@_coconut_tco  #481 (line in Coconut source)
def dejafusWay(  #472 (line in Coconut source)
    way: Way,  #473 (line in Coconut source)
    memtype: MemType,  #474 (line in Coconut source)
    tests: T.List[(_coconut.typing.Tuple[str, ProPredicate[_coconut_typevar_A_20, T.Any]])],  #475 (line in Coconut source)
    program: Program[_coconut_typevar_A_20]  #476 (line in Coconut source)
    ) -> IO[bool]:  #477 (line in Coconut source)
    """
    dejafusWay :: (MonadDejaFu n, MonadIO n, Show b) => Way -> MemType
        -> [(String, ProPredicate a b)] -> Program pty n a -> n Bool
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(dejafusWithSettings)(fromWayAndMemType(way, memtype), tests, program)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dejafusWay)  #472 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #485 (line in Coconut source)

@_coconut_tco  #489 (line in Coconut source)
def dejafu(name: str, pred: ProPredicate[_coconut_typevar_A_21, T.Any], program: Program[_coconut_typevar_A_21]) -> IO[bool]:  #485 (line in Coconut source)
    """
    dejafu :: (MonadDejaFu n, MonadIO n, Show b) => String -> ProPredicate a b -> Program pty n a
        -> n Bool
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(dejafus)([(name, pred),], program)  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dejafu)  #485 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #493 (line in Coconut source)

@_coconut_tco  #503 (line in Coconut source)
def dejafuWay(  #493 (line in Coconut source)
    way: Way,  #494 (line in Coconut source)
    memtype: MemType,  #495 (line in Coconut source)
    name: str,  #496 (line in Coconut source)
    pred: ProPredicate[_coconut_typevar_A_22, T.Any],  #497 (line in Coconut source)
    program: Program[_coconut_typevar_A_22]  #498 (line in Coconut source)
    ) -> IO[bool]:  #499 (line in Coconut source)
    """
    dejafuWay :: (MonadDejaFu n, MonadIO n, Show b) => Way -> MemType -> String -> ProPredicate a b
        -> Program pty n a -> n Bool
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(dejafusWay)(way, memtype, [(name, pred),], program)  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dejafuWay)  #493 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #507 (line in Coconut source)

@_coconut_tco  #516 (line in Coconut source)
def dejafuWithSettings(  #507 (line in Coconut source)
    settings: Settings[_coconut_typevar_A_23],  #508 (line in Coconut source)
    name: str,  #509 (line in Coconut source)
    pred: ProPredicate[_coconut_typevar_A_23, T.Any],  #510 (line in Coconut source)
    program: Program[_coconut_typevar_A_23]  #511 (line in Coconut source)
    ) -> IO[bool]:  #512 (line in Coconut source)
    """
    dejafuWithSettings :: (MonadDejaFu n, MonadIO n, Show b) => Settings n a -> String
        -> ProPredicate a b -> Program pty n a -> n Bool
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(dejafusWithSettings)(settings, [(name, pred),], program)  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dejafuWithSettings)  #507 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def autocheckWithSettings(  #520 (line in Coconut source)
    settings: Settings[T.Any],  #521 (line in Coconut source)
    program: Program[T.Any]  #522 (line in Coconut source)
    ) -> IO[bool]:  #523 (line in Coconut source)
    """
    autocheckWithSettings :: (MonadDejaFu n, MonadIO n, Eq a, Show a) => Settings n a
        -> Program pty n a -> n Bool
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of(dejafusWithSettings)(  #528 (line in Coconut source)
        settings, [  #529 (line in Coconut source)
            ("Successful", representative(successful)),  #531 (line in Coconut source)
            ("Deterministic", representative(alwaysSame))],  #532 (line in Coconut source)
        program)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(autocheckWithSettings)  #520 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def autocheck(program: Program[T.Any]) -> IO[bool]:  #538 (line in Coconut source)
    """
    autocheck :: (MonadDejaFu n, MonadIO n, Eq a, Show a) => Program pty n a -> n Bool
    -- tests that a program never deadlocks or raises an exception, and always has the same result
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of(autocheckWithSettings)(defaultSettings, program)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(autocheck)  #538 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def autocheckWay(way: Way, memtype: MemType, program: Program[T.Any]) -> IO[bool]:  #546 (line in Coconut source)
    """
    autocheckWay :: (MonadDejaFu n, MonadIO n, Eq a, Show a) => Way -> MemType -> Program pty n a
        -> n Bool
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(autocheckWithSettings)(fromWayAndMemType(way, memtype), program)  #551 (line in Coconut source)


#: the tests of testAuto, for HUnit and Tasty
if not TYPE_CHECKING: _coconut_lazy_annotate_def(autocheckWay)  #546 (line in Coconut source)


_AUTO: T.List[(_coconut.typing.Tuple[str, ProPredicate[T.Any, T.Any]])] = [  #555 (line in Coconut source)
    ("Never Deadlocks", representative(deadlocksNever)),  #556 (line in Coconut source)
    ("No Exceptions", representative(exceptionsNever)),  #557 (line in Coconut source)
    ("Consistent Result", alwaysSame)]  #558 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #555 (line in Coconut source)


__all__ = [  #562 (line in Coconut source)
    "autocheck",  #563 (line in Coconut source)
    "autocheckWay",  #564 (line in Coconut source)
    "autocheckWithSettings",  #565 (line in Coconut source)
    "dejafu",  #566 (line in Coconut source)
    "dejafuWay",  #567 (line in Coconut source)
    "dejafuWithSettings",  #568 (line in Coconut source)
    "dejafus",  #569 (line in Coconut source)
    "dejafusWay",  #570 (line in Coconut source)
    "dejafusWithSettings",  #571 (line in Coconut source)
    "Result",  #572 (line in Coconut source)
    "defaultPass",  #573 (line in Coconut source)
    "defaultFail",  #574 (line in Coconut source)
    "runTest",  #575 (line in Coconut source)
    "runTestWay",  #576 (line in Coconut source)
    "runTestWithSettings",  #577 (line in Coconut source)
    "Predicate",  #578 (line in Coconut source)
    "ProPredicate",  #579 (line in Coconut source)
    "successful",  #580 (line in Coconut source)
    "alwaysSame",  #581 (line in Coconut source)
    "notAlwaysSame",  #582 (line in Coconut source)
    "abortsNever",  #583 (line in Coconut source)
    "abortsAlways",  #584 (line in Coconut source)
    "abortsSometimes",  #585 (line in Coconut source)
    "deadlocksNever",  #586 (line in Coconut source)
    "deadlocksAlways",  #587 (line in Coconut source)
    "deadlocksSometimes",  #588 (line in Coconut source)
    "exceptionsNever",  #589 (line in Coconut source)
    "exceptionsAlways",  #590 (line in Coconut source)
    "exceptionsSometimes",  #591 (line in Coconut source)
    "alwaysSameOn",  #592 (line in Coconut source)
    "alwaysSameBy",  #593 (line in Coconut source)
    "notAlwaysSameOn",  #594 (line in Coconut source)
    "notAlwaysSameBy",  #595 (line in Coconut source)
    "alwaysTrue",  #596 (line in Coconut source)
    "somewhereTrue",  #597 (line in Coconut source)
    "alwaysNothing",  #598 (line in Coconut source)
    "somewhereNothing",  #599 (line in Coconut source)
    "gives",  #600 (line in Coconut source)
    "gives_",  #601 (line in Coconut source)
    "representative",  #602 (line in Coconut source)
    "Condition",  #603 (line in Coconut source)
    "Abort",  #604 (line in Coconut source)
    "Deadlock",  #605 (line in Coconut source)
    "UncaughtException",  #606 (line in Coconut source)
    "InvariantFailure",  #607 (line in Coconut source)
    "isAbort",  #608 (line in Coconut source)
    "isDeadlock",  #609 (line in Coconut source)
    "isUncaughtException",  #610 (line in Coconut source)
    "isInvariantFailure",  #611 (line in Coconut source)
    "Program",  #612 (line in Coconut source)
    "WithSetup",  #613 (line in Coconut source)
    "WithSetupAndTeardown",  #614 (line in Coconut source)
    "withSetup",  #615 (line in Coconut source)
    "withTeardown",  #616 (line in Coconut source)
    "withSetupAndTeardown",  #617 (line in Coconut source)
    "Invariant",  #618 (line in Coconut source)
    "registerInvariant",  #619 (line in Coconut source)
    "inspectIORef",  #620 (line in Coconut source)
    "inspectMVar",  #621 (line in Coconut source)
    "inspectTVar",  #622 (line in Coconut source)
    # from Settings:
    "Settings",  #624 (line in Coconut source)
    "defaultSettings",  #625 (line in Coconut source)
    "fromWayAndMemType",  #626 (line in Coconut source)
    "Way",  #627 (line in Coconut source)
    "defaultWay",  #628 (line in Coconut source)
    "systematically",  #629 (line in Coconut source)
    "randomly",  #630 (line in Coconut source)
    "uniformly",  #631 (line in Coconut source)
    "Bounds",  #632 (line in Coconut source)
    "defaultBounds",  #633 (line in Coconut source)
    "defaultPreemptionBound",  #634 (line in Coconut source)
    "defaultFairBound",  #635 (line in Coconut source)
    "noBounds",  #636 (line in Coconut source)
    "MemType",  #637 (line in Coconut source)
    "SequentialConsistency",  #638 (line in Coconut source)
    "TotalStoreOrder",  #639 (line in Coconut source)
    "PartialStoreOrder",  #640 (line in Coconut source)
    "defaultMemType",  #641 (line in Coconut source)
    "Discard",  #642 (line in Coconut source)
    "DiscardTrace",  #643 (line in Coconut source)
    "DiscardResultAndTrace",  #644 (line in Coconut source)
    "lway",  #645 (line in Coconut source)
    "llengthBound",  #646 (line in Coconut source)
    "lmemtype",  #647 (line in Coconut source)
    "ldiscard",  #648 (line in Coconut source)
    "ldebugShow",  #649 (line in Coconut source)
    "ldebugPrint",  #650 (line in Coconut source)
    "ldebugFatal",  #651 (line in Coconut source)
    "learlyExit",  #652 (line in Coconut source)
    "lequality",  #653 (line in Coconut source)
    "lsimplify",  #654 (line in Coconut source)
    "lsafeIO",  #655 (line in Coconut source)
    "lshowAborts"]  #656 (line in Coconut source)
