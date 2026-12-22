#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xffb4842a

# Compiled with Coconut version 3.4.0-post_dev10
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
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #45 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #77 (line in Coconut source)
class _coconut_union_Proxy(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #45 (line in Coconut source)
    """
    data Proxy a' a b' b m r
    -- a Monad, MonadTrans, MonadIO, and MonadFail (in the inner monad);
    --  build one from yield_, await_, each, lift, and the functions below
    """  #50 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Proxy[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Proxy[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('_Return', '_Action', '_Request', '_Respond', '_Under', '_Resume')  #45 (line in Coconut source)

    @staticmethod  #59 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def __pure__(x: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(_Return)(x)  #60 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def __lift__(m: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(_Action)(m)  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(_Action)(liftIO(io))  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __fail__(msg: str) -> Proxy[T.Any, T.Any, T.Any]:  #69 (line in Coconut source)
        from prelude.base.classes import fail  #70 (line in Coconut source)
        return _coconut_tail_call_of(_Action)(fail(msg))  #71 (line in Coconut source)


    @_coconut_tco  #73 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_C_0]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_0]:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
        return _coconut_tail_call_of(_Under)(self, _Then(_coconut_base_compose(func, (_Return, 0, False))))  #73 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __bind__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Proxy[T.Any, T.Any, _coconut_typevar_C_1]]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_1]:  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)
        return _coconut_tail_call_of(_Under)(self, _Then(func))  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def after(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], source: Proxy[_coconut_typevar_X_0, _coconut_typevar_A_0, _coconut_typevar_S_0]) -> Proxy[_coconut_typevar_X_0, _coconut_typevar_B_0, _coconut.typing.Union[_coconut_typevar_R_0, _coconut_typevar_S_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
        """p.after(source) = source >-> p"""  #78 (line in Coconut source)
        return _coconut_tail_call_of(_Under)(self, _Upstream(const(source)))  #79 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #81 (line in Coconut source)
        return "<Proxy>"  #81 (line in Coconut source)


# The context that a proxy runs in is a cons list of frames, innermost first.
#  A request or a respond looks outwards for the first frame that handles it,
#  capturing the frames it passes, and _Resume reinstates those when the
#  handler gives back a value. So connecting pipes, and replacing their yields
#  or awaits (for_ and feed), are all just frames.

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Proxy'))(_coconut_union_Proxy)  #45 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #51 (line in Coconut source)
        __match_args__ = ('x',)  #51 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Return[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def x(self) -> 'T.Any':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.typing.NamedTuple("_Return", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #51 (line in Coconut source)
        __slots__ = ()  #51 (line in Coconut source)
class _Return(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('x',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        x: T.Any  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #51 (line in Coconut source)
if TYPE_CHECKING:  #52 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #52 (line in Coconut source)
        __match_args__ = ('m',)  #52 (line in Coconut source)
        def __new__(cls, m: 'T.Any') -> '_Action[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #52 (line in Coconut source)
            raise _coconut.NotImplementedError()  #52 (line in Coconut source)
        @_coconut.property  #52 (line in Coconut source)
        def m(self) -> 'T.Any':  #52 (line in Coconut source)
            raise _coconut.NotImplementedError()  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.NamedTuple("_Action", [("m", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #52 (line in Coconut source)
        __slots__ = ()  #52 (line in Coconut source)
class _Action(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('m',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        m: T.Any  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #52 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    class _coconut_data_fields__Request(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #53 (line in Coconut source)
        __match_args__ = ('x',)  #53 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Request[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def x(self) -> 'T.Any':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    class _coconut_data_fields__Request(_coconut.typing.NamedTuple("_Request", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #53 (line in Coconut source)
        __slots__ = ()  #53 (line in Coconut source)
class _Request(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('x',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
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
    class _coconut_data_fields__Respond(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #54 (line in Coconut source)
        __match_args__ = ('x',)  #54 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Respond[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def x(self) -> 'T.Any':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields__Respond(_coconut.typing.NamedTuple("_Respond", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class _Respond(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('x',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        x: T.Any  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #54 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.typing.Tuple['T.Any', '_Frame'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #55 (line in Coconut source)
        __match_args__ = ('p', 'frame')  #55 (line in Coconut source)
        def __new__(cls, p: 'T.Any', frame: '_Frame') -> '_Under[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def p(self) -> 'T.Any':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def frame(self) -> '_Frame':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.typing.NamedTuple("_Under", [("p", 'T.Any'), ("frame", '_Frame')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #55 (line in Coconut source)
        __slots__ = ()  #55 (line in Coconut source)
class _Under(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('p', 'frame')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        p: T.Any  #55 (line in Coconut source)
        frame: _Frame  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, frame,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'frame'))  #55 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #56 (line in Coconut source)
        __match_args__ = ('captured', 'x')  #56 (line in Coconut source)
        def __new__(cls, captured: 'T.Any', x: 'T.Any') -> '_Resume[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def captured(self) -> 'T.Any':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def x(self) -> 'T.Any':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.typing.NamedTuple("_Resume", [("captured", 'T.Any'), ("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class _Resume(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('captured', 'x')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        captured: T.Any  #56 (line in Coconut source)
        x: T.Any  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captured, x,) = _coconut.data_field_getters(2)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captured', 'x'))  #56 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    Proxy = _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]]  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_Proxy.__union_variants__ = (_Return, _Action, _Request, _Respond, _Under, _Resume)  #45 (line in Coconut source)
    _coconut_union_Proxy.__union__ = _coconut_union_Proxy  #45 (line in Coconut source)
    Proxy = _coconut_union_Proxy  #45 (line in Coconut source)

class _coconut_union__Frame(_coconut.union_base):  #89 (line in Coconut source)
    """What to do with the result, the requests, or the responds of a proxy."""  #90 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Then], _coconut.typing.Type[_Upstream], _coconut.typing.Type[_Downstream], _coconut.typing.Type[_For], _coconut.typing.Type[_Feed], _coconut.typing.Type[_Step], _coconut.typing.Type[_Fold], _coconut.typing.Type[_FoldM]], ...]]'  #89 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #89 (line in Coconut source)
    else:  #89 (line in Coconut source)
        _coconut_union_variants = ('_Then', '_Upstream', '_Downstream', '_For', '_Feed', '_Step', '_Fold', '_FoldM')  #89 (line in Coconut source)
_coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #89 (line in Coconut source)
class _Then(_coconut_union__Frame, _coconut.typing.NamedTuple("_Then", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ('func',)  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #91 (line in Coconut source)
class _Upstream(_coconut_union__Frame, _coconut.typing.NamedTuple("_Upstream", [("serve", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('serve',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        serve: _coconut.typing.Callable[[T.Any], T.Any]  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (serve,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('serve',))  #92 (line in Coconut source)
class _Downstream(_coconut_union__Frame, _coconut.typing.NamedTuple("_Downstream", [("receive", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('receive',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        receive: _coconut.typing.Callable[[T.Any], T.Any]  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (receive,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('receive',))  #93 (line in Coconut source)
class _For(_coconut_union__Frame, _coconut.typing.NamedTuple("_For", [("body", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ('body',)  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        body: _coconut.typing.Callable[[T.Any], T.Any]  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #94 (line in Coconut source)
class _Feed(_coconut_union__Frame, _coconut.typing.NamedTuple("_Feed", [("source", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('source',)  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        source: _coconut.typing.Callable[[T.Any], T.Any]  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source,) = _coconut.data_field_getters(1)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source',))  #95 (line in Coconut source)
class _Step(_coconut_union__Frame, _coconut.collections.namedtuple("_Step", ()), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ()  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)

class _Fold(_coconut_union__Frame, _coconut.typing.NamedTuple("_Fold", [("step", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]'), ("acc", 'T.Any')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('step', 'acc')  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #97 (line in Coconut source)
        acc: T.Any  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, acc,) = _coconut.data_field_getters(2)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'acc'))  #97 (line in Coconut source)
class _FoldM(_coconut_union__Frame, _coconut.typing.NamedTuple("_FoldM", [("step", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]'), ("acc", 'T.Any')]), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('step', 'acc')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #98 (line in Coconut source)
        acc: T.Any  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, acc,) = _coconut.data_field_getters(2)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'acc'))  #98 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    _Frame = _Then | _Upstream | _Downstream | _For | _Feed | _Step | _Fold | _FoldM  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_Then, _Upstream, _Downstream, _For, _Feed, _Step, _Fold, _FoldM)  #89 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #89 (line in Coconut source)
    _Frame = _coconut_union__Frame  #89 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #101 (line in Coconut source)
class _coconut_union_Stepped(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #101 (line in Coconut source)
    """
    How far a proxy got before it did something (what step returns):
    finished with a result, awaited (or requested) with x, or yielded x; the
    last two come with how to go on from there.
    """  #106 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    if TYPE_CHECKING:  #101 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #101 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #101 (line in Coconut source)
    else:  #101 (line in Coconut source)
        _coconut_union_variants = ('Finished', 'Awaited', 'Yielded')  #101 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Stepped'))(_coconut_union_Stepped)  #101 (line in Coconut source)
if TYPE_CHECKING:  #107 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.typing.Tuple['_coconut_typevar_R_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #107 (line in Coconut source)
        __match_args__ = ('result',)  #107 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_R_1') -> 'Finished[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_R_1]':  #107 (line in Coconut source)
            raise _coconut.NotImplementedError()  #107 (line in Coconut source)
        @_coconut.property  #107 (line in Coconut source)
        def result(self) -> '_coconut_typevar_R_1':  #107 (line in Coconut source)
            raise _coconut.NotImplementedError()  #107 (line in Coconut source)
else:  #107 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.typing.NamedTuple("Finished", [("result", '_coconut_typevar_R_1')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #107 (line in Coconut source)
        __slots__ = ()  #107 (line in Coconut source)
class Finished(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Finished[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('result',)  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        result: _coconut_typevar_R_1  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #107 (line in Coconut source)
if TYPE_CHECKING:  #108 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #108 (line in Coconut source)
        __match_args__ = ('x', 'resume')  #108 (line in Coconut source)
        def __new__(cls, x: 'T.Any', resume: '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'):  #108 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #108 (line in Coconut source)
        @_coconut.property  #108 (line in Coconut source)
        def x(self) -> 'T.Any':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
        @_coconut.property  #108 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]':  #108 (line in Coconut source)
            raise _coconut.NotImplementedError()  #108 (line in Coconut source)
else:  #108 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.typing.NamedTuple("Awaited", [("x", 'T.Any'), ("resume", '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #108 (line in Coconut source)
        __slots__ = ()  #108 (line in Coconut source)
class Awaited(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Awaited[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('x', 'resume')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        x: T.Any  #108 (line in Coconut source)
        resume: _coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, resume,) = _coconut.data_field_getters(2)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'resume'))  #108 (line in Coconut source)
if TYPE_CHECKING:  #109 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.typing.Tuple['_coconut_typevar_B_1', '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #109 (line in Coconut source)
        __match_args__ = ('x', 'resume')  #109 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_B_1', resume: '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'):  #109 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #109 (line in Coconut source)
        @_coconut.property  #109 (line in Coconut source)
        def x(self) -> '_coconut_typevar_B_1':  #109 (line in Coconut source)
            raise _coconut.NotImplementedError()  #109 (line in Coconut source)
        @_coconut.property  #109 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]':  #109 (line in Coconut source)
            raise _coconut.NotImplementedError()  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.typing.NamedTuple("Yielded", [("x", '_coconut_typevar_B_1'), ("resume", '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #109 (line in Coconut source)
        __slots__ = ()  #109 (line in Coconut source)
class Yielded(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Yielded[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #109 (line in Coconut source)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('x', 'resume')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        x: _coconut_typevar_B_1  #109 (line in Coconut source)
        resume: _coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, resume,) = _coconut.data_field_getters(2)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'resume'))  #109 (line in Coconut source)


#: Effect m r: neither awaits nor yields, so runEffect can run it
if TYPE_CHECKING:  #101 (line in Coconut source)
    Stepped = _coconut.typing.Union[Finished[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], Awaited[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], Yielded[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    _coconut_union_Stepped.__union_variants__ = (Finished, Awaited, Yielded)  #101 (line in Coconut source)
    _coconut_union_Stepped.__union__ = _coconut_union_Stepped  #101 (line in Coconut source)
    Stepped = _coconut_union_Stepped  #101 (line in Coconut source)

_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #113 (line in Coconut source)
if TYPE_CHECKING:  #113 (line in Coconut source)
    Effect: _coconut.typing.TypeAlias = 'Proxy[object, T.Never, _coconut_typevar_R_2]'  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    Effect = _coconut_type_alias('Effect', 'Proxy[object, T.Never, _coconut_typevar_R_2]', _coconut.globals(), None, None, (_coconut_typevar_R_2,))  #113 (line in Coconut source)

#: Producer b m r: yields Bs
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #115 (line in Coconut source)
if TYPE_CHECKING:  #115 (line in Coconut source)
    Producer: _coconut.typing.TypeAlias = 'Proxy[object, _coconut_typevar_B_2, _coconut_typevar_R_3]'  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    Producer = _coconut_type_alias('Producer', 'Proxy[object, _coconut_typevar_B_2, _coconut_typevar_R_3]', _coconut.globals(), None, None, (_coconut_typevar_B_2, _coconut_typevar_R_3,))  #115 (line in Coconut source)

#: Consumer a m r: awaits As
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #117 (line in Coconut source)
_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #117 (line in Coconut source)
if TYPE_CHECKING:  #117 (line in Coconut source)
    Consumer: _coconut.typing.TypeAlias = 'Proxy[_coconut_typevar_A_2, T.Never, _coconut_typevar_R_4]'  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    Consumer = _coconut_type_alias('Consumer', 'Proxy[_coconut_typevar_A_2, T.Never, _coconut_typevar_R_4]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_R_4,))  #117 (line in Coconut source)

#: Pipe a b m r: awaits As and yields Bs
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #119 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #119 (line in Coconut source)
_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #119 (line in Coconut source)
if TYPE_CHECKING:  #119 (line in Coconut source)
    Pipe: _coconut.typing.TypeAlias = 'Proxy[_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5]'  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    Pipe = _coconut_type_alias('Pipe', 'Proxy[_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5]', _coconut.globals(), None, None, (_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5,))  #119 (line in Coconut source)



@_coconut_tco  #122 (line in Coconut source)
def asProxy(p: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #122 (line in Coconut source)
    """
    asProxy :: Proxy a' a b' b m r -> Proxy a' a b' b m r
    -- resolves placeholders like pure(x) and lift(m) to Proxy
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _Return(None))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asProxy)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _run(p: Proxy[T.Any, T.Any, T.Any], frames: T.Any) -> T.Any:  #130 (line in Coconut source)
    """Run p in the given frames, as an action of the inner monad."""  #131 (line in Coconut source)
    while True:  #130 (line in Coconut source)
        _coconut_case_match_to_0 = p  #131 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #133 (line in Coconut source)
            x = _coconut_sentinel  #133 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #133 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #133 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #133 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #133 (line in Coconut source)
                _coconut_case_match_check_0 = True  #133 (line in Coconut source)
        if _coconut_case_match_check_0:  #133 (line in Coconut source)
            if _coconut_match_set_name_x is not _coconut_sentinel:  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #134 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #135 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #135 (line in Coconut source)
            _coconut_match_set_name_frame = _coconut_sentinel  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #135 (line in Coconut source)
                inner = _coconut_sentinel  #135 (line in Coconut source)
                frame = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Under):  #135 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Under, '_Under', 2)  #135 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #135 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #135 (line in Coconut source)
                    _coconut_match_set_name_frame = _coconut_match_temp_1[1]  #135 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_case_match_check_0:  #135 (line in Coconut source)
                if _coconut_match_set_name_inner is not _coconut_sentinel:  #135 (line in Coconut source)
                    inner = _coconut_match_set_name_inner  #135 (line in Coconut source)
                if _coconut_match_set_name_frame is not _coconut_sentinel:  #135 (line in Coconut source)
                    frame = _coconut_match_set_name_frame  #135 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #135 (line in Coconut source)
                try:  #136 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #136 (line in Coconut source)
                except _coconut.NameError:  #136 (line in Coconut source)
                    _coconut_tre_check_0 = False  #136 (line in Coconut source)
                if _coconut_tre_check_0:  #136 (line in Coconut source)
                    (p, frames,) = (asProxy(inner), (frame, frames),)  #136 (line in Coconut source)
                    continue  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asProxy(inner), (frame, frames))  #136 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #137 (line in Coconut source)
            _coconut_match_set_name_captured = _coconut_sentinel  #137 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_sentinel  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #137 (line in Coconut source)
                captured = _coconut_sentinel  #137 (line in Coconut source)
                value = _coconut_sentinel  #137 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Resume):  #137 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Resume, '_Resume', 2)  #137 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #137 (line in Coconut source)
                    _coconut_match_set_name_captured = _coconut_match_temp_2[0]  #137 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_2[1]  #137 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_case_match_check_0:  #137 (line in Coconut source)
                if _coconut_match_set_name_captured is not _coconut_sentinel:  #137 (line in Coconut source)
                    captured = _coconut_match_set_name_captured  #137 (line in Coconut source)
                if _coconut_match_set_name_value is not _coconut_sentinel:  #137 (line in Coconut source)
                    value = _coconut_match_set_name_value  #137 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #137 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(value, captured, frames)  #138 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #139 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_sentinel  #139 (line in Coconut source)
            if TYPE_CHECKING:  #139 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #139 (line in Coconut source)
                result = _coconut_sentinel  #139 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Action):  #139 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #139 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #139 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3[0]  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Pure):  #139 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Pure, 'Pure', 1)  #139 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #139 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_5[0]  #139 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_case_match_check_0:  #139 (line in Coconut source)
                if _coconut_match_set_name_result is not _coconut_sentinel:  #139 (line in Coconut source)
                    result = _coconut_match_set_name_result  #139 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
                return _coconut_tail_call_of(_return)(result, frames)  #140 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
                m = _coconut_sentinel  #141 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Action):  #141 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #141 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #141 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_6[0]  #141 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_case_match_check_0:  #141 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #141 (line in Coconut source)
                    m = _coconut_match_set_name_m  #141 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
                return _coconut_tail_call_of((bind))(m, (lambda y: _return(y, frames)))  #142 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #144 (line in Coconut source)
            _coconut_match_set_name_sent = _coconut_sentinel  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #144 (line in Coconut source)
                sent = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Request):  #144 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Request, '_Request', 1)  #144 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #144 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_7[0]  #144 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_case_match_check_0:  #144 (line in Coconut source)
                if _coconut_match_set_name_sent is not _coconut_sentinel:  #144 (line in Coconut source)
                    sent = _coconut_match_set_name_sent  #144 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
                return _coconut_tail_call_of(_request)(sent, frames, ())  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
            _coconut_match_set_name_sent = _coconut_sentinel  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
                sent = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Respond):  #146 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Respond, '_Respond', 1)  #146 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #146 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_8[0]  #146 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #146 (line in Coconut source)
            if _coconut_case_match_check_0:  #146 (line in Coconut source)
                if _coconut_match_set_name_sent is not _coconut_sentinel:  #146 (line in Coconut source)
                    sent = _coconut_match_set_name_sent  #146 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #146 (line in Coconut source)
                return _coconut_tail_call_of(_respond)(sent, frames, ())  #147 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
            raise TypeError("not a proxy (use lift(m) for an action of the inner monad): {_coconut_format_0!r}".format(_coconut_format_0=(p)))  #150 (line in Coconut source)
        return None  #130 (line in Coconut source)

_coconut_recursive_func_0 = _run  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #130 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _return(x: T.Any, frames: T.Any) -> T.Any:  #153 (line in Coconut source)
    """Run the frames after the proxy inside them has returned x."""  #154 (line in Coconut source)
    while True:  #153 (line in Coconut source)
        if not frames:  #155 (line in Coconut source)
            return _coconut_tail_call_of(pure)(x)  #156 (line in Coconut source)
        frame, rest = frames  #157 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #158 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #159 (line in Coconut source)
        _coconut_match_set_name_func = _coconut_sentinel  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #159 (line in Coconut source)
            func = _coconut_sentinel  #159 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Then):  #159 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_case_match_to_1, _Then, '_Then', 1)  #159 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #159 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9[0]  #159 (line in Coconut source)
                _coconut_case_match_check_1 = True  #159 (line in Coconut source)
        if _coconut_case_match_check_1:  #159 (line in Coconut source)
            if _coconut_match_set_name_func is not _coconut_sentinel:  #159 (line in Coconut source)
                func = _coconut_match_set_name_func  #159 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #159 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asProxy(func(x)), rest)  #160 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #161 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Step):  #161 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_case_match_to_1, _Step, '_Step', 0)  #161 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #161 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #161 (line in Coconut source)
                try:  #162 (line in Coconut source)
                    _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #162 (line in Coconut source)
                except _coconut.NameError:  #162 (line in Coconut source)
                    _coconut_tre_check_0 = False  #162 (line in Coconut source)
                if _coconut_tre_check_0:  #162 (line in Coconut source)
                    (x, frames,) = (Finished(x), rest,)  #162 (line in Coconut source)
                    continue  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    return _coconut_tail_call_of(_return)(Finished(x), rest)  #162 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #163 (line in Coconut source)
                acc = _coconut_sentinel  #163 (line in Coconut source)
            _coconut_case_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_case_match_check_1:  #163 (line in Coconut source)
                _coconut_case_match_check_1 = False  #163 (line in Coconut source)
                if not _coconut_case_match_check_1:  #163 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_sentinel  #163 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _Fold):  #163 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_case_match_to_1, _Fold, '_Fold', 2)  #163 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #163 (line in Coconut source)
                            _coconut_match_set_name_acc = _coconut_match_temp_11[1]  #163 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #163 (line in Coconut source)
                    if _coconut_case_match_check_1:  #163 (line in Coconut source)
                        if _coconut_match_set_name_acc is not _coconut_sentinel:  #163 (line in Coconut source)
                            acc = _coconut_match_set_name_acc  #163 (line in Coconut source)

                if not _coconut_case_match_check_1:  #163 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_sentinel  #163 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _FoldM):  #163 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_case_match_to_1, _FoldM, '_FoldM', 2)  #163 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #163 (line in Coconut source)
                            _coconut_match_set_name_acc = _coconut_match_temp_12[1]  #163 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #163 (line in Coconut source)
                    if _coconut_case_match_check_1:  #163 (line in Coconut source)
                        if _coconut_match_set_name_acc is not _coconut_sentinel:  #163 (line in Coconut source)
                            acc = _coconut_match_set_name_acc  #163 (line in Coconut source)


            if _coconut_case_match_check_1 is True:  #163 (line in Coconut source)
                try:  #164 (line in Coconut source)
                    _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #164 (line in Coconut source)
                except _coconut.NameError:  #164 (line in Coconut source)
                    _coconut_tre_check_0 = False  #164 (line in Coconut source)
                if _coconut_tre_check_0:  #164 (line in Coconut source)
                    (x, frames,) = ((acc, x), rest,)  #164 (line in Coconut source)
                    continue  #164 (line in Coconut source)
                else:  #164 (line in Coconut source)
                    return _coconut_tail_call_of(_return)((acc, x), rest)  #164 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #165 (line in Coconut source)
            try:  #166 (line in Coconut source)
                _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #166 (line in Coconut source)
            except _coconut.NameError:  #166 (line in Coconut source)
                _coconut_tre_check_0 = False  #166 (line in Coconut source)
            if _coconut_tre_check_0:  #166 (line in Coconut source)
                (x, frames,) = (x, rest,)  #166 (line in Coconut source)
                continue  #166 (line in Coconut source)
            else:  #166 (line in Coconut source)
                return _coconut_tail_call_of(_return)(x, rest)  #166 (line in Coconut source)

        return None  #153 (line in Coconut source)

_coconut_recursive_func_1 = _return  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_return)  #153 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _reinstate(x: T.Any, captured: T.Any, frames: T.Any) -> T.Any:  #169 (line in Coconut source)
    """Return x to the captured frames (outermost first), put back around frames."""  #170 (line in Coconut source)
    while True:  #169 (line in Coconut source)
        if not captured:  #171 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #172 (line in Coconut source)
        frame, rest = captured  #173 (line in Coconut source)
        try:  #174 (line in Coconut source)
            _coconut_tre_check_0 = _reinstate is _coconut_recursive_func_2  #174 (line in Coconut source)
        except _coconut.NameError:  #174 (line in Coconut source)
            _coconut_tre_check_0 = False  #174 (line in Coconut source)
        if _coconut_tre_check_0:  #174 (line in Coconut source)
            (x, captured, frames,) = (x, rest, (frame, frames),)  #174 (line in Coconut source)
            continue  #174 (line in Coconut source)
        else:  #174 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)(x, rest, (frame, frames))  #174 (line in Coconut source)
        return None  #169 (line in Coconut source)






_coconut_recursive_func_2 = _reinstate  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reinstate)  #169 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _request(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #181 (line in Coconut source)
    while True:  #181 (line in Coconut source)
        if not frames:  #182 (line in Coconut source)
            raise TypeError("runEffect: the proxy still awaits")  #183 (line in Coconut source)
        frame, rest = frames  #184 (line in Coconut source)
        _coconut_case_match_to_2 = frame  #185 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #186 (line in Coconut source)
        if TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #186 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Then):  #186 (line in Coconut source)
            _coconut_case_match_check_2 = True  #186 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #186 (line in Coconut source)
            try:  #187 (line in Coconut source)
                _coconut_tre_check_0 = _request is _coconut_recursive_func_3  #187 (line in Coconut source)
            except _coconut.NameError:  #187 (line in Coconut source)
                _coconut_tre_check_0 = False  #187 (line in Coconut source)
            if _coconut_tre_check_0:  #187 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #187 (line in Coconut source)
                continue  #187 (line in Coconut source)
            else:  #187 (line in Coconut source)
                return _coconut_tail_call_of(_request)(x, rest, (frame, captured))  #187 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #189 (line in Coconut source)
            _coconut_match_set_name_serve = _coconut_sentinel  #189 (line in Coconut source)
            if TYPE_CHECKING:  #189 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #189 (line in Coconut source)
                serve = _coconut_sentinel  #189 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Upstream):  #189 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_case_match_to_2, _Upstream, '_Upstream', 1)  #189 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #189 (line in Coconut source)
                    _coconut_match_set_name_serve = _coconut_match_temp_13[0]  #189 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #189 (line in Coconut source)
            if _coconut_case_match_check_2:  #189 (line in Coconut source)
                if _coconut_match_set_name_serve is not _coconut_sentinel:  #189 (line in Coconut source)
                    serve = _coconut_match_set_name_serve  #189 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #189 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(serve(x)), (_Downstream(_coconut_partial(_Resume, captured)), rest))  #190 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #191 (line in Coconut source)
            _coconut_match_set_name_source = _coconut_sentinel  #191 (line in Coconut source)
            if TYPE_CHECKING:  #191 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #191 (line in Coconut source)
                source = _coconut_sentinel  #191 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Feed):  #191 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_case_match_to_2, _Feed, '_Feed', 1)  #191 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #191 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_14[0]  #191 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_case_match_check_2:  #191 (line in Coconut source)
                if _coconut_match_set_name_source is not _coconut_sentinel:  #191 (line in Coconut source)
                    source = _coconut_match_set_name_source  #191 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #191 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(source(x)), (_Then(lambda y: _Under(_Resume(captured, y), frame)), rest))  #192 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #194 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Step):  #194 (line in Coconut source)
                _coconut_case_match_check_2 = True  #194 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #194 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Awaited(x, _coconut_partial(_Resume, captured)), rest)  #195 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #197 (line in Coconut source)
            return _coconut_tail_call_of(_request)(x, rest, (frame, captured))  #198 (line in Coconut source)
        return None  #181 (line in Coconut source)

_coconut_recursive_func_3 = _request  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #181 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _respond(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #201 (line in Coconut source)
    while True:  #201 (line in Coconut source)
        if not frames:  #202 (line in Coconut source)
            raise TypeError("runEffect: the proxy still yields")  #203 (line in Coconut source)
        frame, rest = frames  #204 (line in Coconut source)
        _coconut_case_match_to_3 = frame  #205 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #206 (line in Coconut source)
        if TYPE_CHECKING:  #206 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #206 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Then):  #206 (line in Coconut source)
            _coconut_case_match_check_3 = True  #206 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #206 (line in Coconut source)
            try:  #207 (line in Coconut source)
                _coconut_tre_check_0 = _respond is _coconut_recursive_func_4  #207 (line in Coconut source)
            except _coconut.NameError:  #207 (line in Coconut source)
                _coconut_tre_check_0 = False  #207 (line in Coconut source)
            if _coconut_tre_check_0:  #207 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #207 (line in Coconut source)
                continue  #207 (line in Coconut source)
            else:  #207 (line in Coconut source)
                return _coconut_tail_call_of(_respond)(x, rest, (frame, captured))  #207 (line in Coconut source)


        if _coconut_case_match_check_3 is False:  #209 (line in Coconut source)
            _coconut_match_set_name_receive = _coconut_sentinel  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #209 (line in Coconut source)
                receive = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Downstream):  #209 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_case_match_to_3, _Downstream, '_Downstream', 1)  #209 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #209 (line in Coconut source)
                    _coconut_match_set_name_receive = _coconut_match_temp_15[0]  #209 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #209 (line in Coconut source)
            if _coconut_case_match_check_3:  #209 (line in Coconut source)
                if _coconut_match_set_name_receive is not _coconut_sentinel:  #209 (line in Coconut source)
                    receive = _coconut_match_set_name_receive  #209 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #209 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(receive(x)), (_Upstream(_coconut_partial(_Resume, captured)), rest))  #210 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #211 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #211 (line in Coconut source)
            if TYPE_CHECKING:  #211 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #211 (line in Coconut source)
                body = _coconut_sentinel  #211 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _For):  #211 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_case_match_to_3, _For, '_For', 1)  #211 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #211 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_16[0]  #211 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #211 (line in Coconut source)
            if _coconut_case_match_check_3:  #211 (line in Coconut source)
                if _coconut_match_set_name_body is not _coconut_sentinel:  #211 (line in Coconut source)
                    body = _coconut_match_set_name_body  #211 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #211 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(body(x)), (_Then(lambda y: _Under(_Resume(captured, y), frame)), rest))  #212 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #213 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #213 (line in Coconut source)
            _coconut_match_set_name_acc = _coconut_sentinel  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #213 (line in Coconut source)
                func = _coconut_sentinel  #213 (line in Coconut source)
                acc = _coconut_sentinel  #213 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Fold):  #213 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_case_match_to_3, _Fold, '_Fold', 2)  #213 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #213 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_17[0]  #213 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_17[1]  #213 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #213 (line in Coconut source)
            if _coconut_case_match_check_3:  #213 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #213 (line in Coconut source)
                    func = _coconut_match_set_name_func  #213 (line in Coconut source)
                if _coconut_match_set_name_acc is not _coconut_sentinel:  #213 (line in Coconut source)
                    acc = _coconut_match_set_name_acc  #213 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #213 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)((), captured, (_Fold(func, func(acc, x)), rest))  #214 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #215 (line in Coconut source)
            _coconut_match_set_name_funcM = _coconut_sentinel  #215 (line in Coconut source)
            _coconut_match_set_name_accM = _coconut_sentinel  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #215 (line in Coconut source)
                funcM = _coconut_sentinel  #215 (line in Coconut source)
                accM = _coconut_sentinel  #215 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _FoldM):  #215 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_case_match_to_3, _FoldM, '_FoldM', 2)  #215 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #215 (line in Coconut source)
                    _coconut_match_set_name_funcM = _coconut_match_temp_18[0]  #215 (line in Coconut source)
                    _coconut_match_set_name_accM = _coconut_match_temp_18[1]  #215 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #215 (line in Coconut source)
            if _coconut_case_match_check_3:  #215 (line in Coconut source)
                if _coconut_match_set_name_funcM is not _coconut_sentinel:  #215 (line in Coconut source)
                    funcM = _coconut_match_set_name_funcM  #215 (line in Coconut source)
                if _coconut_match_set_name_accM is not _coconut_sentinel:  #215 (line in Coconut source)
                    accM = _coconut_match_set_name_accM  #215 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #215 (line in Coconut source)
                return _coconut_tail_call_of(_run)(_Action(funcM(accM, x)), (_Then(lambda new_acc: _Under(_Resume(captured, ()), _FoldM(funcM, new_acc))), rest))  #216 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #221 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Step):  #221 (line in Coconut source)
                _coconut_case_match_check_3 = True  #221 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #221 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Yielded(x, _coconut_partial(_Resume, captured)), rest)  #222 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #224 (line in Coconut source)
            return _coconut_tail_call_of(_respond)(x, rest, (frame, captured))  #225 (line in Coconut source)
        return None  #201 (line in Coconut source)

_coconut_recursive_func_4 = _respond  #201 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #201 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def runEffect(effect: Effect[T.Any]) -> T.Any:  #228 (line in Coconut source)
    """
    runEffect :: Monad m => Effect m r -> m r
    -- a TypeError if anything is still awaited or yielded
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asProxy(effect), ())  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEffect)  #228 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #236 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #236 (line in Coconut source)
_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def step(p: Proxy[_coconut_typevar_A_4, _coconut_typevar_B_4, _coconut_typevar_R_6]) -> Proxy[T.Any, T.Any, Stepped[_coconut_typevar_A_4, _coconut_typevar_B_4, _coconut_typevar_R_6]]:  #236 (line in Coconut source)
    """
    step(p) runs p until it finishes, awaits, or yields. It's what to write a
    stage with when that stage has to look inside of another one, as
    Pipes.Prelude's tee and zip do.
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(p, _Step())  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #236 (line in Coconut source)


_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #245 (line in Coconut source)
_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def next(p: Producer[_coconut_typevar_B_5, _coconut_typevar_R_7]) -> T.Any:  #245 (line in Coconut source)
    """
    next :: Monad m => Producer a m r -> m (Either r (a, Producer a m r))
    -- the first value and the rest of the producer, or its result
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)(_next(p))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next)  #245 (line in Coconut source)


_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #253 (line in Coconut source)
_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #253 (line in Coconut source)
def _next(p: Producer[_coconut_typevar_B_6, _coconut_typevar_R_8]) -> Proxy[T.Any, T.Any, Either[_coconut_typevar_R_8, (_coconut.typing.Tuple[_coconut_typevar_B_6, Producer[_coconut_typevar_B_6, _coconut_typevar_R_8]])]]:  #253 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(step(p), _Then(_coconut_base_compose(_as_either, (_Return, 0, False))))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #253 (line in Coconut source)


if TYPE_CHECKING:  #257 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #257 (line in Coconut source)
    _coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    def _as_either(stepped: Stepped[T.Any, _coconut_typevar_B_7, _coconut_typevar_R_9]) -> Either[_coconut_typevar_R_9, (_coconut.typing.Tuple[_coconut_typevar_B_7, Producer[_coconut_typevar_B_7, _coconut_typevar_R_9]])]:  #257 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #257 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(stepped: Stepped[T.Any, _coconut_typevar_B_7, _coconut_typevar_R_9]) -> None:  #257 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, Yielded) or _coconut.isinstance(stepped, Awaited):  #257 (line in Coconut source)
            pass  #257 (line in Coconut source)
        else:  #257 (line in Coconut source)
            _coconut.match_must_be_total(stepped)  #257 (line in Coconut source)

else:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    @_coconut_mark_as_match  #258 (line in Coconut source)
    def _as_either(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #257 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #257 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #257 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #257 (line in Coconut source)
        if TYPE_CHECKING:  #257 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #257 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #257 (line in Coconut source)
        if not _coconut_match_check_0:  #259 (line in Coconut source)
            if not TYPE_CHECKING:  #259 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #259 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Finished)):  #259 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #259 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #259 (line in Coconut source)
                if TYPE_CHECKING:  #259 (line in Coconut source)
                    result = _coconut_sentinel  #259 (line in Coconut source)
                if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #259 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Finished):  #259 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, Finished, 'Finished', 1)  #259 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #259 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_20[0]  #259 (line in Coconut source)
                            if not _coconut_match_kwargs:  #259 (line in Coconut source)
                                _coconut_match_check_0 = True  #259 (line in Coconut source)
                if _coconut_match_check_0:  #259 (line in Coconut source)
                    if _coconut_match_set_name_result is not _coconut_sentinel:  #259 (line in Coconut source)
                        result = _coconut_match_set_name_result  #259 (line in Coconut source)

            if _coconut_match_check_0:  #259 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(result)  #259 (line in Coconut source)

        if not _coconut_match_check_0:  #260 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Yielded)):  #260 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #260 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #260 (line in Coconut source)
                _coconut_match_set_name_resume = _coconut_sentinel  #260 (line in Coconut source)
                if TYPE_CHECKING:  #260 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #260 (line in Coconut source)
                    x = _coconut_sentinel  #260 (line in Coconut source)
                    resume = _coconut_sentinel  #260 (line in Coconut source)
                if _coconut_match_args_len == 1:  #260 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #260 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Yielded):  #260 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, Yielded, 'Yielded', 2)  #260 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #260 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_22[0]  #260 (line in Coconut source)
                            _coconut_match_set_name_resume = _coconut_match_temp_22[1]  #260 (line in Coconut source)
                            if not _coconut_match_kwargs:  #260 (line in Coconut source)
                                _coconut_match_check_0 = True  #260 (line in Coconut source)
                if _coconut_match_check_0:  #260 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #260 (line in Coconut source)
                        x = _coconut_match_set_name_x  #260 (line in Coconut source)
                    if _coconut_match_set_name_resume is not _coconut_sentinel:  #260 (line in Coconut source)
                        resume = _coconut_match_set_name_resume  #260 (line in Coconut source)

            if _coconut_match_check_0:  #260 (line in Coconut source)

                    return _coconut_tail_call_of(Right)((x, resume(())))  #260 (line in Coconut source)

        if not _coconut_match_check_0:  #261 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], Awaited)):  #261 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
                if TYPE_CHECKING:  #261 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
                if _coconut_match_args_len == 1:  #261 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #261 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, Awaited):  #261 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, Awaited, 'Awaited', 0, star=True)  #261 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #261 (line in Coconut source)
                            if not _coconut_match_kwargs:  #261 (line in Coconut source)
                                _coconut_match_check_0 = True  #261 (line in Coconut source)

            if _coconut_match_check_0:  #261 (line in Coconut source)

                    raise TypeError("next: the producer awaits")  #262 (line in Coconut source)


# Making proxies:



        if _coconut_match_check_0 is False:  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_either[B, R]:', _coconut_match_args)  #257 (line in Coconut source)




@_coconut_tco  #268 (line in Coconut source)
def request(x: T.Any) -> Proxy[T.Any, T.Never, T.Any]:  #268 (line in Coconut source)
    """
    request :: Monad m => a' -> Proxy a' a y' y m a
    -- sends x upstream and awaits the reply
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(_Request)(x)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(request)  #268 (line in Coconut source)


_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #276 (line in Coconut source)
def respond(x: _coconut_typevar_B_8) -> Producer[_coconut_typevar_B_8, T.Any]:  #276 (line in Coconut source)
    """
    respond :: Monad m => b -> Proxy x' x b' b m b'
    -- sends x downstream and awaits the next request
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(_Respond)(x)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #276 (line in Coconut source)


_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #284 (line in Coconut source)
def yield_(x: _coconut_typevar_B_9) -> Producer[_coconut_typevar_B_9, Unit]:  #284 (line in Coconut source)
    """
    yield :: Monad m => b -> Producer b m ()
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(_Respond)(x)  #288 (line in Coconut source)


#: await :: Monad m => Consumer a m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #284 (line in Coconut source)


await_: Consumer[T.Any, T.Any] = _Request(())  #292 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #292 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def _each(it: T.Any) -> Producer[T.Any, Unit]:  #295 (line in Coconut source)
# it is a tee object, which is never advanced itself, so that
#  every run of the producer starts from its beginning
    _coconut_match_to_0 = _copy(it)  #298 (line in Coconut source)
    _coconut_match_check_1 = False  #298 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_sentinel  #298 (line in Coconut source)
    _coconut_match_set_name_rest = _coconut_sentinel  #298 (line in Coconut source)
    if TYPE_CHECKING:  #298 (line in Coconut source)
        x = _coconut_sentinel  #298 (line in Coconut source)
        rest = _coconut_sentinel  #298 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable):  #298 (line in Coconut source)
        _coconut_match_temp_25 = _coconut.iter(_coconut_match_to_0)  #298 (line in Coconut source)
        _coconut_match_temp_26 = _coconut.tuple(_coconut_iter_getitem(_coconut_match_temp_25, _coconut.slice(None, 1)))  #298 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_26) == 1:  #298 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_26[0]  #298 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_25  #298 (line in Coconut source)
            _coconut_match_check_1 = True  #298 (line in Coconut source)
    if _coconut_match_check_1:  #298 (line in Coconut source)
        if _coconut_match_set_name_x is not _coconut_sentinel:  #298 (line in Coconut source)
            x = _coconut_match_set_name_x  #298 (line in Coconut source)
        if _coconut_match_set_name_rest is not _coconut_sentinel:  #298 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #298 (line in Coconut source)
    if _coconut_match_check_1:  #298 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_Respond(x), (lambda _: _each(_tee(rest, 1)[0])))  #299 (line in Coconut source)
    return _coconut_tail_call_of(_Return)(())  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #295 (line in Coconut source)


_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #303 (line in Coconut source)

@_coconut_tco  #303 (line in Coconut source)
def each(xs: _coconut.typing.Iterable[_coconut_typevar_B_10]) -> Producer[_coconut_typevar_B_10, Unit]:  #303 (line in Coconut source)
    """
    each :: (Monad m, Foldable f) => f a -> Producer' a m ()
    -- yields each element of any iterable, which can be infinite
    """  #307 (line in Coconut source)
    start = _tee(toList(xs), 1)[0]  #308 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Return(()), (lambda _: _each(start)))  #309 (line in Coconut source)


#: cat :: Monad m => Pipe a a m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(each)  #303 (line in Coconut source)


cat: Pipe[T.Any, T.Any, T.Never] = forever((bind)(await_, yield_))  #313 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #313 (line in Coconut source)


# Connecting proxies:


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #319 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #319 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #319 (line in Coconut source)
_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #319 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #319 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def connect(source: Proxy[_coconut_typevar_A_5, _coconut_typevar_B_11, _coconut_typevar_R_10], sink: Proxy[_coconut_typevar_B_11, _coconut_typevar_C_2, _coconut_typevar_S_1]) -> Proxy[_coconut_typevar_A_5, _coconut_typevar_C_2, _coconut.typing.Union[_coconut_typevar_R_10, _coconut_typevar_S_1]]:  #319 (line in Coconut source)
    """
    (>->) :: Monad m => Proxy a' a () b m r -> Proxy () b c' c m r -> Proxy a' a c' c m r
    connect = (>->)
    -- everything that source yields is what sink awaits. Whichever finishes
    --  first decides the result, so here they can return different types
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(asProxy(sink).after)(source)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #319 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #329 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #329 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #329 (line in Coconut source)
_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #329 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def connectFrom(sink: Proxy[_coconut_typevar_B_12, _coconut_typevar_C_3, _coconut_typevar_R_11], source: Proxy[_coconut_typevar_A_6, _coconut_typevar_B_12, _coconut_typevar_S_2]) -> Proxy[_coconut_typevar_A_6, _coconut_typevar_C_3, _coconut.typing.Union[_coconut_typevar_R_11, _coconut_typevar_S_2]]:  #329 (line in Coconut source)
    """
    (<-<) :: Monad m => Proxy () b c' c m r -> Proxy a' a () b m r -> Proxy a' a c' c m r
    connectFrom = (<-<)
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(connect)(source, sink)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectFrom)  #329 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #337 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #337 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #337 (line in Coconut source)
_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #337 (line in Coconut source)

@_coconut_tco  #337 (line in Coconut source)
def for_(p: Proxy[_coconut_typevar_A_7, _coconut_typevar_B_13, _coconut_typevar_R_12], body: _coconut.typing.Callable[[_coconut_typevar_B_13], Proxy[_coconut_typevar_A_7, _coconut_typevar_C_4, T.Any]]) -> Proxy[_coconut_typevar_A_7, _coconut_typevar_C_4, _coconut_typevar_R_12]:  #337 (line in Coconut source)
    """
    for :: Monad m => Proxy x' x b' b m a' -> (b -> Proxy x' x c' c m b') -> Proxy x' x c' c m a'
    for_ = (//>)
    -- replaces each yield_(x) in p with body(x)
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(p, _For(body))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #337 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #346 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #346 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #346 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #346 (line in Coconut source)

def yielding(func: _coconut.typing.Callable[[_coconut_typevar_A_8], Proxy[_coconut_typevar_D_0, _coconut_typevar_B_14, T.Any]], body: _coconut.typing.Callable[[_coconut_typevar_B_14], Proxy[_coconut_typevar_D_0, _coconut_typevar_C_5, T.Any]]) -> _coconut.typing.Callable[[_coconut_typevar_A_8], Proxy[_coconut_typevar_D_0, _coconut_typevar_C_5, T.Any]]:  #346 (line in Coconut source)
    """
    (~>) :: Monad m => (a -> Producer b m r) -> (b -> Producer c m ()) -> a -> Producer c m r
    yielding = (~>)
    -- for_ as the composition of functions that yield (yield_ is its identity)
    """  #351 (line in Coconut source)
    return lambda x: for_(func(x), body)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yielding)  #346 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #355 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #355 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #355 (line in Coconut source)
_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def feed(source: Proxy[_coconut_typevar_A_9, _coconut_typevar_C_6, _coconut_typevar_B_15], p: Proxy[_coconut_typevar_B_15, _coconut_typevar_C_6, _coconut_typevar_R_13]) -> Proxy[_coconut_typevar_A_9, _coconut_typevar_C_6, _coconut_typevar_R_13]:  #355 (line in Coconut source)
    """
    (>~) :: Monad m => Proxy a' a y' y m b -> Proxy () b y' y m c -> Proxy a' a y' y m c
    feed = (>~)
    -- replaces each await_ in p with source, whose result is the value
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(p, _Feed(const(source)))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed)  #355 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def pull(serve: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]], client: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #364 (line in Coconut source)
    """
    (+>>) :: Monad m => (b' -> Proxy a' a b' b m r) -> Proxy b' b c' c m r -> Proxy a' a c' c m r
    pull = (+>>)
    -- runs client, sending its first request to serve, which responds and is
    --  given each later request as the result of its last respond
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(client, _Upstream(serve))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pull)  #364 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def push(server: T.Any, receive: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]]) -> Proxy[T.Any, T.Any, T.Any]:  #374 (line in Coconut source)
    """
    (>>~) :: Monad m => Proxy a' a b' b m r -> (b -> Proxy b' b c' c m r) -> Proxy a' a c' c m r
    push = (>>~)
    -- like pull, but starting with server, whose first respond goes to receive
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(_Under)(server, _Downstream(receive))  #380 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(push)  #374 (line in Coconut source)


_coconut_op_U3e_U2d_U3e = connect  #390 (line in Coconut source)
_coconut_op_U3c_U2d_U3c = connectFrom  #391 (line in Coconut source)
_coconut_op_U7e_U3e = yielding  #392 (line in Coconut source)
_coconut_op_U3e_U7e = feed  #393 (line in Coconut source)
_coconut_op_U2b_U3e_U3e = pull  #394 (line in Coconut source)
_coconut_op_U3e_U3e_U7e = push  #395 (line in Coconut source)


# ListT:


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #401 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #427 (line in Coconut source)
_coconut_typevar_B_17 = _coconut.typing.TypeVar("_coconut_typevar_B_17", infer_variance=True)  #429 (line in Coconut source)
_coconut_typevar_B_18 = _coconut.typing.TypeVar("_coconut_typevar_B_18", infer_variance=True)  #432 (line in Coconut source)
_coconut_typevar_B_19 = _coconut.typing.TypeVar("_coconut_typevar_B_19", infer_variance=True)  #435 (line in Coconut source)
if TYPE_CHECKING:  #401 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.typing.Tuple['Producer[_coconut_typevar_A_10, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_10]):  #401 (line in Coconut source)
        __match_args__ = ('enumerate',)  #401 (line in Coconut source)
        def __new__(cls, enumerate: 'Producer[_coconut_typevar_A_10, T.Any]'):  #401 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #401 (line in Coconut source)
        @_coconut.property  #401 (line in Coconut source)
        def enumerate(self) -> 'Producer[_coconut_typevar_A_10, T.Any]':  #401 (line in Coconut source)
            raise _coconut.NotImplementedError()  #401 (line in Coconut source)
else:  #401 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.typing.NamedTuple("ListT", [("enumerate", 'Producer[_coconut_typevar_A_10, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_10]):  #401 (line in Coconut source)
        __slots__ = ()  #401 (line in Coconut source)
class ListT(_coconut_data_fields_ListT[_coconut_typevar_A_10], Monadic[_coconut_typevar_A_10], _coconut.typing.Generic[_coconut_typevar_A_10]):  #401 (line in Coconut source)
    """
    newtype ListT m a = Select {enumerate :: Producer a m ()}
    -- the list monad with effects: a stream of the results of a search,
    --  where bind runs the rest of the block for every element. Build one
    --  from a producer (ListT(each(xs))), and get back to a producer with
    --  its enumerate field
    """  #408 (line in Coconut source)
    __slots__ = ()  #401 (line in Coconut source)
    _coconut_is_data = True  #401 (line in Coconut source)
    __match_args__ = ('enumerate',)  #401 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #401 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #401 (line in Coconut source)
    def __eq__(self, other):  #401 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #401 (line in Coconut source)
    def __hash__(self):  #401 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #401 (line in Coconut source)
    if not TYPE_CHECKING:  #401 (line in Coconut source)
        enumerate: Producer[_coconut_typevar_A_10, T.Any]  #401 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #401 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #401 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #401 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #401 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (enumerate,) = _coconut.data_field_getters(1)  #401 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #401 (line in Coconut source)

    @staticmethod  #409 (line in Coconut source)
    @_coconut_tco  #410 (line in Coconut source)
    def __pure__(x: T.Any) -> ListT[T.Any]:  #410 (line in Coconut source)
        return _coconut_tail_call_of(ListT)(yield_(x))  #410 (line in Coconut source)


    @staticmethod  #412 (line in Coconut source)
    @_coconut_tco  #413 (line in Coconut source)
    def __lift__(m: T.Any) -> ListT[T.Any]:  #413 (line in Coconut source)
        return _coconut_tail_call_of(ListT)((bind)(_Action(m), yield_))  #413 (line in Coconut source)


    @staticmethod  #415 (line in Coconut source)
    @_coconut_tco  #416 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ListT[T.Any]:  #416 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__lift__)(liftIO(io))  #416 (line in Coconut source)


    @staticmethod  #418 (line in Coconut source)
    @_coconut_tco  #419 (line in Coconut source)
    def __empty__() -> ListT[T.Any]:  #419 (line in Coconut source)
        return _coconut_tail_call_of(ListT)(_Return(()))  #419 (line in Coconut source)


    @staticmethod  #421 (line in Coconut source)
    @_coconut_tco  #422 (line in Coconut source)
    def __mempty__() -> ListT[T.Any]:  #422 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__empty__)()  #422 (line in Coconut source)


    @staticmethod  #424 (line in Coconut source)
    @_coconut_tco  #425 (line in Coconut source)
    def __fail__(msg: str) -> ListT[T.Any]:  #425 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__empty__)()  #425 (line in Coconut source)


    @_coconut_tco  #427 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_B_16]) -> ListT[_coconut_typevar_B_16]:  #427 (line in Coconut source)
        return _coconut_tail_call_of(ListT)(for_(self.enumerate, _coconut_base_compose(func, (yield_, 0, False))))  #427 (line in Coconut source)


    @_coconut_tco  #429 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_10], ListT[_coconut_typevar_B_17]]) -> ListT[_coconut_typevar_B_17]:  #429 (line in Coconut source)
        return _coconut_tail_call_of(ListT)(for_(self.enumerate, lambda x: ((asTypeOf)(func(x), _emptyListT)).enumerate))  #430 (line in Coconut source)


    @_coconut_tco  #432 (line in Coconut source)
    def __alt__(self, other: ListT[_coconut_typevar_B_18]) -> ListT[_coconut.typing.Union[_coconut_typevar_A_10, _coconut_typevar_B_18]]:  #432 (line in Coconut source)
        return _coconut_tail_call_of(ListT)((bind)(self.enumerate, (lambda _: ((asTypeOf)(other, _emptyListT)).enumerate)))  #433 (line in Coconut source)


    @_coconut_tco  #435 (line in Coconut source)
    def __mappend__(self, other: ListT[_coconut_typevar_B_19]) -> ListT[_coconut.typing.Union[_coconut_typevar_A_10, _coconut_typevar_B_19]]:  #435 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #435 (line in Coconut source)


    def __repr__(self) -> str:  #437 (line in Coconut source)
        return "<ListT>"  #437 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('enumerate',))  #437 (line in Coconut source)

_emptyListT: ListT[T.Any] = ListT.__empty__()  #440 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #440 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #443 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def every(xs: ListT[_coconut_typevar_A_11]) -> Producer[_coconut_typevar_A_11, Unit]:  #443 (line in Coconut source)
    """
    every :: (Monad m, Enumerable t) => t m a -> Producer' a m ()
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of((bind))(for_(((asTypeOf)(xs, _emptyListT)).enumerate, yield_), (lambda _: _Return(())))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(every)  #443 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def runListT(xs: ListT[T.Any]) -> T.Any:  #450 (line in Coconut source)
    """
    runListT :: Monad m => ListT m a -> m ()
    -- runs all of the effects, ignoring the results
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)(for_(every(xs), lambda _: _Return(())))  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runListT)  #450 (line in Coconut source)


__all__ = ["Proxy", "Effect", "Producer", "Consumer", "Pipe", "asProxy", "runEffect", "Stepped", "Finished", "Awaited", "Yielded", "step", "next", "request", "respond", "yield_", "await_", "each", "cat", "connect", "connectFrom", "for_", "yielding", "feed", "pull", "push", "_coconut_op_U3e_U2d_U3e", "_coconut_op_U3c_U2d_U3c", "_coconut_op_U7e_U3e", "_coconut_op_U3e_U7e", "_coconut_op_U2b_U3e_U3e", "_coconut_op_U3e_U3e_U7e", "ListT", "every", "runListT", "lift", "liftIO"]  #458 (line in Coconut source)
