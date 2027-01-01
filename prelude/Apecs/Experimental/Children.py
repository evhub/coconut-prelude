#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf04ff388

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Apecs/Experimental/Children.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Apecs.Experimental.Children: components that belong to a parent, which can
have any number of them, each on an entity of its own.

    initWorld = makeWorld("World", [Ship, Child[Cannon]])

    newEntity(Child(ship, Cannon(3)))       a cannon of a ship's
    get(ChildList[Cannon], ship)            the entities of its cannons
    destroy(ChildList[Cannon], ship)        takes all of them away
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
from collections import defaultdict  #13 (line in Coconut source)

from prelude.Apecs.Components import storeOf  #15 (line in Coconut source)
from prelude.Apecs.Core import Entity  #16 (line in Coconut source)
from prelude.Apecs.Core import newStore  #16 (line in Coconut source)
from prelude.Apecs.Core import Store  #16 (line in Coconut source)
from prelude.Apecs.Core import World  #16 (line in Coconut source)
from prelude.Apecs.Stores import _name  # NOQA (private)  #17 (line in Coconut source)
from prelude.base.types import error  #18 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #19 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #19 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #22 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Child(_coconut.typing.Tuple['Entity', '_coconut_typevar_C_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0]):  #22 (line in Coconut source)
        __match_args__ = ('parent', 'component')  #22 (line in Coconut source)
        def __new__(cls, parent: 'Entity', component: '_coconut_typevar_C_0'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def parent(self) -> 'Entity':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def component(self) -> '_coconut_typevar_C_0':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Child(_coconut.NamedTuple("Child", [("parent", 'Entity'), ("component", '_coconut_typevar_C_0')]), _coconut.typing.Generic[_coconut_typevar_C_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class Child(_coconut_data_fields_Child[_coconut_typevar_C_0], _coconut.typing.Generic[_coconut_typevar_C_0]):  #22 (line in Coconut source)
    """
    data Child c = Child !Entity !c
    -- a component and the entity that it belongs to. The world has the type
    --  Child[Cannon] in place of Cannon.
    """  #27 (line in Coconut source)

    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('parent', 'component')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        parent: Entity  #22 (line in Coconut source)
        component: _coconut_typevar_C_0  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parent, component,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    @staticmethod  #29 (line in Coconut source)
    def __newStore__(tp: T.Any) -> Store:  #30 (line in Coconut source)
        return Children(tp, newStore(tp))  #30 (line in Coconut source)


    def __explWrite__(self, world: World, ety: int) -> None:  #32 (line in Coconut source)
        component: T.Any = self.component  #33 (line in Coconut source)
        _children(world, component.__component__).__explSet__(ety, self)  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parent', 'component'))  #34 (line in Coconut source)

_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #37 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_fields_ChildValue(_coconut.typing.Tuple['_coconut_typevar_C_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_1]):  #37 (line in Coconut source)
        __match_args__ = ('component',)  #37 (line in Coconut source)
        def __new__(cls, component: '_coconut_typevar_C_1'):  #37 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def component(self) -> '_coconut_typevar_C_1':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_ChildValue(_coconut.NamedTuple("ChildValue", [("component", '_coconut_typevar_C_1')]), _coconut.typing.Generic[_coconut_typevar_C_1]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class ChildValue(_coconut_data_fields_ChildValue[_coconut_typevar_C_1], _coconut.typing.Generic[_coconut_typevar_C_1]):  #37 (line in Coconut source)
    """
    newtype ChildValue c = ChildValue c
    -- a query for only the component, and not its parent
    """  #41 (line in Coconut source)

    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('component',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        component: _coconut_typevar_C_1  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (component,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

    @staticmethod  #43 (line in Coconut source)
    def __getStore__(world: World, tp: T.Any) -> Store:  #44 (line in Coconut source)
        return ChildValueStore(_children(world, tp))  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('component',))  #45 (line in Coconut source)

_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #48 (line in Coconut source)
    class _coconut_data_fields_ChildList(_coconut.typing.Tuple['NonEmpty[Entity]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_2]):  #48 (line in Coconut source)
        __match_args__ = ('children',)  #48 (line in Coconut source)
        def __new__(cls, children: 'NonEmpty[Entity]') -> 'ChildList[_coconut.typing.Any]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
        @_coconut.property  #48 (line in Coconut source)
        def children(self) -> 'NonEmpty[Entity]':  #48 (line in Coconut source)
            raise _coconut.NotImplementedError()  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    class _coconut_data_fields_ChildList(_coconut.NamedTuple("ChildList", [("children", 'NonEmpty[Entity]')]), _coconut.typing.Generic[_coconut_typevar_C_2]):  #48 (line in Coconut source)
        __slots__ = ()  #48 (line in Coconut source)
class ChildList(_coconut_data_fields_ChildList[_coconut_typevar_C_2], _coconut.typing.Generic[_coconut_typevar_C_2]):  #48 (line in Coconut source)
    """
    newtype ChildList c = ChildList (NonEmpty Entity)
    -- a query for all of the children of a parent
    """  #52 (line in Coconut source)

    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('children',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        children: NonEmpty[Entity]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (children,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

    @staticmethod  #54 (line in Coconut source)
    def __getStore__(world: World, tp: T.Any) -> Store:  #55 (line in Coconut source)
        return ChildListStore(_children(world, tp))  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('children',))  #56 (line in Coconut source)

def _children(world: World, tp: T.Any) -> Children:  #59 (line in Coconut source)
    return T.cast(  #59 (line in Coconut source)
        T.Any, storeOf(world, Child[tp]))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_children)  #59 (line in Coconut source)


class Children(Store):  #64 (line in Coconut source)
    """
    data Children s = Children
        { childrenParentToChildren :: !(IORef (IntMap IntSet))
        , childrenChildToParent :: !(IORef (IntMap Int))
        , childrenDelegate :: !s
        }
    """  #71 (line in Coconut source)

    def __init__(self, tp: T.Any, inner: Store) -> None:  #73 (line in Coconut source)
        self.component = tp  #74 (line in Coconut source)
        self.inner = inner  #75 (line in Coconut source)
        self.parents: T.Dict[int, int] = {}  #76 (line in Coconut source)
        self.families: T.DefaultDict[int, T.Set[int]] = defaultdict(set)  #77 (line in Coconut source)


    def shown(self) -> str:  #79 (line in Coconut source)
        return f"children in {self.inner.shown()}"  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __explGet__(self, ety: int) -> Child[T.Any]:  #81 (line in Coconut source)
        if ety in self.parents:  #83 (line in Coconut source)
            return Child(Entity(self.parents[ety]), self.inner.__explGet__(ety))  #82 (line in Coconut source)
        return _coconut_tail_call_of(_no_parent)(self.component, ety)  #83 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __explExists__(self, ety: int) -> bool:  #86 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explExists__)(ety)  #86 (line in Coconut source)


    def __explSet__(self, ety: int, x: T.Any) -> None:  #88 (line in Coconut source)
        self._leave(ety)  #89 (line in Coconut source)
        self.inner.__explSet__(ety, x.component)  #90 (line in Coconut source)
        self.parents[ety] = x.parent.unEntity  # NOQA (stores are what changes)  #91 (line in Coconut source)
        self.families[x.parent.unEntity].add(ety)  # NOQA (a store)  #92 (line in Coconut source)


    def __explDestroy__(self, ety: int) -> None:  #94 (line in Coconut source)
        self._leave(ety)  #95 (line in Coconut source)
        self.inner.__explDestroy__(ety)  #96 (line in Coconut source)


    @_coconut_tco  #98 (line in Coconut source)
    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #98 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explMembers__)()  #98 (line in Coconut source)


    def _leave(self, ety: int) -> None:  #100 (line in Coconut source)
        """Forget whose child an entity is."""  #101 (line in Coconut source)
        parent = self.parents.pop(ety, None)  #102 (line in Coconut source)
        if parent is not None:  #103 (line in Coconut source)
            self.families[parent].discard(ety)  # NOQA (a store)  #104 (line in Coconut source)
            if not self.families[parent]:  #105 (line in Coconut source)
                self.families.pop(parent)  # NOQA (a store)  #106 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (a store)  #106 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (a store)  #106 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def _no_parent(tp: T.Any, ety: int) -> T.Any:  #109 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #109 (line in Coconut source)
        f"Reading non-existent parent entity for child component of type {_name(tp)} for child entity {ety}")  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_parent)  #109 (line in Coconut source)


class ChildValueStore(Store):  #114 (line in Coconut source)
    """newtype ChildValueStore s = ChildValueStore (Children s)"""  #115 (line in Coconut source)

    def __init__(self, children: Children) -> None:  #117 (line in Coconut source)
        self.inner = children.inner  #118 (line in Coconut source)


    def __explGet__(self, ety: int) -> ChildValue[T.Any]:  #120 (line in Coconut source)
        return ChildValue(self.inner.__explGet__(ety))  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def __explExists__(self, ety: int) -> bool:  #123 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explExists__)(ety)  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #125 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explMembers__)()  #125 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #125 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #125 (line in Coconut source)

class ChildListStore(Store):  #128 (line in Coconut source)
    """newtype ChildListStore s = ChildListStore (Children s)"""  #129 (line in Coconut source)

    def __init__(self, children: Children) -> None:  #131 (line in Coconut source)
        self.children = children  #132 (line in Coconut source)


    @_coconut_tco  #134 (line in Coconut source)
    def __explGet__(self, ety: int) -> ChildList[T.Any]:  #134 (line in Coconut source)
        if self.__explExists__(ety):  #138 (line in Coconut source)
            return ChildList(  #135 (line in Coconut source)
                    fromList([Entity(child) for child in sorted(self.children.families[ety])]))  #136 (line in Coconut source)
        return _coconut_tail_call_of(_no_parent)(self.children.component, ety)  #138 (line in Coconut source)


    def __explExists__(self, ety: int) -> bool:  #141 (line in Coconut source)
        return ety in self.children.families  #141 (line in Coconut source)


    def __explDestroy__(self, ety: int) -> None:  #143 (line in Coconut source)
        consume(  #144 (line in Coconut source)
            (self.children.__explDestroy__(child)  #145 (line in Coconut source)
            for child in sorted(self.children.families.get(ety, ()))))  #146 (line in Coconut source)


    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #149 (line in Coconut source)
        return sorted(self.children.families)  #149 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #149 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #149 (line in Coconut source)

__all__ = ["Child", "ChildValue", "ChildList"]  #152 (line in Coconut source)
