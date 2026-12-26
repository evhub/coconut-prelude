#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x59639530

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Effectful/Error/Static.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Effectful.Error.Static (from the effectful-core package): an effect for
errors that are expected, and handled, unlike exceptions. The state of other
effects is kept when there's an error.

An error goes to the innermost handler. Haskell chooses that by the error's
type, so handlers can be given a type (a class) that they're for:

    m |> runErrorNoCallStack$(?, HttpError) |> runErrorNoCallStack$(?, str)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.base.classes import fmap  #14 (line in Coconut source)
from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import pure  #14 (line in Coconut source)
from prelude.base.show import show  #15 (line in Coconut source)
from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import either  #16 (line in Coconut source)
from prelude.base.types import error  #16 (line in Coconut source)
from prelude.Effectful.Internal import Action  #17 (line in Coconut source)
from prelude.Effectful.Internal import Eff  #17 (line in Coconut source)
from prelude.Effectful.Internal import Effect  #17 (line in Coconut source)
from prelude.Effectful.Internal import Env  #17 (line in Coconut source)
from prelude.Effectful.Internal import runIn  #17 (line in Coconut source)
from prelude.GHC.Stack import CallStack  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.GHC.Stack import callStack  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.GHC.Stack import getCallStack  # NOQA (re-exported)  #18 (line in Coconut source)
from prelude.GHC.Stack import prettyCallStack  # NOQA (re-exported)  #18 (line in Coconut source)


class Error(Effect[T.Any]):  #21 (line in Coconut source)
    """
    data Error (e :: Type) :: Effect
    """  #24 (line in Coconut source)


class _Id():  #27 (line in Coconut source)
    """A runError, for as long as it's running."""  #28 (line in Coconut source)

    def __init__(self, tp: type) -> None:  #30 (line in Coconut source)
        self.tp = tp  # NOQA (initialization)  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (initialization)  #31 (line in Coconut source)

class _Thrown(Exception):  #34 (line in Coconut source)
    """What unwinds the stack to a runError."""  #35 (line in Coconut source)

    def __init__(  #37 (line in Coconut source)
        self,  #38 (line in Coconut source)
        handler: _Id,  #39 (line in Coconut source)
        stack: CallStack,  #40 (line in Coconut source)
        problem: T.Any,  #41 (line in Coconut source)
        shown: str  #42 (line in Coconut source)
        ) -> None:  #43 (line in Coconut source)
        super().__init__(shown + "\n" + prettyCallStack(stack))  #44 (line in Coconut source)
        self.handler, self.stack, self.problem = handler, stack, problem  # NOQA (initialization)  #45 (line in Coconut source)


    def __str__(self) -> str:  #47 (line in Coconut source)
        return f"Effectful.Error.Static.ErrorWrapper: {self.args[0]}"  #47 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #47 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)

@_coconut_tco  #50 (line in Coconut source)
def _handler_for(accepts: _coconut.typing.Callable[[_Id], bool], env: Env) -> _Id:  #50 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := next(filter(accepts, env.get(Error, ())), None)) is None:  #51 (line in Coconut source)
        return _coconut_tail_call_of(error)(  #51 (line in Coconut source)
            "There is no handler for this Error in the context")  #52 (line in Coconut source)
    return __coconut_none_coalesce_0__  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handler_for)  #50 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def _attempt(  #56 (line in Coconut source)
    find: _coconut.typing.Callable[[Env], (_coconut.typing.Tuple[Env, _Id])],  #57 (line in Coconut source)
    m: Action[T.Any]  #58 (line in Coconut source)
    ) -> Eff[Either[(_coconut.typing.Tuple[CallStack, T.Any]), T.Any]]:  #59 (line in Coconut source)
    """The error that goes to a handler, or the result."""  #60 (line in Coconut source)

    @_coconut_tco  #62 (line in Coconut source)
    def attempting(env: Env) -> T.Any:  #62 (line in Coconut source)
        inside, handler = find(env)  #63 (line in Coconut source)
        try:  #64 (line in Coconut source)
            return Right(runIn(inside, m))  #65 (line in Coconut source)
        except _Thrown as thrown:  # NOQA (binding a name)  #66 (line in Coconut source)
            if thrown.handler is not handler:  #67 (line in Coconut source)
                raise  #68 (line in Coconut source)
            return _coconut_tail_call_of(Left)((thrown.stack, thrown.problem))  #69 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(attempting, None, lambda: {"Env": lambda: Env, "T": lambda: T})  #62 (line in Coconut source)


    return _coconut_tail_call_of(Eff)(attempting)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attempt)  #56 (line in Coconut source)


def _with_handler(handler: _Id, env: Env) -> (_coconut.typing.Tuple[Env, _Id]):  #74 (line in Coconut source)
    return (_coconut_frozendict({**env, Error: (handler, *env.get(Error, ()))}), handler)  #75 (line in Coconut source)


# Handlers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_handler)  #74 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #81 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def runError(m: Action[_coconut_typevar_A_0], tp: type=object) -> Eff[Either[(_coconut.typing.Tuple[CallStack, T.Any]), _coconut_typevar_A_0]]:  #81 (line in Coconut source)
    """
    runError :: HasCallStack => Eff (Error e : es) a -> Eff es (Either (CallStack, e) a)
    -- handles errors of the type tp, giving where they were thrown from too
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(_attempt)(lambda env: _with_handler(_Id(tp), env), m)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runError)  #81 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def runErrorWith(  #89 (line in Coconut source)
    handler: _coconut.typing.Callable[[CallStack, T.Any], Action[_coconut_typevar_A_1]],  #90 (line in Coconut source)
    m: Action[_coconut_typevar_A_1],  #91 (line in Coconut source)
    tp: type=object  #92 (line in Coconut source)
    ) -> Eff[_coconut_typevar_A_1]:  #93 (line in Coconut source)
    """
    runErrorWith :: HasCallStack => (CallStack -> e -> Eff es a) -> Eff (Error e : es) a -> Eff es a
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of((bind))(runError(m, tp), _coconut_lambda_partial(either, lambda thrown: handler(*thrown), pure))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runErrorWith)  #89 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #100 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def runErrorNoCallStack(m: Action[_coconut_typevar_A_2], tp: type=object) -> Eff[Either[T.Any, _coconut_typevar_A_2]]:  #100 (line in Coconut source)
    """
    runErrorNoCallStack :: HasCallStack => Eff (Error e : es) a -> Eff es (Either e a)
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(either, _coconut_base_compose(_coconut.operator.itemgetter((1)), (Left, 0, False)), Right), runError(m, tp))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runErrorNoCallStack)  #100 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def runErrorNoCallStackWith(  #107 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], Eff[_coconut_typevar_A_3]],  #108 (line in Coconut source)
    m: Action[_coconut_typevar_A_3],  #109 (line in Coconut source)
    tp: type=object  #110 (line in Coconut source)
    ) -> Eff[_coconut_typevar_A_3]:  #111 (line in Coconut source)
    """
    runErrorNoCallStackWith :: HasCallStack => (e -> Eff es a) -> Eff (Error e : es) a -> Eff es a
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(runErrorWith)(lambda _stack, problem: handler(problem), m, tp)  #115 (line in Coconut source)


# Operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runErrorNoCallStackWith)  #107 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _throwing(display: _coconut.typing.Callable[[T.Any], str], stack: CallStack, problem: T.Any) -> Eff[T.Any]:  #121 (line in Coconut source)
    def throwing(env: Env) -> T.NoReturn:  #122 (line in Coconut source)
        raise _Thrown(  #123 (line in Coconut source)
            _handler_for(lambda handler: (isinstance)(problem, handler.tp), env),  #124 (line in Coconut source)
            stack,  #125 (line in Coconut source)
            problem,  #126 (line in Coconut source)
            display(problem))  #127 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwing, None, lambda: {"Env": lambda: Env, "T": lambda: T})  #122 (line in Coconut source)


    return _coconut_tail_call_of(Eff)(throwing)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing)  #121 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def throwErrorWith(display: _coconut.typing.Callable[[T.Any], str], problem: T.Any) -> Eff[T.Any]:  #133 (line in Coconut source)
    """
    throwErrorWith :: (HasCallStack, Error e :> es) => (e -> String) -> e -> Eff es a
    -- with a function that shows the error, in case nothing handles it
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(display, callStack(), problem)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwErrorWith)  #133 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def throwError(problem: T.Any) -> Eff[T.Any]:  #141 (line in Coconut source)
    """
    throwError :: (HasCallStack, Error e :> es, Show e) => e -> Eff es a
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(show, callStack(), problem)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwError)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def throwError_(problem: T.Any) -> Eff[T.Any]:  #148 (line in Coconut source)
    """
    throwError_ :: (HasCallStack, Error e :> es) => e -> Eff es a
    -- for an error that can't be shown
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(const("<opaque>"), callStack(), problem)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwError_)  #148 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def rethrowErrorWith(  #156 (line in Coconut source)
    display: _coconut.typing.Callable[[T.Any], str],  #157 (line in Coconut source)
    stack: CallStack,  #158 (line in Coconut source)
    problem: T.Any  #159 (line in Coconut source)
    ) -> Eff[T.Any]:  #160 (line in Coconut source)
    """
    rethrowErrorWith :: Error e :> es => (e -> String) -> CallStack -> e -> Eff es a
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(display, stack, problem)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rethrowErrorWith)  #156 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def rethrowError(stack: CallStack, problem: T.Any) -> Eff[T.Any]:  #167 (line in Coconut source)
    """
    rethrowError :: (Error e :> es, Show e) => CallStack -> e -> Eff es a
    -- throws an error that was caught, saying where it first came from
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(show, stack, problem)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rethrowError)  #167 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def rethrowError_(stack: CallStack, problem: T.Any) -> Eff[T.Any]:  #175 (line in Coconut source)
    """
    rethrowError_ :: Error e :> es => CallStack -> e -> Eff es a
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(_throwing)(const("<opaque>"), stack, problem)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rethrowError_)  #175 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def tryError(m: Action[_coconut_typevar_A_4], tp: type=object) -> Eff[Either[(_coconut.typing.Tuple[CallStack, T.Any]), _coconut_typevar_A_4]]:  #182 (line in Coconut source)
    """
    tryError :: (HasCallStack, Error e :> es) => Eff es a -> Eff es (Either (CallStack, e) a)
    -- an error of m, if it would go to the innermost handler (for tp, if one
    --  is given)
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(_attempt)(  #188 (line in Coconut source)
        lambda env: (env, _handler_for(lambda handler: tp is object or handler.tp is tp, env)), m)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryError)  #182 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def catchError(  #193 (line in Coconut source)
    m: Action[_coconut_typevar_A_5],  #194 (line in Coconut source)
    handler: _coconut.typing.Callable[[CallStack, T.Any], Action[_coconut_typevar_A_5]],  #195 (line in Coconut source)
    tp: type=object  #196 (line in Coconut source)
    ) -> Eff[_coconut_typevar_A_5]:  #197 (line in Coconut source)
    """
    catchError :: (HasCallStack, Error e :> es) => Eff es a -> (CallStack -> e -> Eff es a) -> Eff es a
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of((bind))(tryError(m, tp), _coconut_lambda_partial(either, lambda thrown: handler(*thrown), pure))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchError)  #193 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def handleError(  #204 (line in Coconut source)
    handler: _coconut.typing.Callable[[CallStack, T.Any], Action[_coconut_typevar_A_6]],  #205 (line in Coconut source)
    m: Action[_coconut_typevar_A_6],  #206 (line in Coconut source)
    tp: type=object  #207 (line in Coconut source)
    ) -> Eff[_coconut_typevar_A_6]:  #208 (line in Coconut source)
    """
    handleError :: (HasCallStack, Error e :> es) => (CallStack -> e -> Eff es a) -> Eff es a -> Eff es a
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, handler, tp)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleError)  #204 (line in Coconut source)


__all__ = [  #215 (line in Coconut source)
    "CallStack",  #216 (line in Coconut source)
    "getCallStack",  #217 (line in Coconut source)
    "prettyCallStack",  #218 (line in Coconut source)
    "Error",  #219 (line in Coconut source)
    "runError",  #220 (line in Coconut source)
    "runErrorWith",  #221 (line in Coconut source)
    "runErrorNoCallStack",  #222 (line in Coconut source)
    "runErrorNoCallStackWith",  #223 (line in Coconut source)
    "throwErrorWith",  #224 (line in Coconut source)
    "throwError",  #225 (line in Coconut source)
    "throwError_",  #226 (line in Coconut source)
    "rethrowErrorWith",  #227 (line in Coconut source)
    "rethrowError",  #228 (line in Coconut source)
    "rethrowError_",  #229 (line in Coconut source)
    "tryError",  #230 (line in Coconut source)
    "catchError",  #231 (line in Coconut source)
    "handleError"]  #232 (line in Coconut source)
