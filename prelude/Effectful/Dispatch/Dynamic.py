#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf668b614

# Compiled with Coconut version 3.4.0-post_dev75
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    import typing as T  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    try:  #28 (line in Coconut source)
        T = _coconut.typing  #28 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #28 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #28 (line in Coconut source)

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

@_coconut_tco  #58 (line in Coconut source)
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
def interpretWith(  #82 (line in Coconut source)
    effect: T.Any,  #83 (line in Coconut source)
    m: Action[T.Any],  #84 (line in Coconut source)
    handler: EffectHandler  #85 (line in Coconut source)
    ) -> Eff[T.Any]:  #86 (line in Coconut source)
    """
    interpretWith :: (HasCallStack, DispatchOf e ~ Dynamic) => Eff (e : es) a -> EffectHandler e es -> Eff es a
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(interpret)(effect, handler, m)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretWith)  #82 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def interpretWith_(  #93 (line in Coconut source)
    effect: T.Any,  #94 (line in Coconut source)
    m: Action[T.Any],  #95 (line in Coconut source)
    handler: EffectHandler_  #96 (line in Coconut source)
    ) -> Eff[T.Any]:  #97 (line in Coconut source)
    """
    interpretWith_ :: (HasCallStack, DispatchOf e ~ Dynamic) => Eff (e : es) a -> EffectHandler_ e es -> Eff es a
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(interpret_)(effect, handler, m)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpretWith_)  #93 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def reinterpret(  #104 (line in Coconut source)
    run: _Runner,  #105 (line in Coconut source)
    effect: T.Any,  #106 (line in Coconut source)
    handler: EffectHandler,  #107 (line in Coconut source)
    m: Action[T.Any]  #108 (line in Coconut source)
    ) -> Eff[T.Any]:  #109 (line in Coconut source)
    """
    reinterpret :: (HasCallStack, DispatchOf e ~ Dynamic) => (Eff handlerEs a -> Eff es b) -> EffectHandler e handlerEs -> Eff (e : es) a -> Eff es b
    -- handles an effect with others that only the handler can use, given
    --  what handles those, such as evalState$({})
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda env: runIn(env, run(Eff(  #115 (line in Coconut source)
        lambda private: runIn(_coconut_frozendict({**env, keyOf(effect): Handler(private, handler)}), m)))))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reinterpret)  #104 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def reinterpret_(  #120 (line in Coconut source)
    run: _Runner,  #121 (line in Coconut source)
    effect: T.Any,  #122 (line in Coconut source)
    handler: EffectHandler_,  #123 (line in Coconut source)
    m: Action[T.Any]  #124 (line in Coconut source)
    ) -> Eff[T.Any]:  #125 (line in Coconut source)
    """
    reinterpret_ :: (HasCallStack, DispatchOf e ~ Dynamic) => (Eff handlerEs a -> Eff es b) -> EffectHandler_ e handlerEs -> Eff (e : es) a -> Eff es b
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(reinterpret)(run, effect, _ignoring_env(handler), m)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reinterpret_)  #120 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def reinterpretWith(  #132 (line in Coconut source)
    run: _Runner,  #133 (line in Coconut source)
    effect: T.Any,  #134 (line in Coconut source)
    m: Action[T.Any],  #135 (line in Coconut source)
    handler: EffectHandler  #136 (line in Coconut source)
    ) -> Eff[T.Any]:  #137 (line in Coconut source)
    """
    reinterpretWith :: (HasCallStack, DispatchOf e ~ Dynamic) => (Eff handlerEs a -> Eff es b) -> Eff (e : es) a -> EffectHandler e handlerEs -> Eff es b
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(reinterpret)(run, effect, handler, m)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reinterpretWith)  #132 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def reinterpretWith_(  #144 (line in Coconut source)
    run: _Runner,  #145 (line in Coconut source)
    effect: T.Any,  #146 (line in Coconut source)
    m: Action[T.Any],  #147 (line in Coconut source)
    handler: EffectHandler_  #148 (line in Coconut source)
    ) -> Eff[T.Any]:  #149 (line in Coconut source)
    """
    reinterpretWith_ :: (HasCallStack, DispatchOf e ~ Dynamic) => (Eff handlerEs a -> Eff es b) -> Eff (e : es) a -> EffectHandler_ e handlerEs -> Eff es b
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(reinterpret_)(run, effect, handler, m)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reinterpretWith_)  #144 (line in Coconut source)


def _checked(effect: T.Any, env: Env) -> Env:  #156 (line in Coconut source)
    return ((lambda _: env)(lookupEffect(keyOf(effect), env)))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #156 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def interpose(effect: T.Any, handler: EffectHandler, m: Action[T.Any]) -> Eff[T.Any]:  #161 (line in Coconut source)
    """
    interpose :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => EffectHandler e es -> Eff es a -> Eff es a
    -- replaces an effect's handler, with one that can use it
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda env: runIn(_checked(effect, env), interpret(effect, handler, m)))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpose)  #161 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def interpose_(effect: T.Any, handler: EffectHandler_, m: Action[T.Any]) -> Eff[T.Any]:  #169 (line in Coconut source)
    """
    interpose_ :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => EffectHandler_ e es -> Eff es a -> Eff es a
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(interpose)(effect, _ignoring_env(handler), m)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interpose_)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def interposeWith(  #176 (line in Coconut source)
    effect: T.Any,  #177 (line in Coconut source)
    m: Action[T.Any],  #178 (line in Coconut source)
    handler: EffectHandler  #179 (line in Coconut source)
    ) -> Eff[T.Any]:  #180 (line in Coconut source)
    """
    interposeWith :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => Eff es a -> EffectHandler e es -> Eff es a
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(interpose)(effect, handler, m)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interposeWith)  #176 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def interposeWith_(  #187 (line in Coconut source)
    effect: T.Any,  #188 (line in Coconut source)
    m: Action[T.Any],  #189 (line in Coconut source)
    handler: EffectHandler_  #190 (line in Coconut source)
    ) -> Eff[T.Any]:  #191 (line in Coconut source)
    """
    interposeWith_ :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => Eff es a -> EffectHandler_ e es -> Eff es a
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(interpose_)(effect, handler, m)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interposeWith_)  #187 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def impose(  #198 (line in Coconut source)
    run: _Runner,  #199 (line in Coconut source)
    effect: T.Any,  #200 (line in Coconut source)
    handler: EffectHandler,  #201 (line in Coconut source)
    m: Action[T.Any]  #202 (line in Coconut source)
    ) -> Eff[T.Any]:  #203 (line in Coconut source)
    """
    impose :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => (Eff handlerEs a -> Eff es b) -> EffectHandler e handlerEs -> Eff es a -> Eff es b
    -- interpose, with effects that only the handler can use
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda env: runIn(_checked(effect, env), reinterpret(run, effect, handler, m)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impose)  #198 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def impose_(  #211 (line in Coconut source)
    run: _Runner,  #212 (line in Coconut source)
    effect: T.Any,  #213 (line in Coconut source)
    handler: EffectHandler_,  #214 (line in Coconut source)
    m: Action[T.Any]  #215 (line in Coconut source)
    ) -> Eff[T.Any]:  #216 (line in Coconut source)
    """
    impose_ :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => (Eff handlerEs a -> Eff es b) -> EffectHandler_ e handlerEs -> Eff es a -> Eff es b
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(impose)(run, effect, _ignoring_env(handler), m)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(impose_)  #211 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def imposeWith(  #223 (line in Coconut source)
    run: _Runner,  #224 (line in Coconut source)
    effect: T.Any,  #225 (line in Coconut source)
    m: Action[T.Any],  #226 (line in Coconut source)
    handler: EffectHandler  #227 (line in Coconut source)
    ) -> Eff[T.Any]:  #228 (line in Coconut source)
    """
    imposeWith :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => (Eff handlerEs a -> Eff es b) -> Eff es a -> EffectHandler e handlerEs -> Eff es b
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(impose)(run, effect, handler, m)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imposeWith)  #223 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def imposeWith_(  #235 (line in Coconut source)
    run: _Runner,  #236 (line in Coconut source)
    effect: T.Any,  #237 (line in Coconut source)
    m: Action[T.Any],  #238 (line in Coconut source)
    handler: EffectHandler_  #239 (line in Coconut source)
    ) -> Eff[T.Any]:  #240 (line in Coconut source)
    """
    imposeWith_ :: (HasCallStack, DispatchOf e ~ Dynamic, e :> es) => (Eff handlerEs a -> Eff es b) -> Eff es a -> EffectHandler_ e handlerEs -> Eff es b
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(impose_)(run, effect, handler, m)  #244 (line in Coconut source)


# Running the actions inside operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imposeWith_)  #235 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def localSeqUnlift(env: LocalEnv, inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Eff[T.Any]]], T.Any]) -> Eff[T.Any]:  #250 (line in Coconut source)
    """
    localSeqUnlift :: (HasCallStack, SharedSuffix es handlerEs) => LocalEnv localEs handlerEs -> ((forall r. Eff localEs r -> Eff es r) -> Eff es a) -> Eff es a
    -- inner is given a function that makes actions from inside the operation
    --  into the handler's
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda here: runIn(here, inner(lambda m: Eff(lambda _: runIn(env.localEnv, m)))))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localSeqUnlift)  #250 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def localSeqUnliftIO(  #259 (line in Coconut source)
    env: LocalEnv,  #260 (line in Coconut source)
    inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO[T.Any]]], IO[T.Any]]  #261 (line in Coconut source)
    ) -> Eff[T.Any]:  #262 (line in Coconut source)
    """
    localSeqUnliftIO :: (HasCallStack, SharedSuffix es handlerEs, IOE :> es) => LocalEnv localEs handlerEs -> ((forall r. Eff localEs r -> IO r) -> IO a) -> Eff es a
    -- inner is given a function that makes them into IO
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(unsafeEff)(  #267 (line in Coconut source)
        lambda here: (lambda _: inner(  #268 (line in Coconut source)
            lambda m: IO(lambda: runIn(env.localEnv, m))))(  #269 (line in Coconut source)
        lookupEffect(IOE, here)))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localSeqUnliftIO)  #259 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def localSeqLift(env: LocalEnv, inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Eff[T.Any]]], T.Any]) -> Eff[T.Any]:  #274 (line in Coconut source)
    """
    localSeqLift :: (HasCallStack, SharedSuffix es handlerEs) => LocalEnv localEs handlerEs -> ((forall r. Eff es r -> Eff localEs r) -> Eff es a) -> Eff es a
    -- inner is given a function that makes the handler's actions into ones
    --  that can be used inside the operation's
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda here: runIn(here, inner(lambda m: Eff(lambda _: runIn(here, m)))))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localSeqLift)  #274 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def localSeqLend(  #283 (line in Coconut source)
    effects: _coconut.typing.Sequence[T.Any],  #284 (line in Coconut source)
    env: LocalEnv,  #285 (line in Coconut source)
    inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], Eff[T.Any]]], T.Any]  #286 (line in Coconut source)
    ) -> Eff[T.Any]:  #287 (line in Coconut source)
    """
    localSeqLend :: (HasCallStack, KnownSubset lentEs es, SharedSuffix es handlerEs) => LocalEnv localEs handlerEs -> ((forall r. Eff (lentEs ++ localEs) r -> Eff localEs r) -> Eff es a) -> Eff es a
    -- inner is given a function that lets actions from inside the operation
    --  use some of the handler's effects
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(Eff)(lambda here: runIn(here, inner(_coconut_lambda_partial(changingEnv,  #293 (line in Coconut source)
        lambda local: _coconut_frozendict({**local, **{keyOf(e): lookupEffect(keyOf(e), here) for e in effects}})))))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localSeqLend)  #283 (line in Coconut source)


__all__ = [  #298 (line in Coconut source)
    "send",  #299 (line in Coconut source)
    "LocalEnv",  #300 (line in Coconut source)
    "EffectHandler",  #301 (line in Coconut source)
    "interpret_",  #302 (line in Coconut source)
    "passthrough",  #303 (line in Coconut source)
    "interpret",  #304 (line in Coconut source)
    "interpretWith",  #305 (line in Coconut source)
    "interpretWith_",  #306 (line in Coconut source)
    "reinterpret",  #307 (line in Coconut source)
    "reinterpret_",  #308 (line in Coconut source)
    "reinterpretWith",  #309 (line in Coconut source)
    "reinterpretWith_",  #310 (line in Coconut source)
    "interpose",  #311 (line in Coconut source)
    "interpose_",  #312 (line in Coconut source)
    "interposeWith",  #313 (line in Coconut source)
    "interposeWith_",  #314 (line in Coconut source)
    "impose",  #315 (line in Coconut source)
    "impose_",  #316 (line in Coconut source)
    "imposeWith",  #317 (line in Coconut source)
    "imposeWith_",  #318 (line in Coconut source)
    "localSeqUnlift",  #319 (line in Coconut source)
    "localSeqUnliftIO",  #320 (line in Coconut source)
    "localSeqLift",  #321 (line in Coconut source)
    "localSeqLend",  #322 (line in Coconut source)
    "EffectHandler_"]  #323 (line in Coconut source)
