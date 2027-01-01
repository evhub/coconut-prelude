#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd01b159b

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/Apecs/System.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Apecs.System: reading and changing worlds. Functions that need to know which
components take the type first, before Haskell's arguments:

    cmap(type (Position; Velocity), def ((p, v)) => Position(p.x + v.x, p.y + v.y))

Where a component is written goes by what it is. The functions that write what
another one gives can be told the type after it, for what doesn't say it by
itself: cmap(Health, hurt, Maybe[Health]) takes the health of an entity away if
hurt gives nothing.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.Apecs.Components import storeOf  #15 (line in Coconut source)
from prelude.Apecs.Components import write  #15 (line in Coconut source)
from prelude.Apecs.Core import acting  #16 (line in Coconut source)
from prelude.Apecs.Core import asking  #16 (line in Coconut source)
from prelude.Apecs.Core import Entity  #16 (line in Coconut source)
from prelude.Apecs.Core import System  #16 (line in Coconut source)
from prelude.Apecs.Core import World  #16 (line in Coconut source)
from prelude.base.foldable import mapM_  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Control.Monad import foldM  #19 (line in Coconut source)
from prelude.Control.Monad import void  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #20 (line in Coconut source)
from prelude.typevars import TypeForm  #21 (line in Coconut source)


#: global :: Entity
#: -- an entity for where it doesn't matter which one it is, with a Global
global_ = Entity(-1)  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def runSystem(system: T.Any, world: World) -> T.Any:  #29 (line in Coconut source)
    """
    runSystem :: SystemT w m a -> w -> m a
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(system, world)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSystem)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def runWith(world: World, system: T.Any) -> T.Any:  #36 (line in Coconut source)
    """
    runWith :: w -> SystemT w m a -> m a
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(system, world)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWith)  #36 (line in Coconut source)


def _writer(world: World, to: T.Any) -> (_coconut.typing.Callable[[int, T.Any], None]):  #43 (line in Coconut source)
    """What writes a value for an entity, of the type to if there is one."""  #44 (line in Coconut source)
    return _coconut_partial(write, world) if to is None else storeOf(world, to).__explSet__  #45 (line in Coconut source)


# One entity:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_writer)  #43 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def get(tp: TypeForm[_coconut_typevar_C_0], ety: Entity=global_) -> System[_coconut_typevar_C_0]:  #51 (line in Coconut source)
    """
    get :: Get w m c => Entity -> SystemT w m c
    -- an entity's component. get(Maybe[Position], ety) is for one that it
    --  might not have, and get(Time) for a Global.
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(asking)(lambda world: T.cast(_coconut_typevar_C_0, storeOf(world, tp).__explGet__(ety.unEntity)))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #51 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def set(ety: Entity, x: T.Any, tp: T.Any=None) -> System[Unit]:  #60 (line in Coconut source)
    """
    set :: Set w m c => Entity -> c -> SystemT w m ()
    -- also Haskell's $=, as ety `set` x
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(acting)(lambda world: _writer(world, tp)(ety.unEntity, x))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(set)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def exists(tp: T.Any, ety: Entity) -> System[bool]:  #68 (line in Coconut source)
    """
    exists :: Get w m c => Entity -> Proxy c -> SystemT w m Bool
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(asking)(lambda world: storeOf(world, tp).__explExists__(ety.unEntity))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exists)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def destroy(tp: T.Any, ety: Entity) -> System[Unit]:  #75 (line in Coconut source)
    """
    destroy :: Destroy w m c => Entity -> Proxy c -> SystemT w m ()
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(acting)(lambda world: storeOf(world, tp).__explDestroy__(ety.unEntity))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroy)  #75 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #82 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def modify(  #82 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_C_1],  #83 (line in Coconut source)
    ety: Entity,  #84 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_C_1], T.Any],  #85 (line in Coconut source)
    to: T.Any=None  #86 (line in Coconut source)
    ) -> System[Unit]:  #87 (line in Coconut source)
    """
    modify :: (Get w m cx, Set w m cy) => Entity -> (cx -> cy) -> SystemT w m ()
    -- does nothing if the entity doesn't have what's asked for. Also
    --  Haskell's $~.
    """  #92 (line in Coconut source)

    def change(world: World) -> None:  #94 (line in Coconut source)
        store = storeOf(world, tp)  #95 (line in Coconut source)
        if store.__explExists__(ety.unEntity):  #96 (line in Coconut source)
            _writer(world, to)(  #97 (line in Coconut source)
                ety.unEntity, func(T.cast(_coconut_typevar_C_1, store.__explGet__(ety.unEntity))))  #98 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(change, None, lambda: {"World": lambda: World})  #94 (line in Coconut source)


    return _coconut_tail_call_of(acting)(change)  #101 (line in Coconut source)


# All of them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #82 (line in Coconut source)


def _each(world: World, tp: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, T.Any])]:  #107 (line in Coconut source)
    """
    The entities that have what's of type tp, which are found at once, each
    with what that is, which is found when its turn comes.
    """  #111 (line in Coconut source)
    _coconut_where_store_0 = storeOf(world, tp)  #113 (line in Coconut source)


    return ((ety, _coconut_where_store_0.__explGet__(ety)) for ety in _coconut_where_store_0.__explMembers__())  #112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #107 (line in Coconut source)


_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #120 (line in Coconut source)
def cmap(tp: TypeForm[_coconut_typevar_C_2], func: _coconut.typing.Callable[[_coconut_typevar_C_2], T.Any], to: T.Any=None) -> System[Unit]:  #116 (line in Coconut source)
    """
    cmap :: (Get w m cx, Members w m cx, Set w m cy) => (cx -> cy) -> SystemT w m ()
    -- writes func of the components of each entity that has those of type tp
    """  #120 (line in Coconut source)

    def change(world: World) -> None:  #122 (line in Coconut source)
        put = _writer(world, to)  #123 (line in Coconut source)
        consume((put(ety, func(x)) for ety, x in _each(world, tp)))  #124 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(change, None, lambda: {"World": lambda: World})  #122 (line in Coconut source)


    return _coconut_tail_call_of(acting)(change)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmap)  #116 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #129 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def cmapIf(  #129 (line in Coconut source)
    cond_tp: TypeForm[_coconut_typevar_P_0],  #130 (line in Coconut source)
    cond: _coconut.typing.Callable[[_coconut_typevar_P_0], bool],  #131 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_C_3],  #132 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_C_3], T.Any],  #133 (line in Coconut source)
    to: T.Any=None  #134 (line in Coconut source)
    ) -> System[Unit]:  #135 (line in Coconut source)
    """
    cmapIf :: (Get w m cx, Get w m cp, Members w m cx, Set w m cy)
        => (cp -> Bool) -> (cx -> cy) -> SystemT w m ()
    -- cmap for the entities that also have something of type cond_tp, for
    --  which cond is true
    """  #141 (line in Coconut source)

    def change(world: World) -> None:  #143 (line in Coconut source)
        put = _writer(world, to)  #144 (line in Coconut source)
        subject = storeOf(world, tp)  #145 (line in Coconut source)
        condition = storeOf(world, cond_tp)  #146 (line in Coconut source)
        consume(  #147 (line in Coconut source)
            (put(ety, func(T.cast(_coconut_typevar_C_3, subject.__explGet__(ety))))  #148 (line in Coconut source)
            for ety in subject.__explMembers__()  #149 (line in Coconut source)
            if condition.__explExists__(ety)  #150 (line in Coconut source)
            and cond(T.cast(_coconut_typevar_P_0, condition.__explGet__(ety)))))  #151 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(change, None, lambda: {"World": lambda: World})  #143 (line in Coconut source)


    return _coconut_tail_call_of(acting)(change)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmapIf)  #129 (line in Coconut source)


_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #157 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def cmapM(tp: TypeForm[_coconut_typevar_C_4], func: _coconut.typing.Callable[[_coconut_typevar_C_4], T.Any], to: T.Any=None) -> System[Unit]:  #157 (line in Coconut source)
    """
    cmapM :: (Get w m cx, Set w m cy, Members w m cx)
        => (cx -> SystemT w m cy) -> SystemT w m ()
    -- cmap for a func that gives systems, whose results are written
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(tp, lambda ety, x: func(x).__bind__(lambda y: set(Entity(ety), y, to)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmapM)  #157 (line in Coconut source)


_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def cmapM_(tp: TypeForm[_coconut_typevar_C_5], func: _coconut.typing.Callable[[_coconut_typevar_C_5], T.Any]) -> System[Unit]:  #166 (line in Coconut source)
    """
    cmapM_ :: (Get w m c, Members w m c) => (c -> SystemT w m ()) -> SystemT w m ()
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(_forEach)(tp, lambda _, x: func(x))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmapM_)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _forEach(tp: T.Any, func: _coconut.typing.Callable[[int, T.Any], T.Any]) -> System[Unit]:  #173 (line in Coconut source)
    """Run func(ety, x) for each entity that has something of type tp."""  #174 (line in Coconut source)
    return _coconut_tail_call_of(_members(tp).__bind__)(_coconut_lambda_partial(mapM_, lambda ety: get(tp, Entity(ety)).__bind__(_coconut_partial(func, ety))))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forEach)  #173 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _members(tp: T.Any) -> System[_coconut.typing.Sequence[int]]:  #178 (line in Coconut source)
    return _coconut_tail_call_of(asking)(  #178 (line in Coconut source)
        lambda world: storeOf(world, tp).__explMembers__())  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_members)  #178 (line in Coconut source)


_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def cfold(tp: TypeForm[_coconut_typevar_C_6], func: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_C_6], _coconut_typevar_A_0], start: _coconut_typevar_A_0) -> System[_coconut_typevar_A_0]:  #183 (line in Coconut source)
    """
    cfold :: (Members w m c, Get w m c) => (a -> c -> a) -> a -> SystemT w m a
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(asking)(lambda world: reduce(func, (x for _, x in _each(world, tp)), start))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfold)  #183 (line in Coconut source)


_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #190 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #190 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def cfoldM(tp: TypeForm[_coconut_typevar_C_7], func: _coconut.typing.Callable[[_coconut_typevar_A_1, _coconut_typevar_C_7], T.Any], start: _coconut_typevar_A_1) -> System[_coconut_typevar_A_1]:  #190 (line in Coconut source)
    """
    cfoldM :: (Members w m c, Get w m c) => (a -> c -> SystemT w m a) -> a -> SystemT w m a
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(_members(tp).__bind__)(_coconut_lambda_partial(  #194 (line in Coconut source)
        foldM, lambda acc, ety: get(tp, Entity(ety)).__bind__(_coconut_partial(func, acc)), start))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfoldM)  #190 (line in Coconut source)


_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #199 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def cfoldM_(tp: TypeForm[_coconut_typevar_C_8], func: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_C_8], T.Any], start: _coconut_typevar_A_2) -> System[Unit]:  #199 (line in Coconut source)
    """
    cfoldM_ :: (Members w m c, Get w m c) => (a -> c -> SystemT w m a) -> a -> SystemT w m ()
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(void)(cfoldM(tp, func, start))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cfoldM_)  #199 (line in Coconut source)


_coconut_typevar_C_9 = _coconut.typing.TypeVar("_coconut_typevar_C_9", infer_variance=True)  #206 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #206 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def collect(tp: TypeForm[_coconut_typevar_C_9], func: _coconut.typing.Callable[[_coconut_typevar_C_9], Maybe[_coconut_typevar_A_3]]) -> System[T.List[_coconut_typevar_A_3]]:  #206 (line in Coconut source)
    """
    collect :: (Get w m components, Members w m components) => (components -> Maybe a) -> SystemT w m [a]
    -- what's in each Just that func gives, in the order of the entities
    --  (Haskell's are the other way around). collect(tp, Just) is everything.
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(asking)(lambda world: [  #212 (line in Coconut source)
        found.x  #213 (line in Coconut source)
        for found in (func(T.cast(_coconut_typevar_C_9, x)) for _, x in _each(world, tp))  #214 (line in Coconut source)
        if (isinstance)(found, Just)])  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(collect)  #206 (line in Coconut source)


__all__ = [  #219 (line in Coconut source)
    "global_",  #220 (line in Coconut source)
    "runSystem",  #221 (line in Coconut source)
    "runWith",  #222 (line in Coconut source)
    "get",  #223 (line in Coconut source)
    "set",  #224 (line in Coconut source)
    "exists",  #225 (line in Coconut source)
    "destroy",  #226 (line in Coconut source)
    "modify",  #227 (line in Coconut source)
    "cmap",  #228 (line in Coconut source)
    "cmapIf",  #229 (line in Coconut source)
    "cmapM",  #230 (line in Coconut source)
    "cmapM_",  #231 (line in Coconut source)
    "cfold",  #232 (line in Coconut source)
    "cfoldM",  #233 (line in Coconut source)
    "cfoldM_",  #234 (line in Coconut source)
    "collect"]  #235 (line in Coconut source)
