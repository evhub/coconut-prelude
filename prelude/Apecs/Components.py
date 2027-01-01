#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7e28f4f1

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Apecs/Components.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Apecs.Components: what systems can ask for besides components. A query is a
type: a component's own, or one that's made of others:

    type (Position; Velocity)       entities that have both
    type (Position; Not[Frozen])    entities that have one, but not the other
    type (Position; Maybe[Name])    a name too, if there is one
    Either[Circle, Square]          the second if there is one, or the first
    Filter[Player]                  that there is one, but not what it is
    type (Position; Entity)         which entity it is

What can be read can be written too. Systems find where to write a value by its
type: a tuple's elements each go to their own stores, Just(x) goes where x does,
and Not(Frozen) takes a component away. What a value's type doesn't tell is a
TypeError, as for nothing: say Not(Name) instead.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.Apecs.Core import Entity  #20 (line in Coconut source)
from prelude.Apecs.Core import Store  #20 (line in Coconut source)
from prelude.Apecs.Core import World  #20 (line in Coconut source)
from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #23 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #24 (line in Coconut source)
from prelude.util import type_parts  #25 (line in Coconut source)


# What there can be in a query:


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Not(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_0]):  #31 (line in Coconut source)
        __match_args__ = ('component',)  #31 (line in Coconut source)
        def __new__(cls, component: 'T.Any') -> 'Not[_coconut.typing.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def component(self) -> 'T.Any':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_Not(_coconut.NamedTuple("Not", [("component", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_C_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class Not(_coconut_data_fields_Not[_coconut_typevar_C_0], _coconut.typing.Generic[_coconut_typevar_C_0]):  #31 (line in Coconut source)
    """
    data Not a = Not
    -- that an entity has no component of a type. Writing Not(Velocity) takes
    --  the component away.
    """  #36 (line in Coconut source)

    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('component',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        component: T.Any  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (component,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

    @staticmethod  #38 (line in Coconut source)
    def __getStore__(world: World, tp: T.Any) -> Store:  #39 (line in Coconut source)
        return NotStore(tp, storeOf(world, tp))  #39 (line in Coconut source)


    def __explWrite__(self, world: World, ety: int) -> None:  #41 (line in Coconut source)
        storeOf(world, self.component).__explDestroy__(ety)  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('component',))  #42 (line in Coconut source)

_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields_Filter(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_C_1]):  #45 (line in Coconut source)
        __match_args__ = ('component',)  #45 (line in Coconut source)
        def __new__(cls, component: 'T.Any') -> 'Filter[_coconut.typing.Any]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def component(self) -> 'T.Any':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields_Filter(_coconut.NamedTuple("Filter", [("component", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_C_1]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class Filter(_coconut_data_fields_Filter[_coconut_typevar_C_1], _coconut.typing.Generic[_coconut_typevar_C_1]):  #45 (line in Coconut source)
    """
    data Filter c = Filter
    -- that an entity has a component of a type, without getting it
    """  #49 (line in Coconut source)

    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('component',)  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        component: T.Any  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (component,) = _coconut.data_field_getters(1)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    @staticmethod  #51 (line in Coconut source)
    def __getStore__(world: World, tp: T.Any) -> Store:  #52 (line in Coconut source)
        return FilterStore(tp, storeOf(world, tp))  #53 (line in Coconut source)


    # Their stores:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('component',))  #53 (line in Coconut source)

class NotStore(Store):  #59 (line in Coconut source)
    """newtype NotStore s = NotStore s"""  #60 (line in Coconut source)

    def __init__(self, tp: T.Any, inner: Store) -> None:  #62 (line in Coconut source)
        self.component = tp  #63 (line in Coconut source)
        self.inner = inner  #64 (line in Coconut source)


    def __explGet__(self, ety: int) -> Not[T.Any]:  #66 (line in Coconut source)
        return Not(self.component)  #66 (line in Coconut source)


    def __explExists__(self, ety: int) -> bool:  #68 (line in Coconut source)
        return not self.inner.__explExists__(ety)  #68 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __explSet__(self, ety: int, x: T.Any) -> None:  #70 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explDestroy__)(ety)  #70 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #70 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #70 (line in Coconut source)

class FilterStore(Store):  #73 (line in Coconut source)
    """newtype FilterStore s = FilterStore s"""  #74 (line in Coconut source)

    def __init__(self, tp: T.Any, inner: Store) -> None:  #76 (line in Coconut source)
        self.component = tp  #77 (line in Coconut source)
        self.inner = inner  #78 (line in Coconut source)


    def __explGet__(self, ety: int) -> Filter[T.Any]:  #80 (line in Coconut source)
        return Filter(self.component)  #80 (line in Coconut source)


    @_coconut_tco  #82 (line in Coconut source)
    def __explExists__(self, ety: int) -> bool:  #82 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explExists__)(ety)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explMembers__)()  #84 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #84 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #84 (line in Coconut source)

class EntityStore(Store):  #87 (line in Coconut source)
    """data EntityStore = EntityStore"""  #88 (line in Coconut source)

    @_coconut_tco  #90 (line in Coconut source)
    def __explGet__(self, ety: int) -> Entity:  #90 (line in Coconut source)
        return _coconut_tail_call_of(Entity)(ety)  #90 (line in Coconut source)


    def __explExists__(self, ety: int) -> bool:  #92 (line in Coconut source)
        return True  #92 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #92 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #92 (line in Coconut source)

class MaybeStore(Store):  #95 (line in Coconut source)
    """newtype MaybeStore s = MaybeStore s"""  #96 (line in Coconut source)

    def __init__(self, inner: Store) -> None:  #98 (line in Coconut source)
        self.inner = inner  #99 (line in Coconut source)


    @_coconut_tco  #101 (line in Coconut source)
    def __explGet__(self, ety: int) -> Maybe[T.Any]:  #101 (line in Coconut source)
        if self.inner.__explExists__(ety):  #102 (line in Coconut source)
            return _coconut_tail_call_of(Just)(self.inner.__explGet__(ety))  #102 (line in Coconut source)
        return nothing  #102 (line in Coconut source)


    def __explExists__(self, ety: int) -> bool:  #104 (line in Coconut source)
        return True  #104 (line in Coconut source)


    def __explSet__(self, ety: int, x: T.Any) -> None:  #106 (line in Coconut source)
        _coconut_case_match_to_0 = x  #107 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #108 (line in Coconut source)
            value = _coconut.unmatched  #108 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #108 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #108 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #108 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_0[0]  #108 (line in Coconut source)
                _coconut_case_match_check_0 = True  #108 (line in Coconut source)
        if _coconut_case_match_check_0:  #108 (line in Coconut source)
            value = _coconut_match_set_name_value  #108 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
            self.inner.__explSet__(ety, value)  #109 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #110 (line in Coconut source)
            self.inner.__explDestroy__(ety)  #111 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #111 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #111 (line in Coconut source)

class EitherStore(Store):  #114 (line in Coconut source)
    """data EitherStore sa sb = EitherStore sa sb"""  #115 (line in Coconut source)

    def __init__(self, left: Store, right: Store) -> None:  #117 (line in Coconut source)
        self.left = left  #118 (line in Coconut source)
        self.right = right  #119 (line in Coconut source)


    @_coconut_tco  #121 (line in Coconut source)
    def __explGet__(self, ety: int) -> Either[T.Any, T.Any]:  #121 (line in Coconut source)
        if self.right.__explExists__(ety):  #122 (line in Coconut source)
            return _coconut_tail_call_of(Right)(self.right.__explGet__(ety))  #122 (line in Coconut source)
        return _coconut_tail_call_of(Left)(self.left.__explGet__(ety))  #123 (line in Coconut source)


    @_coconut_tco  #126 (line in Coconut source)
    def __explExists__(self, ety: int) -> bool:  #126 (line in Coconut source)
        if TYPE_CHECKING:  #127 (line in Coconut source)
            return self.right.__explExists__(ety) or self.left.__explExists__(ety)  #127 (line in Coconut source)
        else:  #127 (line in Coconut source)
            _coconut_tail_operand_0 = self.right.__explExists__(ety)  #127 (line in Coconut source)
            if _coconut_tail_operand_0:  #127 (line in Coconut source)
                return _coconut_tail_operand_0  #127 (line in Coconut source)
            return _coconut_tail_call_of(self.left.__explExists__)(ety)  #127 (line in Coconut source)



    def __explSet__(self, ety: int, x: T.Any) -> None:  #129 (line in Coconut source)
        _coconut_case_match_to_1 = x  #130 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #131 (line in Coconut source)
        if TYPE_CHECKING:  #131 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #131 (line in Coconut source)
            _coconut_match_set_name_value = _coconut.unmatched  #131 (line in Coconut source)
            value = _coconut.unmatched  #131 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #131 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #131 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_1[0]  #131 (line in Coconut source)
                _coconut_case_match_check_1 = True  #131 (line in Coconut source)
        if _coconut_case_match_check_1:  #131 (line in Coconut source)
            value = _coconut_match_set_name_value  #131 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #131 (line in Coconut source)
            self.left.__explSet__(ety, value)  #132 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #133 (line in Coconut source)
            if TYPE_CHECKING:  #133 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #133 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #133 (line in Coconut source)
                value = _coconut.unmatched  #133 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #133 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #133 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_2[0]  #133 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_case_match_check_1:  #133 (line in Coconut source)
                value = _coconut_match_set_name_value  #133 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #133 (line in Coconut source)
                self.right.__explSet__(ety, value)  #134 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #130 (line in Coconut source)
                    _coconut.match_already_handled()  #130 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #130 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #130 (line in Coconut source)


    def __explDestroy__(self, ety: int) -> None:  #136 (line in Coconut source)
        self.left.__explDestroy__(ety)  #137 (line in Coconut source)
        self.right.__explDestroy__(ety)  #138 (line in Coconut source)


    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #140 (line in Coconut source)
        return sorted({*self.left.__explMembers__(), *self.right.__explMembers__()})  #141 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #141 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #141 (line in Coconut source)

class IdentityStore(Store):  #144 (line in Coconut source)
    """instance Has w m c => Has w m (Identity c)"""  #145 (line in Coconut source)

    def __init__(self, inner: Store) -> None:  #147 (line in Coconut source)
        self.inner = inner  #148 (line in Coconut source)


    @_coconut_tco  #150 (line in Coconut source)
    def __explGet__(self, ety: int) -> Identity[T.Any]:  #150 (line in Coconut source)
        return _coconut_tail_call_of(Identity)(  #150 (line in Coconut source)
            self.inner.__explGet__(ety))  #151 (line in Coconut source)


    @_coconut_tco  #154 (line in Coconut source)
    def __explExists__(self, ety: int) -> bool:  #154 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explExists__)(ety)  #154 (line in Coconut source)


    @_coconut_tco  #156 (line in Coconut source)
    def __explSet__(self, ety: int, x: T.Any) -> None:  #156 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explSet__)(ety, x.runIdentity)  #157 (line in Coconut source)


    @_coconut_tco  #159 (line in Coconut source)
    def __explDestroy__(self, ety: int) -> None:  #159 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explDestroy__)(ety)  #159 (line in Coconut source)


    @_coconut_tco  #161 (line in Coconut source)
    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #161 (line in Coconut source)
        return _coconut_tail_call_of(self.inner.__explMembers__)()  #161 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #161 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #161 (line in Coconut source)

class TupleStore(Store):  #164 (line in Coconut source)
    """
    instance (Has w m a, Has w m b) => Has w m (a, b)
    -- the entities are the first component's that have the others too, so
    --  put the rarest one first
    """  #169 (line in Coconut source)

    def __init__(self, parts: T.List[Store]) -> None:  #171 (line in Coconut source)
        self.parts = parts  #172 (line in Coconut source)


    def __explGet__(self, ety: int) -> T.Tuple[T.Any, ...]:  #174 (line in Coconut source)
        return tuple([part.__explGet__(ety) for part in self.parts])  #175 (line in Coconut source)


    def __explExists__(self, ety: int) -> bool:  #177 (line in Coconut source)
        return all((part.__explExists__(ety) for part in self.parts))  #178 (line in Coconut source)


    def __explSet__(self, ety: int, x: T.Any) -> None:  #180 (line in Coconut source)
        consume((part.__explSet__(ety, y) for part, y in zip(self.parts, x, strict=True)))  #181 (line in Coconut source)


    def __explDestroy__(self, ety: int) -> None:  #183 (line in Coconut source)
        consume((part.__explDestroy__(ety) for part in self.parts))  #184 (line in Coconut source)


    def __explMembers__(self) -> _coconut.typing.Sequence[int]:  #186 (line in Coconut source)
        _coconut_where_first_0, *_coconut_where_rest_0 = self.parts or [Store(),]  #190 (line in Coconut source)


        # Finding a store, and writing without one:


        return [ety for ety in _coconut_where_first_0.__explMembers__() if all(  #187 (line in Coconut source)
            (part.__explExists__(ety) for part in _coconut_where_rest_0))]  #188 (line in Coconut source)


    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #190 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #190 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def storeOf(world: World, tp: T.Any) -> Store:  #196 (line in Coconut source)
    """
    getStore :: Has w m c => SystemT w m (Storage c)
    -- the store for a query. A type of your own has one if it has a static
    --  __getStore__(world, *args) method, where args are its parameters.
    """  #201 (line in Coconut source)
    _coconut_where_found_0 = world.stores.get(tp)  #203 (line in Coconut source)


    if _coconut_where_found_0 is not None:  #202 (line in Coconut source)
        return _coconut_where_found_0  #202 (line in Coconut source)
    return _coconut_tail_call_of(_made_store)(world, *type_parts(tp))  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(storeOf)  #196 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _made_store(world: World, origin: T.Any, args: T.Tuple[T.Any, ...]) -> Store:  #206 (line in Coconut source)
        """storeOf for the parts of a type that isn't in the world as it is."""  #206 (line in Coconut source)

        _coconut_case_item_0 = origin  #209 (line in Coconut source)
        if _coconut.bool():  #209 (line in Coconut source)
            return TupleStore([storeOf(world, arg) for arg in args])  #209 (line in Coconut source)
        _coconut_case_item_1 = origin  #210 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #210 (line in Coconut source)
        _coconut_case_item_2 = args  #210 (line in Coconut source)
        if _coconut.bool():  #210 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #210 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #210 (line in Coconut source)
            _coconut_case_arg_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #210 (line in Coconut source)
            return MaybeStore(storeOf(world, _coconut_case_arg_0))  #210 (line in Coconut source)
        _coconut_case_item_3 = origin  #211 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #211 (line in Coconut source)
        _coconut_case_item_4 = args  #211 (line in Coconut source)
        if _coconut.bool():  #211 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #211 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #211 (line in Coconut source)
            a = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #211 (line in Coconut source)
            b = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #211 (line in Coconut source)
            return EitherStore(storeOf(world, a), storeOf(world, b))  #211 (line in Coconut source)
        _coconut_case_item_5 = origin  #212 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #212 (line in Coconut source)
        _coconut_case_item_6 = args  #212 (line in Coconut source)
        if _coconut.bool():  #212 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #212 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 1  #212 (line in Coconut source)
            _coconut_case_arg_1 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #212 (line in Coconut source)
            return IdentityStore(storeOf(world, _coconut_case_arg_1))  #212 (line in Coconut source)
        _coconut_case_item_7 = origin  #213 (line in Coconut source)
        if _coconut.bool():  #213 (line in Coconut source)
            return EntityStore()  #213 (line in Coconut source)
        _coconut_case_origin_0 = origin  #214 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__getStore__"):  #214 (line in Coconut source)
            return method(_coconut_case_origin_0, "__getStore__")(world, *args)  #215 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #216 (line in Coconut source)
        if _coconut_case_origin_1 in world.stores:  #216 (line in Coconut source)
            return world.stores[_coconut_case_origin_1]  #216 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #217 (line in Coconut source)
        raise TypeError(  #218 (line in Coconut source)
            f"{world.name} has no {getattr(_coconut_case_origin_2, '__name__', _coconut_case_origin_2)}: give it to makeWorld")  #219 (line in Coconut source)


else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('0 world, origin, args', {"world": 'World', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'Store'})  #206 (line in Coconut source)
    def _made_store(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)
        """storeOf for the parts of a type that isn't in the world as it is."""  #206 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #206 (line in Coconut source)
        if not _coconut_match_check_0:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("world" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                if _coconut_match_args[1] == tuple:  #209 (line in Coconut source)
                    _coconut_match_set_name_world = _coconut_match_args[0]  #209 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #209 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_3  #209 (line in Coconut source)
                    if not _coconut_match_kwargs:  #209 (line in Coconut source)
                        _coconut_match_check_0 = True  #209 (line in Coconut source)
            if _coconut_match_check_0:  #209 (line in Coconut source)
                world = _coconut_match_set_name_world  #209 (line in Coconut source)
                args = _coconut_match_set_name_args  #209 (line in Coconut source)

                return TupleStore([storeOf(world, arg) for arg in args])  #209 (line in Coconut source)

        if not _coconut_match_check_0:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("world" not in _coconut_match_kwargs):  #210 (line in Coconut source)
                if _coconut_match_args[1] == Maybe:  #210 (line in Coconut source)
                    _coconut_match_set_name_world = _coconut_match_args[0]  #210 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2]  #210 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 1):  #210 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_4[0]  #210 (line in Coconut source)
                        if not _coconut_match_kwargs:  #210 (line in Coconut source)
                            _coconut_match_check_0 = True  #210 (line in Coconut source)
            if _coconut_match_check_0:  #210 (line in Coconut source)
                world = _coconut_match_set_name_world  #210 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #210 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #210 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(world, ==Maybe, (arg,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #210 (line in Coconut source)

                return MaybeStore(storeOf(world, arg))  #210 (line in Coconut source)

        if not _coconut_match_check_0:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("world" not in _coconut_match_kwargs):  #211 (line in Coconut source)
                if _coconut_match_args[1] == Either:  #211 (line in Coconut source)
                    _coconut_match_set_name_world = _coconut_match_args[0]  #211 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2]  #211 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #211 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_5[0]  #211 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_5[1]  #211 (line in Coconut source)
                        if not _coconut_match_kwargs:  #211 (line in Coconut source)
                            _coconut_match_check_0 = True  #211 (line in Coconut source)
            if _coconut_match_check_0:  #211 (line in Coconut source)
                world = _coconut_match_set_name_world  #211 (line in Coconut source)
                a = _coconut_match_set_name_a  #211 (line in Coconut source)
                b = _coconut_match_set_name_b  #211 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #211 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(world, ==Either, (a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)

                return EitherStore(storeOf(world, a), storeOf(world, b))  #211 (line in Coconut source)

        if not _coconut_match_check_0:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("world" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                if _coconut_match_args[1] == Identity:  #212 (line in Coconut source)
                    _coconut_match_set_name_world = _coconut_match_args[0]  #212 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #212 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 1):  #212 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_6[0]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_0 = True  #212 (line in Coconut source)
            if _coconut_match_check_0:  #212 (line in Coconut source)
                world = _coconut_match_set_name_world  #212 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #212 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #212 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(world, ==Identity, (arg,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #212 (line in Coconut source)

                return IdentityStore(storeOf(world, arg))  #212 (line in Coconut source)

        if not _coconut_match_check_0:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 3:  #213 (line in Coconut source)
                if _coconut_match_args[1] == Entity:  #213 (line in Coconut source)
                    if not _coconut_match_kwargs:  #213 (line in Coconut source)
                        _coconut_match_check_0 = True  #213 (line in Coconut source)
            if _coconut_match_check_0:  #213 (line in Coconut source)

                return EntityStore()  #213 (line in Coconut source)

        if not _coconut_match_check_0:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("world" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("world")  #214 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #214 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #214 (line in Coconut source)
                _coconut_match_set_name_world = _coconut_match_temp_7  #214 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_8  #214 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_9  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_0 = True  #214 (line in Coconut source)
            if _coconut_match_check_0:  #214 (line in Coconut source)
                world = _coconut_match_set_name_world  #214 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #214 (line in Coconut source)
                args = _coconut_match_set_name_args  #214 (line in Coconut source)
                if (defines)(origin, "__getStore__"):  #214 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__getStore__"))(world, *args)  #215 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_0 = False  #214 (line in Coconut source)

        if not _coconut_match_check_0:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("world" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #216 (line in Coconut source)
                _coconut_match_set_name_world = _coconut_match_args[0]  #216 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_0 = True  #216 (line in Coconut source)
            if _coconut_match_check_0:  #216 (line in Coconut source)
                world = _coconut_match_set_name_world  #216 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #216 (line in Coconut source)
                if origin in world.stores:  #216 (line in Coconut source)

                    return world.stores[origin]  #216 (line in Coconut source)
                else:  #216 (line in Coconut source)
                    _coconut_match_check_0 = False  #216 (line in Coconut source)

        if not _coconut_match_check_0:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("world" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #217 (line in Coconut source)
                _coconut_match_set_name_world = _coconut_match_args[0]  #217 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_0 = True  #217 (line in Coconut source)
            if _coconut_match_check_0:  #217 (line in Coconut source)
                world = _coconut_match_set_name_world  #217 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #217 (line in Coconut source)

                raise TypeError(  #218 (line in Coconut source)
                    f"{world.name} has no {getattr(origin, '__name__', origin)}: give it to makeWorld")  #219 (line in Coconut source)



        if _coconut_match_check_0 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _made_store', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)




def write(world: World, ety: int, x: T.Any) -> None:  #223 (line in Coconut source)
    """
    Give an entity a component, or whatever else the value x says. A type of
    your own can say how with an __explWrite__(world, ety) method.
    """  #227 (line in Coconut source)
    store = world.stores.get(getattr(x, "__component__", None))  #228 (line in Coconut source)
    if store is None:  #229 (line in Coconut source)
        _write(world, ety, x)  #230 (line in Coconut source)
    else:  #231 (line in Coconut source)
        store.__explSet__(ety, x)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #223 (line in Coconut source)


if TYPE_CHECKING:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    def _write(world: World, ety: int, x: T.Any) -> None:  #235 (line in Coconut source)
        """write for a value that isn't one of the world's components."""  #235 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        _coconut_case_item_8 = x  #238 (line in Coconut source)
        if _coconut.bool():  #238 (line in Coconut source)
            xs = _coconut_sentinel  #238 (line in Coconut source)
            consume((write(world, ety, x) for x in xs))  #239 (line in Coconut source)
            return None  #238 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #240 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #240 (line in Coconut source)
            return write(world, ety, _coconut_case_x_0)  #240 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #241 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #241 (line in Coconut source)
            return write(world, ety, _coconut_case_x_1)  #241 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #242 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #242 (line in Coconut source)
            return write(world, ety, _coconut_case_x_2)  #242 (line in Coconut source)
        if _coconut.isinstance(x, Identity):  #243 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #243 (line in Coconut source)
            return write(world, ety, _coconut_case_x_3)  #243 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #244 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #244 (line in Coconut source)
            raise TypeError(  #245 (line in Coconut source)
                "nothing doesn't say what to take away: write Not(Component), or say what type is written")  #246 (line in Coconut source)
        _coconut_case_x_4 = _coconut_sentinel  #248 (line in Coconut source)
        if (defines)(_coconut_case_x_4, "__explWrite__"):  #248 (line in Coconut source)
            return method(_coconut_case_x_4, "__explWrite__")(world, ety)  #249 (line in Coconut source)
        _coconut_case_x_5 = _coconut_sentinel  #250 (line in Coconut source)
        raise TypeError(f"{world.name} has no store for {_coconut_case_x_5!r}")  #251 (line in Coconut source)


else:  #235 (line in Coconut source)
    @_coconut_tco  #235 (line in Coconut source)
    @_coconut_match_params('0 world, ety, x', {"world": 'World', "ety": 'int', "x": 'T.Any', "return": 'None'})  #235 (line in Coconut source)
    def _write(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #235 (line in Coconut source)
        """write for a value that isn't one of the world's components."""  #235 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #235 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #235 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #235 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #235 (line in Coconut source)
        if not _coconut_match_check_1:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("world" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ety" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("world")  #238 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ety")  #238 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #238 (line in Coconut source)
                _coconut_match_set_name_world = _coconut_match_temp_10  #238 (line in Coconut source)
                _coconut_match_set_name_ety = _coconut_match_temp_11  #238 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_12):  #238 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_12  #238 (line in Coconut source)
                    if not _coconut_match_kwargs:  #238 (line in Coconut source)
                        _coconut_match_check_1 = True  #238 (line in Coconut source)
            if _coconut_match_check_1:  #238 (line in Coconut source)
                world = _coconut_match_set_name_world  #238 (line in Coconut source)
                ety = _coconut_match_set_name_ety  #238 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #238 (line in Coconut source)

                consume((write(world, ety, x) for x in xs))  #239 (line in Coconut source)

        if not _coconut_match_check_1:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("world" not in _coconut_match_kwargs) and ("ety" not in _coconut_match_kwargs):  #240 (line in Coconut source)
                _coconut_match_set_name_world = _coconut_match_args[0]  #240 (line in Coconut source)
                _coconut_match_set_name_ety = _coconut_match_args[1]  #240 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #240 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Just, 'Just', 1)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #240 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_1 = True  #240 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #240 (line in Coconut source)
                        _coconut_match_check_1 = None  #240 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, Just, 'Just', 1, ())  #240 (line in Coconut source)
            if _coconut_match_check_1:  #240 (line in Coconut source)
                world = _coconut_match_set_name_world  #240 (line in Coconut source)
                ety = _coconut_match_set_name_ety  #240 (line in Coconut source)
                x = _coconut_match_set_name_x  #240 (line in Coconut source)

                return _coconut_tail_call_of(write)(world, ety, x)  #240 (line in Coconut source)

        if not _coconut_match_check_1:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("world" not in _coconut_match_kwargs) and ("ety" not in _coconut_match_kwargs):  #241 (line in Coconut source)
                _coconut_match_set_name_world = _coconut_match_args[0]  #241 (line in Coconut source)
                _coconut_match_set_name_ety = _coconut_match_args[1]  #241 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #241 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Left, 'Left', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #241 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_1 = True  #241 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #241 (line in Coconut source)
                        _coconut_match_check_1 = None  #241 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, Left, 'Left', 1, ())  #241 (line in Coconut source)
            if _coconut_match_check_1:  #241 (line in Coconut source)
                world = _coconut_match_set_name_world  #241 (line in Coconut source)
                ety = _coconut_match_set_name_ety  #241 (line in Coconut source)
                x = _coconut_match_set_name_x  #241 (line in Coconut source)

                return _coconut_tail_call_of(write)(world, ety, x)  #241 (line in Coconut source)

        if not _coconut_match_check_1:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("world" not in _coconut_match_kwargs) and ("ety" not in _coconut_match_kwargs):  #242 (line in Coconut source)
                _coconut_match_set_name_world = _coconut_match_args[0]  #242 (line in Coconut source)
                _coconut_match_set_name_ety = _coconut_match_args[1]  #242 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2]  #242 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #242 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Right, 'Right', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #242 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18[0]  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_1 = True  #242 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #242 (line in Coconut source)
                        _coconut_match_check_1 = None  #242 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_17, Right, 'Right', 1, ())  #242 (line in Coconut source)
            if _coconut_match_check_1:  #242 (line in Coconut source)
                world = _coconut_match_set_name_world  #242 (line in Coconut source)
                ety = _coconut_match_set_name_ety  #242 (line in Coconut source)
                x = _coconut_match_set_name_x  #242 (line in Coconut source)

                return _coconut_tail_call_of(write)(world, ety, x)  #242 (line in Coconut source)

        if not _coconut_match_check_1:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("world" not in _coconut_match_kwargs) and ("ety" not in _coconut_match_kwargs):  #243 (line in Coconut source)
                _coconut_match_set_name_world = _coconut_match_args[0]  #243 (line in Coconut source)
                _coconut_match_set_name_ety = _coconut_match_args[1]  #243 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Identity if TYPE_CHECKING or _coconut_type(Identity) is _coconut_type else _coconut_checkable(Identity)):  #243 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #243 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_1 = True  #243 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #243 (line in Coconut source)
                        _coconut_match_check_1 = None  #243 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, Identity, 'Identity', 1, ())  #243 (line in Coconut source)
            if _coconut_match_check_1:  #243 (line in Coconut source)
                world = _coconut_match_set_name_world  #243 (line in Coconut source)
                ety = _coconut_match_set_name_ety  #243 (line in Coconut source)
                x = _coconut_match_set_name_x  #243 (line in Coconut source)

                return _coconut_tail_call_of(write)(world, ety, x)  #243 (line in Coconut source)

        if not _coconut_match_check_1:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #244 (line in Coconut source)
            if _coconut_match_args_len == 3:  #244 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #244 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_1 = True  #244 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #244 (line in Coconut source)
                        _coconut_match_check_1 = None  #244 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, Nothing, 'Nothing', 0, ())  #244 (line in Coconut source)
            if _coconut_match_check_1:  #244 (line in Coconut source)

                raise TypeError(  #245 (line in Coconut source)
                    "nothing doesn't say what to take away: write Not(Component), or say what type is written")  #246 (line in Coconut source)

        if not _coconut_match_check_1:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("world" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ety" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("world")  #248 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ety")  #248 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #248 (line in Coconut source)
                _coconut_match_set_name_world = _coconut_match_temp_23  #248 (line in Coconut source)
                _coconut_match_set_name_ety = _coconut_match_temp_24  #248 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_25  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_1 = True  #248 (line in Coconut source)
            if _coconut_match_check_1:  #248 (line in Coconut source)
                world = _coconut_match_set_name_world  #248 (line in Coconut source)
                ety = _coconut_match_set_name_ety  #248 (line in Coconut source)
                x = _coconut_match_set_name_x  #248 (line in Coconut source)
                if (defines)(x, "__explWrite__"):  #248 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__explWrite__"))(world, ety)  #249 (line in Coconut source)
                else:  #248 (line in Coconut source)
                    _coconut_match_check_1 = False  #248 (line in Coconut source)

        if not _coconut_match_check_1:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("world" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_set_name_world = _coconut_match_args[0]  #250 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #250 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_1 = True  #250 (line in Coconut source)
            if _coconut_match_check_1:  #250 (line in Coconut source)
                world = _coconut_match_set_name_world  #250 (line in Coconut source)
                x = _coconut_match_set_name_x  #250 (line in Coconut source)

                raise TypeError(f"{world.name} has no store for {x!r}")  #251 (line in Coconut source)



        if not _coconut_match_check_1:  #235 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #235 (line in Coconut source)




__all__ = [  #254 (line in Coconut source)
    "Not",  #255 (line in Coconut source)
    "Filter",  #256 (line in Coconut source)
    "NotStore",  #257 (line in Coconut source)
    "FilterStore",  #258 (line in Coconut source)
    "EntityStore",  #259 (line in Coconut source)
    "MaybeStore",  #260 (line in Coconut source)
    "EitherStore",  #261 (line in Coconut source)
    "IdentityStore",  #262 (line in Coconut source)
    "TupleStore",  #263 (line in Coconut source)
    "storeOf",  #264 (line in Coconut source)
    "write"]  #265 (line in Coconut source)
