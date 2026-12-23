#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2a43872a

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/Pipes/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes: composable, effectful streams (Haskell's pipes package).

A Producer yields values, a Consumer awaits them, and a Pipe does both, all
while running the effects of an inner monad with lift. >-> connects them,
and runEffect runs the result once nothing is left to await or yield:

    from prelude.Pipes import operator >->
    import prelude.Pipes.Prelude as P

    @do
    async def pairs() -> Pipe[int, (int; int), T.Never]:
        x = await await_
        y = await await_
        await yield_((x, y))
        return pairs()

    runEffect(each(count()) >-> pairs() >-> P.take(2) >-> P.print)
    -- an IO action that prints (0,1) and then (2,3)

Streams are pull-based: nothing upstream runs until something downstream
awaits, and everything stops as soon as any stage finishes, so infinite
producers are fine. Memory use is constant, as is stack use when the inner
monad is stack-safe itself (like IO, State, or pure).

Haskell's Proxy type is bidirectional, and so is this one: request, respond,
+>> and >>~ also send a value upstream with each request. The type
parameters only cover the ordinary, downstream direction: a Proxy[A, B, R]
awaits As, yields Bs, and returns an R. Since a pipe that never awaits fits
wherever some As are on offer, a Producer is a Pipe, as in Haskell:
Producer[B, R] is Proxy[object, B, R], and Consumer[A, R] is
Proxy[A, T.Never, R]. The inner monad isn't part of the type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #35 (line in Coconut source)
    import typing as T  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    try:  #35 (line in Coconut source)
        T = _coconut.typing  #35 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #35 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #35 (line in Coconut source)
from copy import copy as _copy  #36 (line in Coconut source)
from itertools import tee as _tee  #37 (line in Coconut source)

from prelude.base.types import Unit  #39 (line in Coconut source)
from prelude.base.types import Just  #39 (line in Coconut source)
from prelude.base.types import Either  #39 (line in Coconut source)
from prelude.base.types import Left  #39 (line in Coconut source)
from prelude.base.types import Right  #39 (line in Coconut source)
from prelude.base.classes import Monadic  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.classes import pure  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.classes import bind  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.classes import asTypeOf  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.classes import Pure  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.classes import lift  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.classes import liftIO  # NOQA (re-exported)  #40 (line in Coconut source)
from prelude.base.foldable import toList  #41 (line in Coconut source)
from prelude.Control.Monad import forever  #42 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  # NOQA (re-exported)  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #44 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #44 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #79 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Proxy: 'Proxy[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #47 (line in Coconut source)
class _coconut_union_Proxy(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #47 (line in Coconut source)
    """
    data Proxy a' a b' b m r
    -- a Monad, MonadTrans, MonadIO, and MonadFail (in the inner monad);
    --  build one from yield_, await_, each, lift, and the functions below
    """  #52 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Proxy[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Proxy[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('_Return', '_Action', '_Request', '_Respond', '_Under', '_Resume')  #47 (line in Coconut source)

    @staticmethod  #61 (line in Coconut source)
    def __pure__(x: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #62 (line in Coconut source)
        return _Return(x)  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __lift__(m: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #65 (line in Coconut source)
        return _Action(m)  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #68 (line in Coconut source)
        return _Action(liftIO(io))  #68 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    def __fail__(msg: str) -> Proxy[T.Any, T.Any, T.Any]:  #71 (line in Coconut source)
        from prelude.base.classes import fail  #72 (line in Coconut source)
        return _Action(fail(msg))  #73 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_C_0]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_0]:  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)
        return _Under(self, _Then(_coconut_base_compose(func, (_Return, 0, False))))  #75 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Proxy[T.Any, T.Any, _coconut_typevar_C_1]]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_1]:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
        return _Under(self, _Then(func))  #77 (line in Coconut source)


    def after(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], source: Proxy[_coconut_typevar_X_0, _coconut_typevar_A_0, _coconut_typevar_S_0]) -> Proxy[_coconut_typevar_X_0, _coconut_typevar_B_0, _coconut.typing.Union[_coconut_typevar_R_0, _coconut_typevar_S_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
        """p.after(source) = source >-> p"""  #80 (line in Coconut source)
        return _Under(self, _Upstream(const(source)))  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __hoist__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #83 (line in Coconut source)
        return _coconut_tail_call_of(through)(nat, _coconut_lambda_partial(proceed, ident, lambda p: p.__hoist__(nat)), self)  #84 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
        return "<Proxy>"  #86 (line in Coconut source)


# The context that a proxy runs in is a cons list of frames, innermost first.
#  A request or a respond looks outwards for the first frame that handles it,
#  capturing the frames it passes, and _Resume reinstates those when the
#  handler gives back a value. So connecting pipes, and replacing their yields
#  or awaits (for_ and feed), are all just frames.

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Proxy'))(_coconut_union_Proxy)  #47 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #53 (line in Coconut source)
        __match_args__ = ('x',)  #53 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Return[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def x(self) -> 'T.Any':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.typing.NamedTuple("_Return", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #53 (line in Coconut source)
        __slots__ = ()  #53 (line in Coconut source)
class _Return(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('x',)  #53 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        x: T.Any  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #53 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #54 (line in Coconut source)
        __match_args__ = ('m',)  #54 (line in Coconut source)
        def __new__(cls, m: 'T.Any') -> '_Action[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def m(self) -> 'T.Any':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.NamedTuple("_Action", [("m", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class _Action(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('m',)  #54 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        m: T.Any  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #54 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_fields__Request(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #55 (line in Coconut source)
        __match_args__ = ('x',)  #55 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Request[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def x(self) -> 'T.Any':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields__Request(_coconut.typing.NamedTuple("_Request", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #55 (line in Coconut source)
        __slots__ = ()  #55 (line in Coconut source)
class _Request(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('x',)  #55 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        x: T.Any  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #55 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_fields__Respond(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #56 (line in Coconut source)
        __match_args__ = ('x',)  #56 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Respond[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def x(self) -> 'T.Any':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields__Respond(_coconut.typing.NamedTuple("_Respond", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class _Respond(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('x',)  #56 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        x: T.Any  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #56 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.typing.Tuple['T.Any', '_Frame'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #57 (line in Coconut source)
        __match_args__ = ('p', 'frame')  #57 (line in Coconut source)
        def __new__(cls, p: 'T.Any', frame: '_Frame') -> '_Under[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def p(self) -> 'T.Any':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def frame(self) -> '_Frame':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.typing.NamedTuple("_Under", [("p", 'T.Any'), ("frame", '_Frame')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #57 (line in Coconut source)
        __slots__ = ()  #57 (line in Coconut source)
class _Under(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('p', 'frame')  #57 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        p: T.Any  #57 (line in Coconut source)
        frame: _Frame  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, frame,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'frame'))  #57 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #58 (line in Coconut source)
        __match_args__ = ('captured', 'x')  #58 (line in Coconut source)
        def __new__(cls, captured: 'T.Any', x: 'T.Any') -> '_Resume[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def captured(self) -> 'T.Any':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def x(self) -> 'T.Any':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.typing.NamedTuple("_Resume", [("captured", 'T.Any'), ("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class _Resume(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('captured', 'x')  #58 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        captured: T.Any  #58 (line in Coconut source)
        x: T.Any  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captured, x,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captured', 'x'))  #58 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    Proxy = _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]]  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_Proxy.__union_variants__ = (_Return, _Action, _Request, _Respond, _Under, _Resume)  #47 (line in Coconut source)
    _coconut_union_Proxy.__union__ = _coconut_union_Proxy  #47 (line in Coconut source)
    Proxy = _coconut_union_Proxy  #47 (line in Coconut source)

class _coconut_union__Frame(_coconut.union_base):  #94 (line in Coconut source)
    """What to do with the result, the requests, or the responds of a proxy."""  #95 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    if TYPE_CHECKING:  #94 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Then], _coconut.typing.Type[_Upstream], _coconut.typing.Type[_Downstream], _coconut.typing.Type[_For], _coconut.typing.Type[_Feed], _coconut.typing.Type[_Step], _coconut.typing.Type[_Fold], _coconut.typing.Type[_FoldM]], ...]]'  #94 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #94 (line in Coconut source)
    else:  #94 (line in Coconut source)
        _coconut_union_variants = ('_Then', '_Upstream', '_Downstream', '_For', '_Feed', '_Step', '_Fold', '_FoldM')  #94 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #94 (line in Coconut source)
class _Then(_coconut_union__Frame, _coconut.typing.NamedTuple("_Then", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('func',)  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #96 (line in Coconut source)
class _Upstream(_coconut_union__Frame, _coconut.typing.NamedTuple("_Upstream", [("serve", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('serve',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        serve: _coconut.typing.Callable[[T.Any], T.Any]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (serve,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('serve',))  #97 (line in Coconut source)
class _Downstream(_coconut_union__Frame, _coconut.typing.NamedTuple("_Downstream", [("receive", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('receive',)  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        receive: _coconut.typing.Callable[[T.Any], T.Any]  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (receive,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('receive',))  #98 (line in Coconut source)
class _For(_coconut_union__Frame, _coconut.typing.NamedTuple("_For", [("body", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('body',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        body: _coconut.typing.Callable[[T.Any], T.Any]  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #99 (line in Coconut source)
class _Feed(_coconut_union__Frame, _coconut.typing.NamedTuple("_Feed", [("source", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('source',)  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        source: _coconut.typing.Callable[[T.Any], T.Any]  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source',))  #100 (line in Coconut source)
class _Step(_coconut_union__Frame, _coconut.collections.namedtuple("_Step", ()), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ()  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)

class _Fold(_coconut_union__Frame, _coconut.typing.NamedTuple("_Fold", [("step", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]'), ("acc", 'T.Any')]), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('step', 'acc')  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #102 (line in Coconut source)
        acc: T.Any  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, acc,) = _coconut.data_field_getters(2)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'acc'))  #102 (line in Coconut source)
class _FoldM(_coconut_union__Frame, _coconut.typing.NamedTuple("_FoldM", [("step", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]'), ("acc", 'T.Any')]), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('step', 'acc')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #103 (line in Coconut source)
        acc: T.Any  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, acc,) = _coconut.data_field_getters(2)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'acc'))  #103 (line in Coconut source)


if TYPE_CHECKING:  #94 (line in Coconut source)
    _Frame = _Then | _Upstream | _Downstream | _For | _Feed | _Step | _Fold | _FoldM  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_Then, _Upstream, _Downstream, _For, _Feed, _Step, _Fold, _FoldM)  #94 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #94 (line in Coconut source)
    _Frame = _coconut_union__Frame  #94 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #106 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #106 (line in Coconut source)
class _coconut_union_Stepped(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #106 (line in Coconut source)
    """
    How far a proxy got before it did something (what step returns):
    finished with a result, awaited (or requested) with x, or yielded x; the
    last two come with how to go on from there.
    """  #111 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #106 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        _coconut_union_variants = ('Finished', 'Awaited', 'Yielded')  #106 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Stepped'))(_coconut_union_Stepped)  #106 (line in Coconut source)
if TYPE_CHECKING:  #112 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.typing.Tuple['_coconut_typevar_R_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #112 (line in Coconut source)
        __match_args__ = ('result',)  #112 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_R_1') -> 'Finished[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_R_1]':  #112 (line in Coconut source)
            raise _coconut.NotImplementedError()  #112 (line in Coconut source)
        @_coconut.property  #112 (line in Coconut source)
        def result(self) -> '_coconut_typevar_R_1':  #112 (line in Coconut source)
            raise _coconut.NotImplementedError()  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.typing.NamedTuple("Finished", [("result", '_coconut_typevar_R_1')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #112 (line in Coconut source)
        __slots__ = ()  #112 (line in Coconut source)
class Finished(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Finished[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('result',)  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        result: _coconut_typevar_R_1  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #112 (line in Coconut source)
if TYPE_CHECKING:  #113 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #113 (line in Coconut source)
        __match_args__ = ('x', 'resume')  #113 (line in Coconut source)
        def __new__(cls, x: 'T.Any', resume: '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'):  #113 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #113 (line in Coconut source)
        @_coconut.property  #113 (line in Coconut source)
        def x(self) -> 'T.Any':  #113 (line in Coconut source)
            raise _coconut.NotImplementedError()  #113 (line in Coconut source)
        @_coconut.property  #113 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]':  #113 (line in Coconut source)
            raise _coconut.NotImplementedError()  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.typing.NamedTuple("Awaited", [("x", 'T.Any'), ("resume", '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #113 (line in Coconut source)
        __slots__ = ()  #113 (line in Coconut source)
class Awaited(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Awaited[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('x', 'resume')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        x: T.Any  #113 (line in Coconut source)
        resume: _coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, resume,) = _coconut.data_field_getters(2)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'resume'))  #113 (line in Coconut source)
if TYPE_CHECKING:  #114 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.typing.Tuple['_coconut_typevar_B_1', '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #114 (line in Coconut source)
        __match_args__ = ('x', 'resume')  #114 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_B_1', resume: '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'):  #114 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def x(self) -> '_coconut_typevar_B_1':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.typing.NamedTuple("Yielded", [("x", '_coconut_typevar_B_1'), ("resume", '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #114 (line in Coconut source)
        __slots__ = ()  #114 (line in Coconut source)
class Yielded(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Yielded[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('x', 'resume')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        x: _coconut_typevar_B_1  #114 (line in Coconut source)
        resume: _coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, resume,) = _coconut.data_field_getters(2)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'resume'))  #114 (line in Coconut source)


#: Effect m r: neither awaits nor yields, so runEffect can run it
if TYPE_CHECKING:  #106 (line in Coconut source)
    Stepped = _coconut.typing.Union[Finished[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], Awaited[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], Yielded[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    _coconut_union_Stepped.__union_variants__ = (Finished, Awaited, Yielded)  #106 (line in Coconut source)
    _coconut_union_Stepped.__union__ = _coconut_union_Stepped  #106 (line in Coconut source)
    Stepped = _coconut_union_Stepped  #106 (line in Coconut source)

_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #118 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    Effect = _coconut.TypeAliasType("Effect", 'Proxy[object, T.Never, _coconut_typevar_R_2]', type_params=(_coconut_typevar_R_2,))  # type: _coconut.typing.TypeAlias  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    Effect = _coconut_type_alias('Effect', 'Proxy[object, T.Never, _coconut_typevar_R_2]', _coconut.globals(), None, None, (_coconut_typevar_R_2,))  #118 (line in Coconut source)

#: Producer b m r: yields Bs
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #120 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #120 (line in Coconut source)
if TYPE_CHECKING:  #120 (line in Coconut source)
    Producer = _coconut.TypeAliasType("Producer", 'Proxy[object, _coconut_typevar_B_2, _coconut_typevar_R_3]', type_params=(_coconut_typevar_B_2, _coconut_typevar_R_3,))  # type: _coconut.typing.TypeAlias  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    Producer = _coconut_type_alias('Producer', 'Proxy[object, _coconut_typevar_B_2, _coconut_typevar_R_3]', _coconut.globals(), None, None, (_coconut_typevar_B_2, _coconut_typevar_R_3,))  #120 (line in Coconut source)

#: Consumer a m r: awaits As
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #122 (line in Coconut source)
_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #122 (line in Coconut source)
if TYPE_CHECKING:  #122 (line in Coconut source)
    Consumer = _coconut.TypeAliasType("Consumer", 'Proxy[_coconut_typevar_A_2, T.Never, _coconut_typevar_R_4]', type_params=(_coconut_typevar_A_2, _coconut_typevar_R_4,))  # type: _coconut.typing.TypeAlias  #122 (line in Coconut source)
else:  #122 (line in Coconut source)
    Consumer = _coconut_type_alias('Consumer', 'Proxy[_coconut_typevar_A_2, T.Never, _coconut_typevar_R_4]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_R_4,))  #122 (line in Coconut source)

#: Pipe a b m r: awaits As and yields Bs
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #124 (line in Coconut source)
if TYPE_CHECKING:  #124 (line in Coconut source)
    Pipe = _coconut.TypeAliasType("Pipe", 'Proxy[_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5]', type_params=(_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5,))  # type: _coconut.typing.TypeAlias  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    Pipe = _coconut_type_alias('Pipe', 'Proxy[_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5]', _coconut.globals(), None, None, (_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5,))  #124 (line in Coconut source)



@_coconut_tco  #127 (line in Coconut source)
def asProxy(p: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #127 (line in Coconut source)
    """
    asProxy :: Proxy a' a b' b m r -> Proxy a' a b' b m r
    -- resolves placeholders like pure(x) and lift(m) to Proxy
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _Return(None))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asProxy)  #127 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _run(p: Proxy[T.Any, T.Any, T.Any], frames: T.Any) -> T.Any:  #135 (line in Coconut source)
    """Run p in the given frames, as an action of the inner monad."""  #136 (line in Coconut source)
    while True:  #135 (line in Coconut source)
        _coconut_case_match_to_0 = p  #136 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #138 (line in Coconut source)
        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #138 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #138 (line in Coconut source)
            x = _coconut_sentinel  #138 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #138 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #138 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #138 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #138 (line in Coconut source)
                _coconut_case_match_check_0 = True  #138 (line in Coconut source)
        if _coconut_case_match_check_0:  #138 (line in Coconut source)
            x = _coconut_match_set_name_x  #138 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #138 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #139 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #140 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #140 (line in Coconut source)
                _coconut_match_set_name_frame = _coconut_sentinel  #140 (line in Coconut source)
                inner = _coconut_sentinel  #140 (line in Coconut source)
                frame = _coconut_sentinel  #140 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Under):  #140 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Under, '_Under', 2)  #140 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #140 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #140 (line in Coconut source)
                    _coconut_match_set_name_frame = _coconut_match_temp_1[1]  #140 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #140 (line in Coconut source)
            if _coconut_case_match_check_0:  #140 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #140 (line in Coconut source)
                frame = _coconut_match_set_name_frame  #140 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
                try:  #141 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #141 (line in Coconut source)
                except _coconut.NameError:  #141 (line in Coconut source)
                    _coconut_tre_check_0 = False  #141 (line in Coconut source)
                if _coconut_tre_check_0:  #141 (line in Coconut source)
                    (p, frames,) = (asProxy(inner), (frame, frames),)  #141 (line in Coconut source)
                    continue  #141 (line in Coconut source)
                else:  #141 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asProxy(inner), (frame, frames))  #141 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #142 (line in Coconut source)
                _coconut_match_set_name_captured = _coconut_sentinel  #142 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #142 (line in Coconut source)
                captured = _coconut_sentinel  #142 (line in Coconut source)
                value = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Resume):  #142 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Resume, '_Resume', 2)  #142 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #142 (line in Coconut source)
                    _coconut_match_set_name_captured = _coconut_match_temp_2[0]  #142 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_2[1]  #142 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #142 (line in Coconut source)
            if _coconut_case_match_check_0:  #142 (line in Coconut source)
                captured = _coconut_match_set_name_captured  #142 (line in Coconut source)
                value = _coconut_match_set_name_value  #142 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #142 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(value, captured, frames)  #143 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #144 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #144 (line in Coconut source)
                result = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Action):  #144 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #144 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #144 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3[0]  #144 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Pure):  #144 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #144 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_5[0]  #144 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_case_match_check_0:  #144 (line in Coconut source)
                result = _coconut_match_set_name_result  #144 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
                return _coconut_tail_call_of(_return)(result, frames)  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #146 (line in Coconut source)
                m = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Action):  #146 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #146 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #146 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_6[0]  #146 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_case_match_check_0:  #146 (line in Coconut source)
                m = _coconut_match_set_name_m  #146 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
                return _coconut_tail_call_of((bind))(m, (lambda y: _return(y, frames)))  #147 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #149 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_sentinel  #149 (line in Coconut source)
                sent = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Request):  #149 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Request, '_Request', 1)  #149 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #149 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_7[0]  #149 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_case_match_check_0:  #149 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #149 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
                return _coconut_tail_call_of(_request)(sent, frames, ())  #150 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_sentinel  #151 (line in Coconut source)
                sent = _coconut_sentinel  #151 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Respond):  #151 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Respond, '_Respond', 1)  #151 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #151 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_8[0]  #151 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_case_match_check_0:  #151 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #151 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
                return _coconut_tail_call_of(_respond)(sent, frames, ())  #152 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                try: assert not _coconut.isinstance(p, (_Return, _Under, _Resume, _Action, _Request, _Respond))  #154 (line in Coconut source)
                finally: pass  #154 (line in Coconut source)
            raise TypeError(f"not a proxy (use lift(m) for an action of the inner monad): {p!r}")  #155 (line in Coconut source)
        return None  #135 (line in Coconut source)

_coconut_recursive_func_0 = _run  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #135 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _return(x: T.Any, frames: T.Any) -> T.Any:  #158 (line in Coconut source)
    """Run the frames after the proxy inside them has returned x."""  #159 (line in Coconut source)
    while True:  #158 (line in Coconut source)
        if not frames:  #160 (line in Coconut source)
            return _coconut_tail_call_of(pure)(x)  #161 (line in Coconut source)
        frame, rest = frames  #162 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #163 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #164 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #164 (line in Coconut source)
            func = _coconut_sentinel  #164 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Then):  #164 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Then and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Then, '_Then', 1)  #164 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #164 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9[0]  #164 (line in Coconut source)
                _coconut_case_match_check_1 = True  #164 (line in Coconut source)
        if _coconut_case_match_check_1:  #164 (line in Coconut source)
            func = _coconut_match_set_name_func  #164 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #164 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asProxy(func(x)), rest)  #165 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #166 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Step):  #166 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Step and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _Step, '_Step', 0)  #166 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #166 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #166 (line in Coconut source)
                try:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #167 (line in Coconut source)
                except _coconut.NameError:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = False  #167 (line in Coconut source)
                if _coconut_tre_check_0:  #167 (line in Coconut source)
                    (x, frames,) = (Finished(x), rest,)  #167 (line in Coconut source)
                    continue  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    return _coconut_tail_call_of(_return)(Finished(x), rest)  #167 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #168 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #168 (line in Coconut source)
                acc = _coconut_sentinel  #168 (line in Coconut source)
            _coconut_case_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_case_match_check_1:  #168 (line in Coconut source)
                _coconut_case_match_check_1 = False  #168 (line in Coconut source)
                if not _coconut_case_match_check_1:  #168 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _Fold):  #168 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Fold and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Fold, '_Fold', 2)  #168 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #168 (line in Coconut source)
                            _coconut_match_set_name_acc = _coconut_match_temp_11[1]  #168 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #168 (line in Coconut source)
                    if _coconut_case_match_check_1:  #168 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #168 (line in Coconut source)

                if not _coconut_case_match_check_1:  #168 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _FoldM):  #168 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _FoldM and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _FoldM, '_FoldM', 2)  #168 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #168 (line in Coconut source)
                            _coconut_match_set_name_acc = _coconut_match_temp_12[1]  #168 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #168 (line in Coconut source)
                    if _coconut_case_match_check_1:  #168 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #168 (line in Coconut source)


            if _coconut_case_match_check_1 is True:  #168 (line in Coconut source)
                try:  #169 (line in Coconut source)
                    _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #169 (line in Coconut source)
                except _coconut.NameError:  #169 (line in Coconut source)
                    _coconut_tre_check_0 = False  #169 (line in Coconut source)
                if _coconut_tre_check_0:  #169 (line in Coconut source)
                    (x, frames,) = ((acc, x), rest,)  #169 (line in Coconut source)
                    continue  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    return _coconut_tail_call_of(_return)((acc, x), rest)  #169 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #170 (line in Coconut source)
            try:  #171 (line in Coconut source)
                _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #171 (line in Coconut source)
            except _coconut.NameError:  #171 (line in Coconut source)
                _coconut_tre_check_0 = False  #171 (line in Coconut source)
            if _coconut_tre_check_0:  #171 (line in Coconut source)
                (x, frames,) = (x, rest,)  #171 (line in Coconut source)
                continue  #171 (line in Coconut source)
            else:  #171 (line in Coconut source)
                return _coconut_tail_call_of(_return)(x, rest)  #171 (line in Coconut source)

        return None  #158 (line in Coconut source)

_coconut_recursive_func_1 = _return  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_return)  #158 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def _reinstate(x: T.Any, captured: T.Any, frames: T.Any) -> T.Any:  #174 (line in Coconut source)
    """Return x to the captured frames (outermost first), put back around frames."""  #175 (line in Coconut source)
    while True:  #174 (line in Coconut source)
        if not captured:  #176 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #177 (line in Coconut source)
        frame, rest = captured  #178 (line in Coconut source)
        try:  #179 (line in Coconut source)
            _coconut_tre_check_0 = _reinstate is _coconut_recursive_func_2  #179 (line in Coconut source)
        except _coconut.NameError:  #179 (line in Coconut source)
            _coconut_tre_check_0 = False  #179 (line in Coconut source)
        if _coconut_tre_check_0:  #179 (line in Coconut source)
            (x, captured, frames,) = (x, rest, (frame, frames),)  #179 (line in Coconut source)
            continue  #179 (line in Coconut source)
        else:  #179 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)(x, rest, (frame, frames))  #179 (line in Coconut source)
        return None  #174 (line in Coconut source)






_coconut_recursive_func_2 = _reinstate  #174 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reinstate)  #174 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _request(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #186 (line in Coconut source)
    while True:  #186 (line in Coconut source)
        if not frames:  #187 (line in Coconut source)
            raise TypeError("runEffect: the proxy still awaits")  #188 (line in Coconut source)
        frame, rest = frames  #189 (line in Coconut source)
        _coconut_case_match_to_2 = frame  #190 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #191 (line in Coconut source)
        if TYPE_CHECKING:  #191 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #191 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Then):  #191 (line in Coconut source)
            _coconut_case_match_check_2 = True  #191 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                try: assert _coconut.isinstance(frame, _Then)  #191 (line in Coconut source)
                finally: pass  #191 (line in Coconut source)
            try:  #192 (line in Coconut source)
                _coconut_tre_check_0 = _request is _coconut_recursive_func_3  #192 (line in Coconut source)
            except _coconut.NameError:  #192 (line in Coconut source)
                _coconut_tre_check_0 = False  #192 (line in Coconut source)
            if _coconut_tre_check_0:  #192 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #192 (line in Coconut source)
                continue  #192 (line in Coconut source)
            else:  #192 (line in Coconut source)
                return _coconut_tail_call_of(_request)(x, rest, (frame, captured))  #192 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #194 (line in Coconut source)
                _coconut_match_set_name_serve = _coconut_sentinel  #194 (line in Coconut source)
                serve = _coconut_sentinel  #194 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Upstream):  #194 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Upstream and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Upstream, '_Upstream', 1)  #194 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #194 (line in Coconut source)
                    _coconut_match_set_name_serve = _coconut_match_temp_13[0]  #194 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #194 (line in Coconut source)
            if _coconut_case_match_check_2:  #194 (line in Coconut source)
                serve = _coconut_match_set_name_serve  #194 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #194 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(serve(x)), (_Downstream(_coconut_partial(_Resume, captured)), rest))  #195 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #196 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Then, _Upstream))  #196 (line in Coconut source)
                finally: pass  #196 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #196 (line in Coconut source)
                source = _coconut_sentinel  #196 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Feed):  #196 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Feed and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Feed, '_Feed', 1)  #196 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #196 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_14[0]  #196 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_case_match_check_2:  #196 (line in Coconut source)
                source = _coconut_match_set_name_source  #196 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #196 (line in Coconut source)
                if TYPE_CHECKING:  #196 (line in Coconut source)
                    try: assert _coconut.isinstance(frame, _Feed)  #196 (line in Coconut source)
                    finally: pass  #196 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(source(x)), (_Then(lambda y: _Under(_Resume(captured, y), frame)), rest))  #197 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #199 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Step):  #199 (line in Coconut source)
                _coconut_case_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #199 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Awaited(x, _coconut_partial(_Resume, captured)), rest)  #200 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Feed, _Step))  #202 (line in Coconut source)
                finally: pass  #202 (line in Coconut source)
            return _coconut_tail_call_of(_request)(x, rest, (frame, captured))  #203 (line in Coconut source)
        return None  #186 (line in Coconut source)

_coconut_recursive_func_3 = _request  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #186 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _respond(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #206 (line in Coconut source)
    while True:  #206 (line in Coconut source)
        if not frames:  #207 (line in Coconut source)
            raise TypeError("runEffect: the proxy still yields")  #208 (line in Coconut source)
        frame, rest = frames  #209 (line in Coconut source)
        _coconut_case_match_to_3 = frame  #210 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #211 (line in Coconut source)
        if TYPE_CHECKING:  #211 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #211 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Then):  #211 (line in Coconut source)
            _coconut_case_match_check_3 = True  #211 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                try: assert _coconut.isinstance(frame, _Then)  #211 (line in Coconut source)
                finally: pass  #211 (line in Coconut source)
            try:  #212 (line in Coconut source)
                _coconut_tre_check_0 = _respond is _coconut_recursive_func_4  #212 (line in Coconut source)
            except _coconut.NameError:  #212 (line in Coconut source)
                _coconut_tre_check_0 = False  #212 (line in Coconut source)
            if _coconut_tre_check_0:  #212 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #212 (line in Coconut source)
                continue  #212 (line in Coconut source)
            else:  #212 (line in Coconut source)
                return _coconut_tail_call_of(_respond)(x, rest, (frame, captured))  #212 (line in Coconut source)


        if _coconut_case_match_check_3 is False:  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #214 (line in Coconut source)
                _coconut_match_set_name_receive = _coconut_sentinel  #214 (line in Coconut source)
                receive = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Downstream):  #214 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Downstream and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _Downstream, '_Downstream', 1)  #214 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #214 (line in Coconut source)
                    _coconut_match_set_name_receive = _coconut_match_temp_15[0]  #214 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #214 (line in Coconut source)
            if _coconut_case_match_check_3:  #214 (line in Coconut source)
                receive = _coconut_match_set_name_receive  #214 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #214 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(receive(x)), (_Upstream(_coconut_partial(_Resume, captured)), rest))  #215 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #216 (line in Coconut source)
            if TYPE_CHECKING:  #216 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #216 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_Then, _Downstream))  #216 (line in Coconut source)
                finally: pass  #216 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #216 (line in Coconut source)
                body = _coconut_sentinel  #216 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _For):  #216 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _For and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _For, '_For', 1)  #216 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #216 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_16[0]  #216 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #216 (line in Coconut source)
            if _coconut_case_match_check_3:  #216 (line in Coconut source)
                body = _coconut_match_set_name_body  #216 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #216 (line in Coconut source)
                if TYPE_CHECKING:  #216 (line in Coconut source)
                    try: assert _coconut.isinstance(frame, _For)  #216 (line in Coconut source)
                    finally: pass  #216 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(body(x)), (_Then(lambda y: _Under(_Resume(captured, y), frame)), rest))  #217 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #218 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #218 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #218 (line in Coconut source)
                func = _coconut_sentinel  #218 (line in Coconut source)
                acc = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Fold):  #218 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Fold and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Fold, '_Fold', 2)  #218 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #218 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_17[0]  #218 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_17[1]  #218 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #218 (line in Coconut source)
            if _coconut_case_match_check_3:  #218 (line in Coconut source)
                func = _coconut_match_set_name_func  #218 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #218 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #218 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)((), captured, (_Fold(func, func(acc, x)), rest))  #219 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #220 (line in Coconut source)
                _coconut_match_set_name_funcM = _coconut_sentinel  #220 (line in Coconut source)
                _coconut_match_set_name_accM = _coconut_sentinel  #220 (line in Coconut source)
                funcM = _coconut_sentinel  #220 (line in Coconut source)
                accM = _coconut_sentinel  #220 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _FoldM):  #220 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _FoldM and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _FoldM, '_FoldM', 2)  #220 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #220 (line in Coconut source)
                    _coconut_match_set_name_funcM = _coconut_match_temp_18[0]  #220 (line in Coconut source)
                    _coconut_match_set_name_accM = _coconut_match_temp_18[1]  #220 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #220 (line in Coconut source)
            if _coconut_case_match_check_3:  #220 (line in Coconut source)
                funcM = _coconut_match_set_name_funcM  #220 (line in Coconut source)
                accM = _coconut_match_set_name_accM  #220 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #220 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #221 (line in Coconut source)
                    _Action(funcM(accM, x)),  #222 (line in Coconut source)
                    (_Then(lambda new_acc: _Under(_Resume(captured, ()), _FoldM(funcM, new_acc))), rest))  #223 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #226 (line in Coconut source)
            if TYPE_CHECKING:  #226 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #226 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Step):  #226 (line in Coconut source)
                _coconut_case_match_check_3 = True  #226 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #226 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Yielded(x, _coconut_partial(_Resume, captured)), rest)  #227 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                try: assert not _coconut.isinstance(frame, (_For, _Fold, _FoldM, _Step))  #229 (line in Coconut source)
                finally: pass  #229 (line in Coconut source)
            return _coconut_tail_call_of(_respond)(x, rest, (frame, captured))  #230 (line in Coconut source)
        return None  #206 (line in Coconut source)

_coconut_recursive_func_4 = _respond  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #206 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def runEffect(effect: Effect[T.Any]) -> T.Any:  #233 (line in Coconut source)
    """
    runEffect :: Monad m => Effect m r -> m r
    -- a TypeError if anything is still awaited or yielded
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asProxy(effect), ())  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEffect)  #233 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #241 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #241 (line in Coconut source)
_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #241 (line in Coconut source)

def step(p: Proxy[_coconut_typevar_A_4, _coconut_typevar_B_4, _coconut_typevar_R_6]) -> Proxy[T.Any, T.Any, Stepped[_coconut_typevar_A_4, _coconut_typevar_B_4, _coconut_typevar_R_6]]:  #241 (line in Coconut source)
    """
    step(p) runs p until it finishes, awaits, or yields. It's what to write a
    stage with when that stage has to look inside of another one, as
    Pipes.Prelude's tee and zip do.
    """  #246 (line in Coconut source)
    return _Under(p, _Step())  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #241 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def through(run: _coconut.typing.Callable[[T.Any], T.Any], go_on: _coconut.typing.Callable[[T.Any], T.Any], p: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #250 (line in Coconut source)
    """
    through(run, go_on, p) changes the monad that p runs in: p goes up to its
    next await or yield as one action of its own monad, which run turns into
    an action of another, and go_on makes the rest of the proxy from that
    action's result. It's what hoist and Pipes.Lift are made of.
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(run(runEffect(step(p)))), go_on)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #250 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    def proceed(done: _coconut.typing.Callable[[T.Any], T.Any], again: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]], stepped: Stepped[T.Any, T.Any, T.Any]) -> Proxy[T.Any, T.Any, T.Any]:  #260 (line in Coconut source)
        """
    proceed(done, again, stepped) is the proxy that goes on from stepped, by
    returning done(result), or by awaiting or yielding what it did and then
    going on with again(the rest of the proxy).
    """  #260 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #260 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(done: _coconut.typing.Callable[[T.Any], T.Any], again: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]], stepped: Stepped[T.Any, T.Any, T.Any]) -> None:  #260 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, Awaited) or _coconut.isinstance(stepped, Yielded):  #260 (line in Coconut source)
            pass  #260 (line in Coconut source)
        else:  #260 (line in Coconut source)
            _coconut.match_must_be_total(stepped)  #260 (line in Coconut source)

else:  #260 (line in Coconut source)
    @_coconut_tco  #260 (line in Coconut source)
    @_coconut_match_params('3 done, again, stepped', {"done": '_coconut.typing.Callable[[T.Any], T.Any]', "again": '_coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]]', "stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": 'Proxy[T.Any, T.Any, T.Any]'})  #265 (line in Coconut source)
    def proceed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)
        """
    proceed(done, again, stepped) is the proxy that goes on from stepped, by
    returning done(result), or by awaiting or yielding what it did and then
    going on with again(the rest of the proxy).
    """  #260 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #260 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

        if TYPE_CHECKING:  #260 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #260 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
        if not _coconut_match_check_0:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #269 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #269 (line in Coconut source)
                done = _coconut_sentinel  #269 (line in Coconut source)
                result = _coconut_sentinel  #269 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Finished):  #269 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Finished and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, Finished, 'Finished', 1)  #269 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_20[0]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_0 = True  #269 (line in Coconut source)
            if _coconut_match_check_0:  #269 (line in Coconut source)
                done = _coconut_match_set_name_done  #269 (line in Coconut source)
                result = _coconut_match_set_name_result  #269 (line in Coconut source)

                return _Return(done(result))  #269 (line in Coconut source)

        if not _coconut_match_check_0:  #270 (line in Coconut source)
            if TYPE_CHECKING:  #270 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #270 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_sentinel  #270 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #270 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #270 (line in Coconut source)
                again = _coconut_sentinel  #270 (line in Coconut source)
                x = _coconut_sentinel  #270 (line in Coconut source)
                resume = _coconut_sentinel  #270 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #270 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #270 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Awaited):  #270 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Awaited and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Awaited, 'Awaited', 2)  #270 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #270 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #270 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_22[1]  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_0 = True  #270 (line in Coconut source)
            if _coconut_match_check_0:  #270 (line in Coconut source)
                again = _coconut_match_set_name_again  #270 (line in Coconut source)
                x = _coconut_match_set_name_x  #270 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #270 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Request(x), (lambda y: again(resume(y))))  #270 (line in Coconut source)

        if not _coconut_match_check_0:  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #271 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_sentinel  #271 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #271 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #271 (line in Coconut source)
                again = _coconut_sentinel  #271 (line in Coconut source)
                x = _coconut_sentinel  #271 (line in Coconut source)
                resume = _coconut_sentinel  #271 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #271 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #271 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Yielded):  #271 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Yielded and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, Yielded, 'Yielded', 2)  #271 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #271 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #271 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_24[1]  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_0 = True  #271 (line in Coconut source)
            if _coconut_match_check_0:  #271 (line in Coconut source)
                again = _coconut_match_set_name_again  #271 (line in Coconut source)
                x = _coconut_match_set_name_x  #271 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #271 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Respond(x), (lambda y: again(resume(y))))  #271 (line in Coconut source)



        if _coconut_match_check_0 is False:  #260 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def proceed:', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)




_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #274 (line in Coconut source)
_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #274 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def next(p: Producer[_coconut_typevar_B_5, _coconut_typevar_R_7]) -> T.Any:  #274 (line in Coconut source)
    """
    next :: Monad m => Producer a m r -> m (Either r (a, Producer a m r))
    -- the first value and the rest of the producer, or its result
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)(_next(p))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next)  #274 (line in Coconut source)


_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #282 (line in Coconut source)
_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #282 (line in Coconut source)

def _next(p: Producer[_coconut_typevar_B_6, _coconut_typevar_R_8]) -> Proxy[T.Any, T.Any, Either[_coconut_typevar_R_8, (_coconut.typing.Tuple[_coconut_typevar_B_6, Producer[_coconut_typevar_B_6, _coconut_typevar_R_8]])]]:  #282 (line in Coconut source)
    return _Under(step(p), _Then(_coconut_base_compose(_as_either, (_Return, 0, False))))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #282 (line in Coconut source)


if TYPE_CHECKING:  #286 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #286 (line in Coconut source)
    _coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    def _as_either(stepped: Stepped[T.Any, _coconut_typevar_B_7, _coconut_typevar_R_9]) -> Either[_coconut_typevar_R_9, (_coconut.typing.Tuple[_coconut_typevar_B_7, Producer[_coconut_typevar_B_7, _coconut_typevar_R_9]])]:  #286 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #286 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(stepped: Stepped[T.Any, _coconut_typevar_B_7, _coconut_typevar_R_9]) -> None:  #286 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, Yielded) or _coconut.isinstance(stepped, Awaited):  #286 (line in Coconut source)
            pass  #286 (line in Coconut source)
        else:  #286 (line in Coconut source)
            _coconut.match_must_be_total(stepped)  #286 (line in Coconut source)

else:  #286 (line in Coconut source)
    @_coconut_tco  #286 (line in Coconut source)
    @_coconut_match_params('1 stepped')  #287 (line in Coconut source)
    def _as_either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #286 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #286 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #286 (line in Coconut source)

        if TYPE_CHECKING:  #286 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #286 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #286 (line in Coconut source)
        if not _coconut_match_check_1:  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #288 (line in Coconut source)
                result = _coconut_sentinel  #288 (line in Coconut source)
            if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Finished):  #288 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Finished and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, Finished, 'Finished', 1)  #288 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #288 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_26[0]  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_1 = True  #288 (line in Coconut source)
            if _coconut_match_check_1:  #288 (line in Coconut source)
                result = _coconut_match_set_name_result  #288 (line in Coconut source)

                return _coconut_tail_call_of(Left)(result)  #288 (line in Coconut source)

        if not _coconut_match_check_1:  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #289 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #289 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #289 (line in Coconut source)
                x = _coconut_sentinel  #289 (line in Coconut source)
                resume = _coconut_sentinel  #289 (line in Coconut source)
            if _coconut_match_args_len == 1:  #289 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #289 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Yielded):  #289 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Yielded and _coconut.len(_coconut_match_temp_27) == 2 else _coconut_match_data_fields(_coconut_match_temp_27, Yielded, 'Yielded', 2)  #289 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #289 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28[0]  #289 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_28[1]  #289 (line in Coconut source)
                        if not _coconut_match_kwargs:  #289 (line in Coconut source)
                            _coconut_match_check_1 = True  #289 (line in Coconut source)
            if _coconut_match_check_1:  #289 (line in Coconut source)
                x = _coconut_match_set_name_x  #289 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #289 (line in Coconut source)

                return _coconut_tail_call_of(Right)((x, resume(())))  #289 (line in Coconut source)

        if not _coconut_match_check_1:  #290 (line in Coconut source)
            if TYPE_CHECKING:  #290 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #290 (line in Coconut source)
            if _coconut_match_args_len == 1:  #290 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #290 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Awaited):  #290 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, Awaited, 'Awaited', 0, star=True)  #290 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #290 (line in Coconut source)
                        if not _coconut_match_kwargs:  #290 (line in Coconut source)
                            _coconut_match_check_1 = True  #290 (line in Coconut source)
            if _coconut_match_check_1:  #290 (line in Coconut source)

                raise TypeError("next: the producer awaits")  #291 (line in Coconut source)


# Making proxies:



        if _coconut_match_check_1 is False:  #286 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_either[B, R]:', _coconut_match_args, _coconut_match_kwargs)  #286 (line in Coconut source)




def request(x: T.Any) -> Proxy[T.Any, T.Never, T.Any]:  #297 (line in Coconut source)
    """
    request :: Monad m => a' -> Proxy a' a y' y m a
    -- sends x upstream and awaits the reply
    """  #301 (line in Coconut source)
    return _Request(x)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(request)  #297 (line in Coconut source)


_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #305 (line in Coconut source)

def respond(x: _coconut_typevar_B_8) -> Producer[_coconut_typevar_B_8, T.Any]:  #305 (line in Coconut source)
    """
    respond :: Monad m => b -> Proxy x' x b' b m b'
    -- sends x downstream and awaits the next request
    """  #309 (line in Coconut source)
    return _Respond(x)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #305 (line in Coconut source)


_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #313 (line in Coconut source)

def yield_(x: _coconut_typevar_B_9) -> Producer[_coconut_typevar_B_9, Unit]:  #313 (line in Coconut source)
    """
    yield :: Monad m => b -> Producer b m ()
    """  #316 (line in Coconut source)
    return _Respond(x)  #317 (line in Coconut source)


#: await :: Monad m => Consumer a m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #313 (line in Coconut source)


await_: Consumer[T.Any, T.Any] = _Request(())  #321 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #321 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _each(it: T.Any) -> Producer[T.Any, Unit]:  #324 (line in Coconut source)
# it is a tee object, which is never advanced itself, so that
#  every run of the producer starts from its beginning
    _coconut_match_to_0 = _copy(it)  #327 (line in Coconut source)
    _coconut_match_check_2 = False  #327 (line in Coconut source)
    if TYPE_CHECKING:  #327 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #327 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #327 (line in Coconut source)
        x = _coconut_sentinel  #327 (line in Coconut source)
        rest = _coconut_sentinel  #327 (line in Coconut source)
    if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable)):  #327 (line in Coconut source)
        _coconut_match_temp_31 = _coconut.iter(_coconut_match_to_0)  #327 (line in Coconut source)
        _coconut_match_temp_32 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_31, _coconut.slice(None, 1)))  #327 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_32) == 1:  #327 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_32[0]  #327 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_31  #327 (line in Coconut source)
            _coconut_match_check_2 = True  #327 (line in Coconut source)
    if _coconut_match_check_2:  #327 (line in Coconut source)
        x = _coconut_match_set_name_x  #327 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #327 (line in Coconut source)
    if _coconut_match_check_2:  #327 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_Respond(x), (lambda _: _each(_tee(rest, 1)[0])))  #328 (line in Coconut source)
    return _Return(())  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #324 (line in Coconut source)


_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def each(xs: _coconut.typing.Iterable[_coconut_typevar_B_10]) -> Producer[_coconut_typevar_B_10, Unit]:  #332 (line in Coconut source)
    """
    each :: (Monad m, Foldable f) => f a -> Producer' a m ()
    -- yields each element of any iterable, which can be infinite
    """  #336 (line in Coconut source)
    items = toList(xs)  #337 (line in Coconut source)
# (an iterator has to be kept from its beginning, for the next run)
    shared = _tee(items, 1)[0] if iter(items) is items else items  #339 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Return(()), (lambda _: _each(_tee(shared, 1)[0])))  #340 (line in Coconut source)


#: cat :: Monad m => Pipe a a m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(each)  #332 (line in Coconut source)


cat: Pipe[T.Any, T.Any, T.Never] = forever((bind)(await_, yield_))  #344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #344 (line in Coconut source)


# Connecting proxies:


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #350 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #350 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #350 (line in Coconut source)
_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #350 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def connect(source: Proxy[_coconut_typevar_A_5, _coconut_typevar_B_11, _coconut_typevar_R_10], sink: Proxy[_coconut_typevar_B_11, _coconut_typevar_C_2, _coconut_typevar_S_1]) -> Proxy[_coconut_typevar_A_5, _coconut_typevar_C_2, _coconut.typing.Union[_coconut_typevar_R_10, _coconut_typevar_S_1]]:  #350 (line in Coconut source)
    """
    (>->) :: Monad m => Proxy a' a () b m r -> Proxy () b c' c m r -> Proxy a' a c' c m r
    connect = (>->)
    -- everything that source yields is what sink awaits. Whichever finishes
    --  first decides the result, so here they can return different types
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(asProxy(sink).after)(source)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #350 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #360 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def connectFrom(sink: Proxy[_coconut_typevar_B_12, _coconut_typevar_C_3, _coconut_typevar_R_11], source: Proxy[_coconut_typevar_A_6, _coconut_typevar_B_12, _coconut_typevar_S_2]) -> Proxy[_coconut_typevar_A_6, _coconut_typevar_C_3, _coconut.typing.Union[_coconut_typevar_R_11, _coconut_typevar_S_2]]:  #360 (line in Coconut source)
    """
    (<-<) :: Monad m => Proxy () b c' c m r -> Proxy a' a () b m r -> Proxy a' a c' c m r
    connectFrom = (<-<)
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(connect)(source, sink)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectFrom)  #360 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #368 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #368 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #368 (line in Coconut source)
_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #368 (line in Coconut source)

def for_(p: Proxy[_coconut_typevar_A_7, _coconut_typevar_B_13, _coconut_typevar_R_12], body: _coconut.typing.Callable[[_coconut_typevar_B_13], Proxy[_coconut_typevar_A_7, _coconut_typevar_C_4, T.Any]]) -> Proxy[_coconut_typevar_A_7, _coconut_typevar_C_4, _coconut_typevar_R_12]:  #368 (line in Coconut source)
    """
    for :: Monad m => Proxy x' x b' b m a' -> (b -> Proxy x' x c' c m b') -> Proxy x' x c' c m a'
    for_ = (//>)
    -- replaces each yield_(x) in p with body(x)
    """  #373 (line in Coconut source)
    return _Under(p, _For(body))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #368 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #377 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #377 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #377 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #377 (line in Coconut source)

def yielding(func: _coconut.typing.Callable[[_coconut_typevar_A_8], Proxy[_coconut_typevar_D_0, _coconut_typevar_B_14, T.Any]], body: _coconut.typing.Callable[[_coconut_typevar_B_14], Proxy[_coconut_typevar_D_0, _coconut_typevar_C_5, T.Any]]) -> _coconut.typing.Callable[[_coconut_typevar_A_8], Proxy[_coconut_typevar_D_0, _coconut_typevar_C_5, T.Any]]:  #377 (line in Coconut source)
    """
    (~>) :: Monad m => (a -> Producer b m r) -> (b -> Producer c m ()) -> a -> Producer c m r
    yielding = (~>)
    -- for_ as the composition of functions that yield (yield_ is its identity)
    """  #382 (line in Coconut source)
    return lambda x: for_(func(x), body)  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yielding)  #377 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #386 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #386 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #386 (line in Coconut source)
_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #386 (line in Coconut source)

def feed(source: Proxy[_coconut_typevar_A_9, _coconut_typevar_C_6, _coconut_typevar_B_15], p: Proxy[_coconut_typevar_B_15, _coconut_typevar_C_6, _coconut_typevar_R_13]) -> Proxy[_coconut_typevar_A_9, _coconut_typevar_C_6, _coconut_typevar_R_13]:  #386 (line in Coconut source)
    """
    (>~) :: Monad m => Proxy a' a y' y m b -> Proxy () b y' y m c -> Proxy a' a y' y m c
    feed = (>~)
    -- replaces each await_ in p with source, whose result is the value
    """  #391 (line in Coconut source)
    return _Under(p, _Feed(const(source)))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed)  #386 (line in Coconut source)


def pull(serve: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]], client: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #395 (line in Coconut source)
    """
    (+>>) :: Monad m => (b' -> Proxy a' a b' b m r) -> Proxy b' b c' c m r -> Proxy a' a c' c m r
    pull = (+>>)
    -- runs client, sending its first request to serve, which responds and is
    --  given each later request as the result of its last respond
    """  #401 (line in Coconut source)
    return _Under(client, _Upstream(serve))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pull)  #395 (line in Coconut source)


def push(server: T.Any, receive: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]]) -> Proxy[T.Any, T.Any, T.Any]:  #405 (line in Coconut source)
    """
    (>>~) :: Monad m => Proxy a' a b' b m r -> (b -> Proxy b' b c' c m r) -> Proxy a' a c' c m r
    push = (>>~)
    -- like pull, but starting with server, whose first respond goes to receive
    """  #410 (line in Coconut source)
    return _Under(server, _Downstream(receive))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(push)  #405 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #414 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #414 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #414 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #414 (line in Coconut source)

@_coconut_tco  #414 (line in Coconut source)
def yieldingFrom(  #414 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut_typevar_B_16], Proxy[_coconut_typevar_D_1, _coconut_typevar_C_7, T.Any]], func: _coconut.typing.Callable[[_coconut_typevar_A_10], Proxy[_coconut_typevar_D_1, _coconut_typevar_B_16, T.Any]]) -> _coconut.typing.Callable[[_coconut_typevar_A_10],  #415 (line in Coconut source)
    Proxy[_coconut_typevar_D_1, _coconut_typevar_C_7, T.Any]]:  #416 (line in Coconut source)
    """
    (<~) :: Monad m => (b -> Producer c m ()) -> (a -> Producer b m r) -> a -> Producer c m r
    yieldingFrom = (<~)
    """  #420 (line in Coconut source)
    return _coconut_tail_call_of(yielding)(func, body)  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yieldingFrom)  #414 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #424 (line in Coconut source)
_coconut_typevar_B_17 = _coconut.typing.TypeVar("_coconut_typevar_B_17", infer_variance=True)  #424 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #424 (line in Coconut source)
_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #424 (line in Coconut source)

@_coconut_tco  #424 (line in Coconut source)
def feedFrom(p: Proxy[_coconut_typevar_B_17, _coconut_typevar_C_8, _coconut_typevar_R_14], source: Proxy[_coconut_typevar_A_11, _coconut_typevar_C_8, _coconut_typevar_B_17]) -> Proxy[_coconut_typevar_A_11, _coconut_typevar_C_8, _coconut_typevar_R_14]:  #424 (line in Coconut source)
    """
    (~<) :: Monad m => Proxy () b y' y m c -> Proxy a' a y' y m b -> Proxy a' a y' y m c
    feedFrom = (~<)
    """  #428 (line in Coconut source)
    return _coconut_tail_call_of(feed)(source, p)  #429 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(feedFrom)  #424 (line in Coconut source)


_coconut_op_U3e_U2d_U3e = connect  #441 (line in Coconut source)
_coconut_op_U3c_U2d_U3c = connectFrom  #442 (line in Coconut source)
_coconut_op_U7e_U3e = yielding  #443 (line in Coconut source)
_coconut_op_U3e_U7e = feed  #444 (line in Coconut source)
_coconut_op_U3c_U7e = yieldingFrom  #445 (line in Coconut source)
_coconut_op_U7e_U3c = feedFrom  #446 (line in Coconut source)
_coconut_op_U2b_U3e_U3e = pull  #447 (line in Coconut source)
_coconut_op_U3e_U3e_U7e = push  #448 (line in Coconut source)


# ListT:


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #454 (line in Coconut source)
_coconut_typevar_B_18 = _coconut.typing.TypeVar("_coconut_typevar_B_18", infer_variance=True)  #480 (line in Coconut source)
_coconut_typevar_B_19 = _coconut.typing.TypeVar("_coconut_typevar_B_19", infer_variance=True)  #482 (line in Coconut source)
_coconut_typevar_B_20 = _coconut.typing.TypeVar("_coconut_typevar_B_20", infer_variance=True)  #485 (line in Coconut source)
_coconut_typevar_B_21 = _coconut.typing.TypeVar("_coconut_typevar_B_21", infer_variance=True)  #488 (line in Coconut source)
if TYPE_CHECKING:  #454 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.typing.Tuple['Producer[_coconut_typevar_A_12, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_12]):  #454 (line in Coconut source)
        __match_args__ = ('enumerate',)  #454 (line in Coconut source)
        def __new__(cls, enumerate: 'Producer[_coconut_typevar_A_12, T.Any]'):  #454 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #454 (line in Coconut source)
        @_coconut.property  #454 (line in Coconut source)
        def enumerate(self) -> 'Producer[_coconut_typevar_A_12, T.Any]':  #454 (line in Coconut source)
            raise _coconut.NotImplementedError()  #454 (line in Coconut source)
else:  #454 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.typing.NamedTuple("ListT", [("enumerate", 'Producer[_coconut_typevar_A_12, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_12]):  #454 (line in Coconut source)
        __slots__ = ()  #454 (line in Coconut source)
class ListT(_coconut_data_fields_ListT[_coconut_typevar_A_12], Monadic[_coconut_typevar_A_12], _coconut.typing.Generic[_coconut_typevar_A_12]):  #454 (line in Coconut source)
    """
    newtype ListT m a = Select {enumerate :: Producer a m ()}
    -- the list monad with effects: a stream of the results of a search,
    --  where bind runs the rest of the block for every element. Build one
    --  from a producer (ListT(each(xs))), and get back to a producer with
    --  its enumerate field
    """  #461 (line in Coconut source)
    __slots__ = ()  #454 (line in Coconut source)
    _coconut_is_data = True  #454 (line in Coconut source)
    __match_args__ = ('enumerate',)  #454 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #454 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #454 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #454 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #454 (line in Coconut source)
    def __eq__(self, other):  #454 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #454 (line in Coconut source)
    def __hash__(self):  #454 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #454 (line in Coconut source)
    if not TYPE_CHECKING:  #454 (line in Coconut source)
        enumerate: Producer[_coconut_typevar_A_12, T.Any]  #454 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #454 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #454 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #454 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #454 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (enumerate,) = _coconut.data_field_getters(1)  #454 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #454 (line in Coconut source)

    @staticmethod  #462 (line in Coconut source)
    def __pure__(x: T.Any) -> ListT[T.Any]:  #463 (line in Coconut source)
        return ListT(yield_(x))  #463 (line in Coconut source)


    @staticmethod  #465 (line in Coconut source)
    def __lift__(m: T.Any) -> ListT[T.Any]:  #466 (line in Coconut source)
        return ListT((bind)(_Action(m), yield_))  #466 (line in Coconut source)


    @staticmethod  #468 (line in Coconut source)
    @_coconut_tco  #469 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ListT[T.Any]:  #469 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__lift__)(liftIO(io))  #469 (line in Coconut source)


    @staticmethod  #471 (line in Coconut source)
    def __empty__() -> ListT[T.Any]:  #472 (line in Coconut source)
        return ListT(_Return(()))  #472 (line in Coconut source)


    @staticmethod  #474 (line in Coconut source)
    @_coconut_tco  #475 (line in Coconut source)
    def __mempty__() -> ListT[T.Any]:  #475 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__empty__)()  #475 (line in Coconut source)


    @staticmethod  #477 (line in Coconut source)
    @_coconut_tco  #478 (line in Coconut source)
    def __fail__(msg: str) -> ListT[T.Any]:  #478 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__empty__)()  #478 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_B_18]) -> ListT[_coconut_typevar_B_18]:  #480 (line in Coconut source)
        return ListT(for_(self.enumerate, _coconut_base_compose(func, (yield_, 0, False))))  #480 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_12], ListT[_coconut_typevar_B_19]]) -> ListT[_coconut_typevar_B_19]:  #482 (line in Coconut source)
        return ListT(for_(self.enumerate, lambda x: ((asTypeOf)(func(x), _emptyListT)).enumerate))  #483 (line in Coconut source)


    def __alt__(self, other: ListT[_coconut_typevar_B_20]) -> ListT[_coconut.typing.Union[_coconut_typevar_A_12, _coconut_typevar_B_20]]:  #485 (line in Coconut source)
        return ListT((bind)(self.enumerate, (lambda _: ((asTypeOf)(other, _emptyListT)).enumerate)))  #486 (line in Coconut source)


    @_coconut_tco  #488 (line in Coconut source)
    def __mappend__(self, other: ListT[_coconut_typevar_B_21]) -> ListT[_coconut.typing.Union[_coconut_typevar_A_12, _coconut_typevar_B_21]]:  #488 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #488 (line in Coconut source)


    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> ListT[_coconut_typevar_A_12]:  #490 (line in Coconut source)
        return ListT(hoist(nat, self.enumerate))  #490 (line in Coconut source)


    def __repr__(self) -> str:  #492 (line in Coconut source)
        return "<ListT>"  #492 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('enumerate',))  #492 (line in Coconut source)

_emptyListT: ListT[T.Any] = ListT.__empty__()  #495 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #495 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def discard(_: T.Any) -> T.Any:  #498 (line in Coconut source)
    """
    discard :: Monad m => a -> m ()
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #498 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def toListT(xs: T.Any) -> ListT[T.Any]:  #505 (line in Coconut source)
    """
    toListT :: (Monad m, Enumerable t) => t m a -> ListT m a
    -- a ListT, or a MaybeT as a ListT of at most one element
    """  #509 (line in Coconut source)
    _coconut_case_match_to_4 = xs  #510 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #511 (line in Coconut source)
    if TYPE_CHECKING:  #511 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #511 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, ListT):  #511 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_4, ListT, 'ListT', 1)  #511 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #511 (line in Coconut source)
            _coconut_case_match_check_4 = True  #511 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #511 (line in Coconut source)
        if TYPE_CHECKING:  #511 (line in Coconut source)
            try: assert _coconut.isinstance(xs, ListT)  #511 (line in Coconut source)
            finally: pass  #511 (line in Coconut source)
        return xs  #511 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #512 (line in Coconut source)
        if TYPE_CHECKING:  #512 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #512 (line in Coconut source)
            try: assert not _coconut.isinstance(xs, ListT)  #512 (line in Coconut source)
            finally: pass  #512 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, MaybeT):  #512 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_4, MaybeT, 'MaybeT', 1)  # type: _coconut_matched_fields  #512 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #512 (line in Coconut source)
                _coconut_case_match_check_4 = True  #512 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #512 (line in Coconut source)
            if TYPE_CHECKING:  #512 (line in Coconut source)
                try: assert _coconut.isinstance(xs, MaybeT)  #512 (line in Coconut source)
                finally: pass  #512 (line in Coconut source)
            return ListT(  #512 (line in Coconut source)
                (bind)(_Action(runMaybeT(xs)), (lambda m: yield_(m.x) if (isinstance)(m, Just) else _Return(()))))  #513 (line in Coconut source)
    if TYPE_CHECKING:  #515 (line in Coconut source)
        try: assert not _coconut.isinstance(xs, _coconut.unhandled_data_type(MaybeT, 1)[0] or MaybeT)  #515 (line in Coconut source)
        finally: pass  #515 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(xs, _emptyListT)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListT)  #505 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #518 (line in Coconut source)

@_coconut_tco  #518 (line in Coconut source)
def every(xs: ListT[_coconut_typevar_A_13]) -> Producer[_coconut_typevar_A_13, Unit]:  #518 (line in Coconut source)
    """
    every :: (Monad m, Enumerable t) => t m a -> Producer' a m ()
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of((bind))(for_(toListT(xs).enumerate, yield_), (lambda _: _Return(())))  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(every)  #518 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def runListT(xs: ListT[T.Any]) -> T.Any:  #525 (line in Coconut source)
    """
    runListT :: Monad m => ListT m a -> m ()
    -- runs all of the effects, ignoring the results
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)(for_(every(xs), lambda _: _Return(())))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runListT)  #525 (line in Coconut source)


__all__ = [  #533 (line in Coconut source)
    "Proxy",  #534 (line in Coconut source)
    "Effect",  #535 (line in Coconut source)
    "Producer",  #536 (line in Coconut source)
    "Consumer",  #537 (line in Coconut source)
    "Pipe",  #538 (line in Coconut source)
    "asProxy",  #539 (line in Coconut source)
    "runEffect",  #540 (line in Coconut source)
    "Stepped",  #541 (line in Coconut source)
    "Finished",  #542 (line in Coconut source)
    "Awaited",  #543 (line in Coconut source)
    "Yielded",  #544 (line in Coconut source)
    "step",  #545 (line in Coconut source)
    "next",  #546 (line in Coconut source)
    "request",  #547 (line in Coconut source)
    "respond",  #548 (line in Coconut source)
    "yield_",  #549 (line in Coconut source)
    "await_",  #550 (line in Coconut source)
    "each",  #551 (line in Coconut source)
    "cat",  #552 (line in Coconut source)
    "connect",  #553 (line in Coconut source)
    "connectFrom",  #554 (line in Coconut source)
    "for_",  #555 (line in Coconut source)
    "yielding",  #556 (line in Coconut source)
    "feed",  #557 (line in Coconut source)
    "pull",  #558 (line in Coconut source)
    "push", "_coconut_op_U3e_U2d_U3e", "_coconut_op_U3c_U2d_U3c", "_coconut_op_U7e_U3e", "_coconut_op_U3e_U7e", "_coconut_op_U2b_U3e_U3e", "_coconut_op_U3e_U3e_U7e",  #559 (line in Coconut source)
    "ListT",  #566 (line in Coconut source)
    "every",  #567 (line in Coconut source)
    "runListT",  #568 (line in Coconut source)
    "lift",  #569 (line in Coconut source)
    "liftIO",  #570 (line in Coconut source)
    "discard",  #571 (line in Coconut source)
    "toListT",  #572 (line in Coconut source)
    "yieldingFrom",  #573 (line in Coconut source)
    "feedFrom",  #574 (line in Coconut source)
    "through",  #575 (line in Coconut source)
    "proceed",  #576 (line in Coconut source)
    "hoist", "_coconut_op_U3c_U7e", "_coconut_op_U7e_U3c"]  #577 (line in Coconut source)
