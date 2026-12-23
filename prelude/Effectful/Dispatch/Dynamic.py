#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6da1bdfb

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Effectful/Dispatch/Dynamic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Effectful.Dispatch.Dynamic (from the effectful-core package): handling
effects whose operations can be given different meanings. See Effectful for an
example.

interpret_ gives an effect a handler; reinterpret_ gives it one that has
effects of its own, such as a State that nothing else can see; and interpose_
wraps the handler there already is, which is what sending the effect's
operations from the new one uses:

    @do
    async def logged(op: FileSystem[T.Any]) -> Eff[T.Any]:
        await liftIO(print_(op))
        return send(op)

    interpose_(FileSystem, logged, m)

An operation that has actions inside it, as in

    data Timed[A](action: Action[A]) from Profiling[A]

needs a handler that runs them where the operation was sent from, which the
functions without an underscore give it:

    interpret(Profiling, (env, op) => localSeqUnlift(env, unlift => ... unlift(op.action) ...), m)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #28 (line in Coconut source)

from prelude.base.io import IO  #30 (line in Coconut source)
from prelude.Effectful.Internal import Action  #31 (line in Coconut source)
from prelude.Effectful.Internal import IOE  #31 (line in Coconut source)
from prelude.Effectful.Internal import Eff  #31 (line in Coconut source)
from prelude.Effectful.Internal import Effect  #31 (line in Coconut source)
from prelude.Effectful.Internal import Env  #31 (line in Coconut source)
from prelude.Effectful.Internal import Handler  #31 (line in Coconut source)
from prelude.Effectful.Internal import changingEnv  #31 (line in Coconut source)
from prelude.Effectful.Internal import keyOf  #31 (line in Coconut source)
from prelude.Effectful.Internal import lookupEffect  #31 (line in Coconut source)
from prelude.Effectful.Internal import runIn  #31 (line in Coconut source)
from prelude.Effectful.Internal import sendFrom  #31 (line in Coconut source)
from prelude.Effectful.Internal import unsafeEff  #31 (line in Coconut source)
from prelude.Effectful.Internal import EffectHandler  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Effectful.Internal import LocalEnv  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Effectful.Internal import send  # NOQA (re-exported)  #45 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    EffectHandler_ = _coconut.TypeAliasType("EffectHandler_", '_coconut.typing.Callable[[T.Any], T.Any]')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    EffectHandler_ = _coconut_type_alias('EffectHandler_', '_coconut.typing.Callable[[T.Any], T.Any]', _coconut.globals())  #47 (line in Coconut source)

if TYPE_CHECKING:  #48 (line in Coconut source)
    _Runner = _coconut.TypeAliasType("_Runner", '_coconut.typing.Callable[[Eff[T.Any]], Eff[T.Any]]')  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    _Runner = _coconut_type_alias('_Runner', '_coconut.typing.Callable[[Eff[T.Any]], Eff[T.Any]]', _coconut.globals())  #48 (line in Coconut source)



def _ignoring_env(handler: EffectHandler_) -> EffectHandler:  #51 (line in Coconut source)
    return lambda _env, op: handler(op)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ignoring_env)  #51 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #54 (line in Coconut source)

@_coconut_tco  #54 (line in Coconut source)
def passthrough(env: LocalEnv, op: Effect[_coconut_typevar_A_0]) -> Eff[_coconut_typevar_A_0]:  #54 (line in Coconut source)
    """
    passthrough :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es, e :> localEs) => LocalEnv localEs handlerEs -> e (Eff localEs) a -> Eff es a
    -- send, from a handler, for an operation that has actions inside it
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda here: sendFrom(here, env, op))  #59 (line in Coconut source)


# Handling effects:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(passthrough)  #54 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def interpret(effect: T.Any, handler: EffectHandler, m: Action[T.Any]) -> Eff[T.Any]:  #65 (line in Coconut source)
    """
    interpret :: (HasCallStack, DispatchOf e ~ Dynamic) => EffectHandler e es -> Eff (e : es) a -> Eff es a
    -- handles an effect, given a function of the environment that the
    --  operation was sent from (for localSeqUnlift), and the operation
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(changingEnv)(lambda env: _coconut_frozendict({**env, keyOf(effect): Handler(env, handler)}), m)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpret)  #65 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def interpret_(effect: T.Any, handler: EffectHandler_, m: Action[T.Any]) -> Eff[T.Any]:  #74 (line in Coconut source)
    """
    interpret_ :: (HasCallStack, DispatchOf e ~ Dynamic) => EffectHandler_ e es -> Eff (e : es) a -> Eff es a
    -- handles an effect, given a function of the operation
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(effect, _ignoring_env(handler), m)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpret_)  #74 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def interpretWith(effect: T.Any, m: Action[T.Any], handler: EffectHandler) -> Eff[T.Any]:  #82 (line in Coconut source)
    """
    interpretWith :: (HasCallStack, DispatchOf e ~ Dynamic) => Eff (e : es) a -> EffectHandler e es -> Eff es a
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(effect, handler, m)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretWith)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def interpretWith_(effect: T.Any, m: Action[T.Any], handler: EffectHandler_) -> Eff[T.Any]:  #89 (line in Coconut source)
    """
    interpretWith_ :: (HasCallStack, DispatchOf e ~ Dynamic) => Eff (e : es) a -> EffectHandler_ e es -> Eff es a
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(interpret_)(effect, handler, m)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretWith_)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def reinterpret(run: _Runner, effect: T.Any, handler: EffectHandler, m: Action[T.Any]) -> Eff[T.Any]:  #96 (line in Coconut source)
    """
    reinterpret :: (HasCallStack, DispatchOf e ~ Dynamic) => (Eff handlerEs a -> Eff es b) -> EffectHandler e handlerEs -> Eff (e : es) a -> Eff es b
    -- handles an effect with others that only the handler can use, given
    --  what handles those, such as evalState$({})
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda env: runIn(env, run(Eff(  #102 (line in Coconut source)
        lambda private: runIn(_coconut_frozendict({**env, keyOf(effect): Handler(private, handler)}), m)))))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reinterpret)  #96 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def reinterpret_(run: _Runner, effect: T.Any, handler: EffectHandler_, m: Action[T.Any]) -> Eff[T.Any]:  #107 (line in Coconut source)
    """
    reinterpret_ :: (HasCallStack, DispatchOf e ~ Dynamic) => (Eff handlerEs a -> Eff es b) -> EffectHandler_ e handlerEs -> Eff (e : es) a -> Eff es b
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(reinterpret)(run, effect, _ignoring_env(handler), m)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reinterpret_)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def reinterpretWith(run: _Runner, effect: T.Any, m: Action[T.Any], handler: EffectHandler) -> Eff[T.Any]:  #114 (line in Coconut source)
    """
    reinterpretWith :: (HasCallStack, DispatchOf e ~ Dynamic) => (Eff handlerEs a -> Eff es b) -> Eff (e : es) a -> EffectHandler e handlerEs -> Eff es b
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(reinterpret)(run, effect, handler, m)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reinterpretWith)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def reinterpretWith_(run: _Runner, effect: T.Any, m: Action[T.Any], handler: EffectHandler_) -> Eff[T.Any]:  #121 (line in Coconut source)
    """
    reinterpretWith_ :: (HasCallStack, DispatchOf e ~ Dynamic) => (Eff handlerEs a -> Eff es b) -> Eff (e : es) a -> EffectHandler_ e handlerEs -> Eff es b
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(reinterpret_)(run, effect, handler, m)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reinterpretWith_)  #121 (line in Coconut source)


def _checked(effect: T.Any, env: Env) -> Env:  #128 (line in Coconut source)
    return (lambda _: env)(lookupEffect(keyOf(effect), env))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #128 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def interpose(effect: T.Any, handler: EffectHandler, m: Action[T.Any]) -> Eff[T.Any]:  #131 (line in Coconut source)
    """
    interpose :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => EffectHandler e es -> Eff es a -> Eff es a
    -- replaces an effect's handler, with one that can use it
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda env: runIn(_checked(effect, env), interpret(effect, handler, m)))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpose)  #131 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def interpose_(effect: T.Any, handler: EffectHandler_, m: Action[T.Any]) -> Eff[T.Any]:  #139 (line in Coconut source)
    """
    interpose_ :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => EffectHandler_ e es -> Eff es a -> Eff es a
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(interpose)(effect, _ignoring_env(handler), m)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpose_)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def interposeWith(effect: T.Any, m: Action[T.Any], handler: EffectHandler) -> Eff[T.Any]:  #146 (line in Coconut source)
    """
    interposeWith :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => Eff es a -> EffectHandler e es -> Eff es a
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(interpose)(effect, handler, m)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interposeWith)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def interposeWith_(effect: T.Any, m: Action[T.Any], handler: EffectHandler_) -> Eff[T.Any]:  #153 (line in Coconut source)
    """
    interposeWith_ :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => Eff es a -> EffectHandler_ e es -> Eff es a
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(interpose_)(effect, handler, m)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interposeWith_)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def impose(run: _Runner, effect: T.Any, handler: EffectHandler, m: Action[T.Any]) -> Eff[T.Any]:  #160 (line in Coconut source)
    """
    impose :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => (Eff handlerEs a -> Eff es b) -> EffectHandler e handlerEs -> Eff es a -> Eff es b
    -- interpose, with effects that only the handler can use
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda env: runIn(_checked(effect, env), reinterpret(run, effect, handler, m)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impose)  #160 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def impose_(run: _Runner, effect: T.Any, handler: EffectHandler_, m: Action[T.Any]) -> Eff[T.Any]:  #168 (line in Coconut source)
    """
    impose_ :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => (Eff handlerEs a -> Eff es b) -> EffectHandler_ e handlerEs -> Eff es a -> Eff es b
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(impose)(run, effect, _ignoring_env(handler), m)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impose_)  #168 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def imposeWith(run: _Runner, effect: T.Any, m: Action[T.Any], handler: EffectHandler) -> Eff[T.Any]:  #175 (line in Coconut source)
    """
    imposeWith :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => (Eff handlerEs a -> Eff es b) -> Eff es a -> EffectHandler e handlerEs -> Eff es b
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(impose)(run, effect, handler, m)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imposeWith)  #175 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def imposeWith_(run: _Runner, effect: T.Any, m: Action[T.Any], handler: EffectHandler_) -> Eff[T.Any]:  #182 (line in Coconut source)
    """
    imposeWith_ :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => (Eff handlerEs a -> Eff es b) -> Eff es a -> EffectHandler_ e handlerEs -> Eff es b
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(impose_)(run, effect, handler, m)  #186 (line in Coconut source)


# Running the actions inside operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imposeWith_)  #182 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def localSeqUnlift(env: LocalEnv, inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Eff[T.Any]]], T.Any]) -> Eff[T.Any]:  #192 (line in Coconut source)
    """
    localSeqUnlift :: (HasCallStack, SharedSuffix es handlerEs) => LocalEnv localEs handlerEs -> ((forall r. Eff localEs r -> Eff es r) -> Eff es a) -> Eff es a
    -- inner is given a function that makes actions from inside the operation
    --  into the handler's
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda here: runIn(here, inner(lambda m: Eff(lambda _: runIn(env.localEnv, m)))))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localSeqUnlift)  #192 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def localSeqUnliftIO(env: LocalEnv, inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], IO[T.Any]]) -> Eff[T.Any]:  #201 (line in Coconut source)
    """
    localSeqUnliftIO :: (HasCallStack, SharedSuffix es handlerEs, IOE :> es) => LocalEnv localEs handlerEs -> ((forall r. Eff localEs r -> IO r) -> IO a) -> Eff es a
    -- inner is given a function that makes them into IO
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(unsafeEff)(lambda here: (lambda _: inner(lambda m: IO(lambda: runIn(env.localEnv, m))))(lookupEffect(IOE, here)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localSeqUnliftIO)  #201 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def localSeqLift(env: LocalEnv, inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Eff[T.Any]]], T.Any]) -> Eff[T.Any]:  #209 (line in Coconut source)
    """
    localSeqLift :: (HasCallStack, SharedSuffix es handlerEs) => LocalEnv localEs handlerEs -> ((forall r. Eff es r -> Eff localEs r) -> Eff es a) -> Eff es a
    -- inner is given a function that makes the handler's actions into ones
    --  that can be used inside the operation's
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda here: runIn(here, inner(lambda m: Eff(lambda _: runIn(here, m)))))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localSeqLift)  #209 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def localSeqLend(effects: _coconut.typing.Sequence[T.Any], env: LocalEnv, inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Eff[T.Any]]], T.Any]) -> Eff[T.Any]:  #218 (line in Coconut source)
    """
    localSeqLend :: (HasCallStack, KnownSubset lentEs es, SharedSuffix es handlerEs) => LocalEnv localEs handlerEs -> ((forall r. Eff (lentEs ++ localEs) r -> Eff localEs r) -> Eff es a) -> Eff es a
    -- inner is given a function that lets actions from inside the operation
    --  use some of the handler's effects
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda here: runIn(here, inner(_coconut_lambda_partial(changingEnv,  #224 (line in Coconut source)
        lambda local: _coconut_frozendict({**local, **{keyOf(e): lookupEffect(keyOf(e), here) for e in effects}})))))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localSeqLend)  #218 (line in Coconut source)


__all__ = [  #229 (line in Coconut source)
    "send",  #230 (line in Coconut source)
    "LocalEnv",  #231 (line in Coconut source)
    "EffectHandler",  #232 (line in Coconut source)
    "interpret_",  #233 (line in Coconut source)
    "passthrough",  #234 (line in Coconut source)
    "interpret",  #235 (line in Coconut source)
    "interpretWith",  #236 (line in Coconut source)
    "interpretWith_",  #237 (line in Coconut source)
    "reinterpret",  #238 (line in Coconut source)
    "reinterpret_",  #239 (line in Coconut source)
    "reinterpretWith",  #240 (line in Coconut source)
    "reinterpretWith_",  #241 (line in Coconut source)
    "interpose",  #242 (line in Coconut source)
    "interpose_",  #243 (line in Coconut source)
    "interposeWith",  #244 (line in Coconut source)
    "interposeWith_",  #245 (line in Coconut source)
    "impose",  #246 (line in Coconut source)
    "impose_",  #247 (line in Coconut source)
    "imposeWith",  #248 (line in Coconut source)
    "imposeWith_",  #249 (line in Coconut source)
    "localSeqUnlift",  #250 (line in Coconut source)
    "localSeqUnliftIO",  #251 (line in Coconut source)
    "localSeqLift",  #252 (line in Coconut source)
    "localSeqLend",  #253 (line in Coconut source)
    "EffectHandler_"]  #254 (line in Coconut source)
