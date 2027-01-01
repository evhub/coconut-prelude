#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb30cceb6

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Apecs/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Apecs.Core: entities, worlds, and what a store has to define.

A store is an object that keeps one type of component for any number of
entities. It's a subclass of Store that defines some of

    __explGet__(ety)        the component that an entity has
    __explExists__(ety)     whether it has one
    __explSet__(ety, x)     give it one
    __explDestroy__(ety)    take it away
    __explMembers__()       the entities that have one, as ints in some order

where ety is an int. They're ordinary methods that act when they're called,
since a system goes through many entities at a time: the functions of
Apecs.System make actions of them. What's called when a store is asked for
something that it doesn't define raises a TypeError, where Haskell has a
type error.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.classes import liftIO  #22 (line in Coconut source)
from prelude.base.deriving import deriving  #23 (line in Coconut source)
from prelude.base.deriving import Ord  #23 (line in Coconut source)
from prelude.base.instances import defines  #24 (line in Coconut source)
from prelude.base.instances import method  #24 (line in Coconut source)
from prelude.base.io import IO  #25 (line in Coconut source)
from prelude.base.types import Unit  #26 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #27 (line in Coconut source)
from prelude.util import type_parts  #28 (line in Coconut source)


@deriving(Ord)  #31 (line in Coconut source)
class Entity(_coconut.NamedTuple("Entity", [("unEntity", 'int')])):  #32 (line in Coconut source)
    """
    newtype Entity = Entity {unEntity :: Int}
    -- just a number; newEntity makes one, and a query for type
    --  (Position; Entity) says which entity each position is of
    """  #37 (line in Coconut source)

    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('unEntity',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        unEntity: int  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unEntity,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

    def __fromEnum__(self) -> int:  #39 (line in Coconut source)
        return self.unEntity  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def __toEnum__(n: int) -> Entity:  #42 (line in Coconut source)
        return _coconut_tail_call_of(Entity)(n)  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unEntity',))  #42 (line in Coconut source)

class Store():  #45 (line in Coconut source)
    """What stores are made from, where nothing is possible yet."""  #46 (line in Coconut source)

    #: whether the store is like a dict, so that a Cache can be around it
    cachable = False  #49 (line in Coconut source)

    def _cannot(self, what: str) -> T.NoReturn:  #51 (line in Coconut source)
        raise TypeError(f"can't {what} {self.shown()}")  #52 (line in Coconut source)


    def shown(self) -> str:  #54 (line in Coconut source)
        """What messages call the store."""  #55 (line in Coconut source)
        return f"a {type(self).__name__}"  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __explGet__(self, ety: int) -> T.Any:  #58 (line in Coconut source)
        return _coconut_tail_call_of(self._cannot)("get anything from")  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __explExists__(self, ety: int) -> bool:  #60 (line in Coconut source)
        return _coconut_tail_call_of(self._cannot)("get anything from")  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __explSet__(self, ety: int, x: T.Any) -> None:  #62 (line in Coconut source)
        return _coconut_tail_call_of(self._cannot)("write to")  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __explDestroy__(self, ety: int) -> None:  #64 (line in Coconut source)
        return _coconut_tail_call_of(self._cannot)("destroy anything in")  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(self._cannot)("go through the entities of")  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #66 (line in Coconut source)

class World(_coconut.NamedTuple("World", [("name", 'str'), ("stores", 'T.Mapping[T.Any, T.Any]')])):  #69 (line in Coconut source)
    """
    A game world: a store for each type of component. Apecs.TH's makeWorld
    makes the action that makes one.
    """  #73 (line in Coconut source)

    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('name', 'stores')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        name: str  #69 (line in Coconut source)
        stores: T.Mapping[T.Any, T.Any]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, stores,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

    def __repr__(self) -> str:  #75 (line in Coconut source)
        return f"<{self.name}>"  #75 (line in Coconut source)


    #: type SystemT w m = ReaderT w m
    #: -- what changes a world. Which world it is isn't part of the type here:
    #: --  a type of component that the world doesn't have is an error when it's
    #: --  asked for.

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'stores'))  #75 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #82 (line in Coconut source)
if TYPE_CHECKING:  #82 (line in Coconut source)
    SystemT = _coconut.TypeAliasType("SystemT", 'ReaderT[World, _coconut_typevar_M_0, _coconut_typevar_A_0]', type_params=(_coconut_typevar_M_0, _coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    SystemT = _coconut_type_alias('SystemT', 'ReaderT[World, _coconut_typevar_M_0, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_M_0, _coconut_typevar_A_0,))  #82 (line in Coconut source)


#: type System w = SystemT w IO
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #85 (line in Coconut source)
if TYPE_CHECKING:  #85 (line in Coconut source)
    System = _coconut.TypeAliasType("System", 'ReaderT[World, IO, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    System = _coconut_type_alias('System', 'ReaderT[World, IO, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #85 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def asking(func: _coconut.typing.Callable[[World], _coconut_typevar_A_2]) -> System[_coconut_typevar_A_2]:  #88 (line in Coconut source)
    """The system that gives what func finds in the world, or does to it."""  #89 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda world: liftIO(IO(lambda: func(world))))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asking)  #88 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def acting(func: _coconut.typing.Callable[[World], T.Any]) -> System[Unit]:  #93 (line in Coconut source)
    """The system that does what func does to the world."""  #94 (line in Coconut source)

    def act(world: World) -> Unit:  #96 (line in Coconut source)
        func(world)  #97 (line in Coconut source)
        return ()  #98 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(act, None, lambda: {"World": lambda: World, "Unit": lambda: Unit})  #96 (line in Coconut source)


    return _coconut_tail_call_of(asking)(act)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(acting)  #93 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #103 (line in Coconut source)

def component(storage: _coconut.typing.Callable[[T.Any], T.Any]) -> (_coconut.typing.Callable[[_coconut_typevar_C_0], _coconut_typevar_C_0]):  #103 (line in Coconut source)
    """
    class Component c where type Storage c
    -- a decorator that says how a type of component is stored, by a function
    --  from the type to a new store:

        @component(Map)
        data Position(x: float, y: float)

        @component(Cache$(100, Map))
        data Velocity(x: float, y: float)

    A union can be a component too, and so can a class that has been defined
    already: component(Unique)(Player).
    """  #117 (line in Coconut source)

    def decorate(tp: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #119 (line in Coconut source)
        cls: T.Any = tp  #120 (line in Coconut source)
        cls.__component__ = tp  # NOQA (this is what a decorator is for)  #121 (line in Coconut source)
        cls.__storage__ = staticmethod(storage)  # NOQA (this is what a decorator is for)  #122 (line in Coconut source)
        return tp  #123 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decorate, None, lambda: {"_coconut_typevar_C_0": lambda: _coconut_typevar_C_0})  #119 (line in Coconut source)


    return decorate  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(component)  #103 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def newStore(tp: T.Any) -> T.Any:  #128 (line in Coconut source)
        """
    explInit :: ExplInit m s => m s
    -- a new store for a type of component. A type of components with others
    --  inside, such as Child[Hitbox], has a static __newStore__ method that
    --  takes those others.
    """  #128 (line in Coconut source)

        _coconut_case_tp_0 = tp  #136 (line in Coconut source)
        if (defines)(type_parts(_coconut_case_tp_0)[0], "__newStore__"):  #136 (line in Coconut source)
            return (method(type_parts(_coconut_case_tp_0)[0], "__newStore__")(*type_parts(_coconut_case_tp_0)[1]))  #137 (line in Coconut source)
        _coconut_case_tp_1 = _coconut_sentinel  #139 (line in Coconut source)
        if (hasattr)(type_parts(_coconut_case_tp_1)[0], "__storage__"):  #139 (line in Coconut source)
            _coconut_where_cls_0: T.Any = type_parts(_coconut_case_tp_1)[0]  #140 (line in Coconut source)
            return _coconut_where_cls_0.__storage__(_coconut_where_cls_0)  #139 (line in Coconut source)

        _coconut_case_tp_2 = _coconut_sentinel  #141 (line in Coconut source)
        raise TypeError(  #142 (line in Coconut source)
            f"{_coconut_case_tp_2} isn't a component: write @component(Map) above it, or another store")  #143 (line in Coconut source)


else:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'T.Any'})  #128 (line in Coconut source)
    def newStore(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)
        """
    explInit :: ExplInit m s => m s
    -- a new store for a type of component. A type of components with others
    --  inside, such as Child[Hitbox], has a static __newStore__ method that
    --  takes those others.
    """  #128 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #128 (line in Coconut source)
        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #136 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #136 (line in Coconut source)
                if (defines)(type_parts(tp)[0], "__newStore__"):  #136 (line in Coconut source)

                    return _coconut_tail_call_of(method(type_parts(tp)[0], "__newStore__"))(*type_parts(tp)[1])  #137 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut_match_check_0 = False  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #139 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_1  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #139 (line in Coconut source)
                if (hasattr)(type_parts(tp)[0], "__storage__"):  #139 (line in Coconut source)

                    _coconut_where_cls_0: T.Any = type_parts(tp)[0]  #140 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_where_cls_0.__storage__)(_coconut_where_cls_0)  #139 (line in Coconut source)

                else:  #139 (line in Coconut source)
                    _coconut_match_check_0 = False  #139 (line in Coconut source)

        if not _coconut_match_check_0:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #141 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #141 (line in Coconut source)

                raise TypeError(  #142 (line in Coconut source)
                    f"{tp} isn't a component: write @component(Map) above it, or another store")  #143 (line in Coconut source)



        if _coconut_match_check_0 is False:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def newStore', _coconut_match_args, _coconut_match_kwargs)  #128 (line in Coconut source)




__all__ = [  #147 (line in Coconut source)
    "Entity",  #148 (line in Coconut source)
    "Store",  #149 (line in Coconut source)
    "World",  #150 (line in Coconut source)
    "SystemT",  #151 (line in Coconut source)
    "System",  #152 (line in Coconut source)
    "asking",  #153 (line in Coconut source)
    "acting",  #154 (line in Coconut source)
    "component",  #155 (line in Coconut source)
    "newStore"]  #156 (line in Coconut source)
