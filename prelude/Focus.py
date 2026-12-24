#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5b527843

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../prelude-source/Focus.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Focus (the focus package): what to do with one element of a data structure,
which may or may not be there.

A Focus is a pair of actions, for when the element is missing and for when
it's present, that both result in what to do with it (a Change). Being a
monad, focuses are put together out of others, and the whole of one only
looks the element up once:

    @do
    async def pop_or(default: int) -> Focus[int, int]:
        found = await lookupAndDelete
        return pure(fromMaybe(default, found))

StmContainers' containers have a focus function to run one with, and
focusMaybe runs one on a Maybe. This module is meant to be imported qualified.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)

from prelude.base.classes import Monadic  #21 (line in Coconut source)
from prelude.base.classes import fmap  #21 (line in Coconut source)
from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.classes import mappend  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.classes import seqM  #21 (line in Coconut source)
from prelude.base.deriving import deriving  #22 (line in Coconut source)
from prelude.base.deriving import Ord  #22 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Nothing  #23 (line in Coconut source)
from prelude.base.types import Unit  #23 (line in Coconut source)
from prelude.base.types import maybe  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #24 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #24 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #24 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #24 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #24 (line in Coconut source)
from prelude.Control.Monad.State import State  #25 (line in Coconut source)
from prelude.Control.Monad.State import runState  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Change: 'Change[_coconut.typing.Any]'  #29 (line in Coconut source)
@deriving(Ord)  #28 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Change'))  #29 (line in Coconut source)
class _coconut_union_Change(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
    """
    data Change a = Leave | Remove | Set a
    -- what to do with an element
    """  #33 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Change[_coconut.typing.Any]], ...]]'  #29 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Change[_coconut.typing.Any]]]'  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        _coconut_union_variants = ('Leave', 'Remove', 'Set')  #29 (line in Coconut source)

    def __fmap__(self: _coconut.typing.Union[Leave[_coconut_typevar_A_0], Remove[_coconut_typevar_A_0], Set[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Change[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)
        return Set(func(self.element)) if (isinstance)(self, Set) else self  #40 (line in Coconut source)


    def __mappend__(self: _coconut.typing.Union[Leave[_coconut_typevar_A_0], Remove[_coconut_typevar_A_0], Set[_coconut_typevar_A_0]], other: Change[T.Any]) -> Change[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
        return self if (isinstance)(other, Leave) else other  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    def __mempty__() -> Change[T.Any]:  #46 (line in Coconut source)
        return Leave()  #46 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)
class Leave(_coconut_union_Change[_coconut_typevar_A_0], _coconut.collections.namedtuple("Leave", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class Remove(_coconut_union_Change[_coconut_typevar_A_0], _coconut.collections.namedtuple("Remove", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_data_fields_Set(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __match_args__ = ('element',)  #36 (line in Coconut source)
        def __new__(cls, element: '_coconut_typevar_A_0'):  #36 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #36 (line in Coconut source)
        @_coconut.property  #36 (line in Coconut source)
        def element(self) -> '_coconut_typevar_A_0':  #36 (line in Coconut source)
            raise _coconut.NotImplementedError()  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    class _coconut_data_fields_Set(_coconut.typing.NamedTuple("Set", [("element", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
        __slots__ = ()  #36 (line in Coconut source)
class Set(_coconut_union_Change[_coconut_typevar_A_0], _coconut_data_fields_Set[_coconut_typevar_A_0], _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('element',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        element: _coconut_typevar_A_0  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #36 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    Change = _coconut.typing.Union[Leave[_coconut_typevar_A_0], Remove[_coconut_typevar_A_0], Set[_coconut_typevar_A_0]]  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _coconut_union_Change.__union_variants__ = (Leave, Remove, Set)  #29 (line in Coconut source)
    _coconut_union_Change.__union__ = _coconut_union_Change  #29 (line in Coconut source)
    Change = _coconut_union_Change  #29 (line in Coconut source)

_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #56 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #61 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_Focus(_coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_1]):  #49 (line in Coconut source)
        __match_args__ = ('absent', 'present')  #49 (line in Coconut source)
        def __new__(cls, absent: 'T.Any', present: '_coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]') -> 'Focus[_coconut_typevar_E_0, _coconut.typing.Any]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def absent(self) -> 'T.Any':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def present(self) -> '_coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_Focus(_coconut.typing.NamedTuple("Focus", [("absent", 'T.Any'), ("present", '_coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_1]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
class Focus(_coconut_data_fields_Focus[_coconut_typevar_E_0, _coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_1]):  #49 (line in Coconut source)
    """
    data Focus element m result = Focus (m (result, Change element)) (element -> m (result, Change element))
    -- what to do if there's no element, and if there is
    """  #53 (line in Coconut source)

    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('absent', 'present')  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        absent: T.Any  #49 (line in Coconut source)
        present: _coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (absent, present,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

    @staticmethod  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Focus[T.Any, _coconut_typevar_B_0]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(cases)((x, Leave()), lambda _: (x, Leave()))  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Focus[_coconut_typevar_E_0, _coconut_typevar_B_1]:  #58 (line in Coconut source)
        return _coconut_tail_call_of(_changing)(lambda _, x, change: (func(x), change), self)  #59 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Focus[_coconut_typevar_E_0, _coconut_typevar_B_2]]) -> Focus[_coconut_typevar_E_0, _coconut_typevar_B_2]:  #61 (line in Coconut source)
        return Focus(  #61 (line in Coconut source)
            (bind)(self.absent, (lambda found: _then(found, func, nothing))),  #62 (line in Coconut source)
            lambda x: (bind)(self.present(x), (lambda found: _then(found, func, Just(x)))))  #63 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def __lift__(m: T.Any) -> Focus[T.Any, T.Any]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(((lambda found: Focus(found, lambda _: found))))(fmap(_coconut_complex_partial((_coconut_comma_op), {1: Leave()}, 2, ()), m))  #68 (line in Coconut source)


    def __repr__(self) -> str:  #70 (line in Coconut source)
        return "<Focus>"  #70 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('absent', 'present'))  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def _run_on(element: Maybe[T.Any], focus: Focus[T.Any, T.Any]) -> T.Any:  #73 (line in Coconut source)
    if (isinstance)(element, Just):  #74 (line in Coconut source)
        return _coconut_tail_call_of(focus.present)(element.x)  #74 (line in Coconut source)
    return focus.absent  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_on)  #73 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _then(found: (_coconut.typing.Tuple[T.Any, Change[T.Any]]), func: _coconut.typing.Callable[[T.Any], T.Any], element: Maybe[T.Any]) -> T.Any:  #77 (line in Coconut source)
    """The rest of a focus, on what the first part of it has left of the element."""  #78 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda after: (after[0], mappend(found[1], after[1])), _run_on(  #79 (line in Coconut source)
        _changed(element, found[1]), (asTypeOf)(func(found[0]), _nothing_to_do)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #77 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def _changed(element: Maybe[T.Any], change: Change[T.Any]) -> Maybe[T.Any]:  #84 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #84 (line in Coconut source)
            if _coconut.isinstance(change, Leave) or _coconut.isinstance(change, Remove) or _coconut.isinstance(change, Set):  #84 (line in Coconut source)
                pass  #84 (line in Coconut source)
            else:  #84 (line in Coconut source)
                _coconut.match_must_be_total(change)  #84 (line in Coconut source)
        if _coconut.isinstance(change, Leave):  #86 (line in Coconut source)
            return element  #86 (line in Coconut source)
        if _coconut.isinstance(change, Remove):  #87 (line in Coconut source)
            return nothing  #87 (line in Coconut source)
        if _coconut.isinstance(change, Set):  #88 (line in Coconut source)
            x = change.element  #88 (line in Coconut source)
            return Just(x)  #88 (line in Coconut source)


        raise _coconut.NotImplementedError  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('2 element, change', {"element": 'Maybe[T.Any]', "change": 'Change[T.Any]', "return": 'Maybe[T.Any]'})  #85 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("element" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_element = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leave):  #86 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Leave, 'Leave', 0)  #86 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                element = _coconut_match_set_name_element  #86 (line in Coconut source)

                return element  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 2:  #87 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Remove):  #87 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Remove, 'Remove', 0)  #87 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)

                return nothing  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 2:  #88 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Set):  #88 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Set, 'Set', 1)  #88 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #88 (line in Coconut source)



        if _coconut_match_check_0 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed:', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




def _changing(func: _coconut.typing.Callable[[Maybe[T.Any], T.Any, Change[T.Any]], (_coconut.typing.Tuple[T.Any, Change[T.Any]])], focus: Focus[T.Any, T.Any]) -> Focus[T.Any, T.Any]:  #91 (line in Coconut source)
    """A focus with func called on the element, result, and change."""  #92 (line in Coconut source)
    return Focus(  #93 (line in Coconut source)
        (fmap)(lambda found: func(nothing, *found), focus.absent),  #94 (line in Coconut source)
        lambda x: (fmap)(lambda found: func(Just(x), *found), focus.present(x)))  #95 (line in Coconut source)


# (put, for a Maybe that says what's there, and not whether it changes)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changing)  #91 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _put(x: Maybe[T.Any]) -> Change[T.Any]:  #100 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Remove(), lambda y: Set(y), x)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #100 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def focusMaybe(focus: Focus[T.Any, T.Any], element: Maybe[T.Any]) -> T.Any:  #103 (line in Coconut source)
    """
    focusMaybe :: Monad m => Focus a m b -> Maybe a -> m (b, Maybe a)
    -- (not in the focus package) runs a focus on an element that may be there
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda found: (found[0], _changed(element, found[1])), _run_on(element, focus))  #108 (line in Coconut source)


# Making focuses out of functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focusMaybe)  #103 (line in Coconut source)


def cases(absent: (_coconut.typing.Tuple[T.Any, Change[T.Any]]), present: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, Change[T.Any]])]) -> Focus[T.Any, T.Any]:  #114 (line in Coconut source)
    """
    cases :: Monad m => (b, Change a) -> (a -> (b, Change a)) -> Focus a m b
    """  #117 (line in Coconut source)
    return Focus(pure(absent), _coconut_base_compose(present, (pure, 0, False)))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cases)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def unitCases(  #121 (line in Coconut source)
    absent: Change[T.Any],  #122 (line in Coconut source)
    present: _coconut.typing.Callable[[T.Any], Change[T.Any]]  #123 (line in Coconut source)
    ) -> Focus[T.Any, Unit]:  #124 (line in Coconut source)
    """
    unitCases :: Monad m => Change a -> (a -> Change a) -> Focus a m ()
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(cases)(((), absent), lambda x: ((), present(x)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unitCases)  #121 (line in Coconut source)


def casesM(absent: T.Any, present: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, T.Any]:  #131 (line in Coconut source)
    """
    casesM :: m (b, Change a) -> (a -> m (b, Change a)) -> Focus a m b
    """  #134 (line in Coconut source)
    return Focus(absent, present)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(casesM)  #131 (line in Coconut source)


def unitCasesM(absent: T.Any, present: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, Unit]:  #138 (line in Coconut source)
    """
    unitCasesM :: Monad m => m (Change a) -> (a -> m (Change a)) -> Focus a m ()
    """  #141 (line in Coconut source)
    return Focus(  #142 (line in Coconut source)
        (fmap)(lambda change: ((), change), absent),  #143 (line in Coconut source)
        lambda x: (fmap)(lambda change: ((), change), present(x)))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unitCasesM)  #138 (line in Coconut source)


_nothing_to_do: Focus[T.Any, Unit] = unitCases(Leave(), const(Leave()))  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)


# Reading:

#: member :: Monad m => Focus a m Bool
member: Focus[T.Any, bool] = cases((False, Leave()), lambda _: (True, Leave()))  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)

#: lookup :: Monad m => Focus a m (Maybe a)
lookup: Focus[T.Any, Maybe[T.Any]] = cases((nothing, Leave()), lambda x: (Just(x), Leave()))  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def lookupWithDefault(default: _coconut_typevar_A_2) -> Focus[_coconut_typevar_A_2, _coconut_typevar_A_2]:  #160 (line in Coconut source)
    """
    lookupWithDefault :: Monad m => a -> Focus a m a
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(cases)((default, Leave()), lambda x: (x, Leave()))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupWithDefault)  #160 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def lookupWithDefaultM(default: T.Any) -> Focus[T.Any, T.Any]:  #167 (line in Coconut source)
    """
    lookupWithDefaultM :: Monad m => m a -> Focus a m a
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(casesM)((fmap)(lambda x: (x, Leave()), default), lambda x: pure((x, Leave())))  #171 (line in Coconut source)


# Changing:

#: delete :: Monad m => Focus a m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupWithDefaultM)  #167 (line in Coconut source)


delete: Focus[T.Any, Unit] = unitCases(Leave(), const(Remove()))  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)

#: lookupAndDelete :: Monad m => Focus a m (Maybe a)
lookupAndDelete: Focus[T.Any, Maybe[T.Any]] = cases(  #180 (line in Coconut source)
    (nothing, Leave()), lambda x: (Just(x), Remove()))  #181 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #180 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #185 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def insert(x: _coconut_typevar_A_3) -> Focus[_coconut_typevar_A_3, Unit]:  #185 (line in Coconut source)
    """
    insert :: Monad m => a -> Focus a m ()
    """  #188 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Set(x), const(Set(x)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #185 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def insertM(m: T.Any) -> Focus[T.Any, Unit]:  #192 (line in Coconut source)
    """
    insertM :: Monad m => m a -> Focus a m ()
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(fmap(Set, m), const(fmap(Set, m)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertM)  #192 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #199 (line in Coconut source)
def insertOrMerge(merge: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4], x: _coconut_typevar_A_4) -> Focus[_coconut_typevar_A_4, Unit]:  #199 (line in Coconut source)
    """
    insertOrMerge :: Monad m => (a -> a -> a) -> a -> Focus a m ()
    -- merge(new, old), if there's an old one
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Set(x), lambda old: Set(merge(x, old)))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertOrMerge)  #199 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def insertOrMergeM(merge: _coconut.typing.Callable[[T.Any, T.Any], T.Any], m: T.Any) -> Focus[T.Any, Unit]:  #207 (line in Coconut source)
    """
    insertOrMergeM :: Monad m => (a -> a -> m a) -> m a -> Focus a m ()
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(fmap(Set, m), lambda old: (bind)(m, (lambda x: (fmap)(Set, merge(x, old)))))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertOrMergeM)  #207 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #214 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def alter(func: _coconut.typing.Callable[[Maybe[_coconut_typevar_A_5]], Maybe[_coconut_typevar_A_5]]) -> Focus[_coconut_typevar_A_5, Unit]:  #214 (line in Coconut source)
    """
    alter :: Monad m => (Maybe a -> Maybe a) -> Focus a m ()
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(maybe(Leave(), lambda x: Set(x), func(nothing)), lambda x: _put(func(Just(x))))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #214 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def alterM(func: _coconut.typing.Callable[[Maybe[T.Any]], T.Any]) -> Focus[T.Any, Unit]:  #221 (line in Coconut source)
    """
    alterM :: Monad m => (Maybe a -> m (Maybe a)) -> Focus a m ()
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(  #225 (line in Coconut source)
        (fmap)(_coconut_lambda_partial(maybe, Leave(), lambda x: Set(x)), func(nothing)),  #226 (line in Coconut source)
        lambda x: (fmap)(_put, func(Just(x))))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterM)  #221 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #231 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def adjust(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]) -> Focus[_coconut_typevar_A_6, Unit]:  #231 (line in Coconut source)
    """
    adjust :: Monad m => (a -> a) -> Focus a m ()
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Leave(), _coconut_base_compose(func, (Set, 0, False)))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def adjustM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, Unit]:  #238 (line in Coconut source)
    """
    adjustM :: Monad m => (a -> m a) -> Focus a m ()
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(pure(Leave()), lambda x: fmap(Set, func(x)))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustM)  #238 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #245 (line in Coconut source)

@_coconut_tco  #245 (line in Coconut source)
def update(func: _coconut.typing.Callable[[_coconut_typevar_A_7], Maybe[_coconut_typevar_A_7]]) -> Focus[_coconut_typevar_A_7, Unit]:  #245 (line in Coconut source)
    """
    update :: Monad m => (a -> Maybe a) -> Focus a m ()
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Leave(), _coconut_base_compose(func, (_put, 0, False)))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def updateM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, Unit]:  #252 (line in Coconut source)
    """
    updateM :: Monad m => (a -> m (Maybe a)) -> Focus a m ()
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(pure(Leave()), lambda x: fmap(_put, func(x)))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateM)  #252 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #259 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #259 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def accessAndAdjust(access: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_8], func: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_S_0]) -> Focus[_coconut_typevar_S_0, Maybe[_coconut_typevar_A_8]]:  #259 (line in Coconut source)
    """
    accessAndAdjust :: Monad m => (s -> a) -> (s -> s) -> Focus s m (Maybe a)
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(liftStateFn)(lambda s: (access(s), func(s)))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accessAndAdjust)  #259 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #266 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #266 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def liftState(state: State[_coconut_typevar_S_1, _coconut_typevar_A_9]) -> Focus[_coconut_typevar_S_1, Maybe[_coconut_typevar_A_9]]:  #266 (line in Coconut source)
    """
    liftState :: Monad m => State s a -> Focus s m (Maybe a)
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(liftStateFn)(_coconut_partial(runState, state))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftState)  #266 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #273 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #273 (line in Coconut source)

@_coconut_tco  #273 (line in Coconut source)
def liftStateFn(func: _coconut.typing.Callable[[_coconut_typevar_S_2], (_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_S_2])]) -> Focus[_coconut_typevar_S_2, Maybe[_coconut_typevar_A_10]]:  #273 (line in Coconut source)
    """
    liftStateFn :: Monad m => (s -> (a, s)) -> Focus s m (Maybe a)
    """  #276 (line in Coconut source)
    return _coconut_tail_call_of(cases)((nothing, Leave()), lambda s: ((lambda found: (Just(found[0]), Set(found[1]))))(func(s)))  #277 (line in Coconut source)


# Composition:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftStateFn)  #273 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def mappingInput(  #283 (line in Coconut source)
    there: _coconut.typing.Callable[[T.Any], T.Any],  #284 (line in Coconut source)
    back: _coconut.typing.Callable[[T.Any], T.Any],  #285 (line in Coconut source)
    focus: Focus[T.Any, T.Any]  #286 (line in Coconut source)
    ) -> Focus[T.Any, T.Any]:  #287 (line in Coconut source)
    """
    mappingInput :: Monad m => (a -> b) -> (b -> a) -> Focus a m x -> Focus b m x
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(  #291 (line in Coconut source)
        lambda _, x, change: (x, fmap(there, change)),  #292 (line in Coconut source)
        Focus(focus.absent, _coconut_base_compose(back, (focus.present, 0, False))))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mappingInput)  #283 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def extractingInput(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, T.Any]:  #297 (line in Coconut source)
    """
    extractingInput :: Monad m => Focus a m b -> Focus a m (b, Maybe a)
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda element, x, change: ((x, element), change), focus)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractingInput)  #297 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def projectingChange(  #304 (line in Coconut source)
    func: _coconut.typing.Callable[[Change[T.Any]], T.Any],  #305 (line in Coconut source)
    focus: Focus[T.Any, T.Any]  #306 (line in Coconut source)
    ) -> Focus[T.Any, T.Any]:  #307 (line in Coconut source)
    """
    projectingChange :: Monad m => (Change a -> c) -> Focus a m b -> Focus a m (b, c)
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda _, x, change: ((x, func(change)), change), focus)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(projectingChange)  #304 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def extractingChange(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, T.Any]:  #314 (line in Coconut source)
    """
    extractingChange :: Monad m => Focus a m b -> Focus a m (b, Change a)
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(projectingChange)(ident, focus)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractingChange)  #314 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def testingIfModifies(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, (_coconut.typing.Tuple[T.Any, bool])]:  #321 (line in Coconut source)
    """
    testingIfModifies :: Monad m => Focus a m b -> Focus a m (b, Bool)
    -- whether it changes the element at all
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(projectingChange)(lambda change: not (isinstance)(change, Leave), focus)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingIfModifies)  #321 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def testingIfRemoves(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, (_coconut.typing.Tuple[T.Any, bool])]:  #329 (line in Coconut source)
    """
    testingIfRemoves :: Monad m => Focus a m b -> Focus a m (b, Bool)
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(projectingChange)(lambda change: (isinstance)(change, Remove), focus)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingIfRemoves)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def testingIfInserts(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, (_coconut.typing.Tuple[T.Any, bool])]:  #336 (line in Coconut source)
    """
    testingIfInserts :: Monad m => Focus a m b -> Focus a m (b, Bool)
    -- whether there was no element, and now there is
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(testingSizeChange)(False, False, True, focus)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingIfInserts)  #336 (line in Coconut source)


if TYPE_CHECKING:  #344 (line in Coconut source)
    def _size_change(sizes: (_coconut.typing.Tuple[T.Any, T.Any, T.Any]), element: Maybe[T.Any], change: Change[T.Any]) -> T.Any:  #344 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #344 (line in Coconut source)
            if _coconut.isinstance(sizes, _coconut.tuple) and _coconut.len(sizes) == 3:  #344 (line in Coconut source)
                pass  #344 (line in Coconut source)
            else:  #344 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(sizes, sizes if not _coconut.isinstance(sizes, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #344 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #346 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
        _coconut_case_item_0 = sizes  #346 (line in Coconut source)
        _coconut_case_item_1 = element  #346 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #346 (line in Coconut source)
        _coconut_case_item_2 = change  #346 (line in Coconut source)
        if _coconut.bool():  #346 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #346 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 3  #346 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #346 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Set)  #346 (line in Coconut source)
            more = _coconut_case_item_0[2]  # pyright: ignore[reportGeneralTypeIssues]  #346 (line in Coconut source)
            return more  #346 (line in Coconut source)
        _coconut_case_item_3 = sizes  #347 (line in Coconut source)
        _coconut_case_item_4 = element  #347 (line in Coconut source)
        _coconut_case_item_5 = change  #347 (line in Coconut source)
        if _coconut.bool():  #347 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #347 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 3  #347 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #347 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Remove)  #347 (line in Coconut source)
            fewer = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #347 (line in Coconut source)
            return fewer  #347 (line in Coconut source)
        if _coconut.isinstance(sizes, _coconut.abc.Sequence) and _coconut.len(sizes) == 3:  #348 (line in Coconut source)
            same = sizes[1]  # pyright: ignore[reportGeneralTypeIssues]  #348 (line in Coconut source)
            return same  #348 (line in Coconut source)


        raise _coconut.NotImplementedError  #344 (line in Coconut source)
else:  #344 (line in Coconut source)
    @_coconut_match_params('3 sizes, element, change', {"sizes": '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])', "element": 'Maybe[T.Any]', "change": 'Change[T.Any]', "return": 'T.Any'})  #344 (line in Coconut source)
    def _size_change(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #344 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #344 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #344 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #344 (line in Coconut source)
        if not _coconut_match_check_1:  #346 (line in Coconut source)
            if _coconut_match_args_len == 3:  #346 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #346 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #346 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #346 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3) and (_coconut.isinstance(_coconut_match_temp_7, Nothing)) and (_coconut.isinstance(_coconut_match_temp_8, Set)):  #346 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_6[2]  #346 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #346 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, Set, 'Set', 1)  #346 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_1 = True  #346 (line in Coconut source)
            if _coconut_match_check_1:  #346 (line in Coconut source)
                more = _coconut_match_set_name_more  #346 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #346 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _size_change:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #346 (line in Coconut source)

                return more  #346 (line in Coconut source)

        if not _coconut_match_check_1:  #347 (line in Coconut source)
            if not TYPE_CHECKING:  #347 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 3 else -1  #347 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #347 (line in Coconut source)
                if _coconut_match_args_len == 3:  #347 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #347 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #347 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2]  #347 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 3) and (_coconut.isinstance(_coconut_match_temp_12, Just)) and (_coconut.isinstance(_coconut_match_temp_13, Remove)):  #347 (line in Coconut source)
                        _coconut_match_set_name_fewer = _coconut_match_temp_11[0]  #347 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Remove, 'Remove', 0)  #347 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #347 (line in Coconut source)
                            if not _coconut_match_kwargs:  #347 (line in Coconut source)
                                _coconut_match_check_1 = True  #347 (line in Coconut source)
                if _coconut_match_check_1:  #347 (line in Coconut source)
                    fewer = _coconut_match_set_name_fewer  #347 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #347 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _size_change:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #347 (line in Coconut source)

                    return fewer  #347 (line in Coconut source)

        if not _coconut_match_check_1:  #348 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #348 (line in Coconut source)
                if _coconut_match_args_len == 3:  #348 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #348 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 3):  #348 (line in Coconut source)
                        _coconut_match_set_name_same = _coconut_match_temp_16[1]  #348 (line in Coconut source)
                        if not _coconut_match_kwargs:  #348 (line in Coconut source)
                            _coconut_match_check_1 = True  #348 (line in Coconut source)
                if _coconut_match_check_1:  #348 (line in Coconut source)
                    same = _coconut_match_set_name_same  #348 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #348 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _size_change:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #348 (line in Coconut source)

                    return same  #348 (line in Coconut source)



        if _coconut_match_check_1 is False:  #344 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _size_change:', _coconut_match_args, _coconut_match_kwargs)  #344 (line in Coconut source)




@_coconut_tco  #351 (line in Coconut source)
def testingSizeChange(  #351 (line in Coconut source)
    fewer: T.Any,  #352 (line in Coconut source)
    same: T.Any,  #353 (line in Coconut source)
    more: T.Any,  #354 (line in Coconut source)
    focus: Focus[T.Any, T.Any]  #355 (line in Coconut source)
    ) -> Focus[T.Any, T.Any]:  #356 (line in Coconut source)
    """
    testingSizeChange :: Monad m => sizeChange -> sizeChange -> sizeChange -> Focus a m b -> Focus a m (b, sizeChange)
    -- which of these happens to the number of elements
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(  #361 (line in Coconut source)
        lambda element, x, change: (  #362 (line in Coconut source)
            (x, _size_change((fewer, same, more), element, change)), change),  #363 (line in Coconut source)
        focus)  #365 (line in Coconut source)


# STM:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingSizeChange)  #351 (line in Coconut source)


if TYPE_CHECKING:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    def _new_variable(found: (_coconut.typing.Tuple[T.Any, Change[T.Any]])) -> STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]:  #372 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #372 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.tuple) and _coconut.len(found) == 2:  #372 (line in Coconut source)
                pass  #372 (line in Coconut source)
            else:  #372 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(found, found if not _coconut.isinstance(found, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #372 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #374 (line in Coconut source)
            _coconut_case_item_6 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #374 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Set)  #374 (line in Coconut source)
            _coconut_case_x_0 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #374 (line in Coconut source)
            new = _coconut_case_item_6.element  #374 (line in Coconut source)
            return (fmap)(lambda tvar: (_coconut_case_x_0, Set(tvar)), newTVar(new))  #374 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2:  #375 (line in Coconut source)
            _coconut_case_x_1 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #375 (line in Coconut source)
            return STM.__pure__((_coconut_case_x_1, Leave()))  #375 (line in Coconut source)


        raise _coconut.NotImplementedError  #372 (line in Coconut source)
else:  #372 (line in Coconut source)
    @_coconut_tco  #372 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": '(_coconut.typing.Tuple[T.Any, Change[T.Any]])', "return": 'STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]'})  #373 (line in Coconut source)
    def _new_variable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #372 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #372 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #372 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #372 (line in Coconut source)
        if not _coconut_match_check_2:  #374 (line in Coconut source)
            if _coconut_match_args_len == 1:  #374 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #374 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #374 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17[0]  #374 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17[1]  #374 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Set):  #374 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, Set, 'Set', 1)  #374 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #374 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut_match_temp_19[0]  #374 (line in Coconut source)
                            if not _coconut_match_kwargs:  #374 (line in Coconut source)
                                _coconut_match_check_2 = True  #374 (line in Coconut source)
            if _coconut_match_check_2:  #374 (line in Coconut source)
                x = _coconut_match_set_name_x  #374 (line in Coconut source)
                new = _coconut_match_set_name_new  #374 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #374 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _new_variable:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #374 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda tvar: (x, Set(tvar)), newTVar(new))  #374 (line in Coconut source)

        if not _coconut_match_check_2:  #375 (line in Coconut source)
            if _coconut_match_args_len == 1:  #375 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #375 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #375 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20[0]  #375 (line in Coconut source)
                    if not _coconut_match_kwargs:  #375 (line in Coconut source)
                        _coconut_match_check_2 = True  #375 (line in Coconut source)
            if _coconut_match_check_2:  #375 (line in Coconut source)
                x = _coconut_match_set_name_x  #375 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #375 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _new_variable:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #375 (line in Coconut source)

                return _coconut_tail_call_of(STM.__pure__)((x, Leave()))  #375 (line in Coconut source)



        if _coconut_match_check_2 is False:  #372 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _new_variable:', _coconut_match_args, _coconut_match_kwargs)  #372 (line in Coconut source)




if TYPE_CHECKING:  #378 (line in Coconut source)
    @_coconut_tco  #378 (line in Coconut source)
    def _write_variable(tvar: TVar[T.Any], found: (_coconut.typing.Tuple[T.Any, Change[T.Any]])) -> STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]:  #378 (line in Coconut source)

        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #380 (line in Coconut source)
            _coconut_case_item_7 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #380 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Set)  #380 (line in Coconut source)
            x = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #380 (line in Coconut source)
            new = _coconut_case_item_7.element  #380 (line in Coconut source)
            return (seqM)(writeTVar(tvar, new), STM.__pure__((x, Leave())))  #380 (line in Coconut source)
        _coconut_case_found_0 = _coconut_sentinel  #381 (line in Coconut source)
        return STM.__pure__(_coconut_case_found_0)  #381 (line in Coconut source)


else:  #378 (line in Coconut source)
    @_coconut_tco  #378 (line in Coconut source)
    @_coconut_match_params('0 tvar, found', {"tvar": 'TVar[T.Any]', "found": '(_coconut.typing.Tuple[T.Any, Change[T.Any]])', "return": 'STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]'})  #379 (line in Coconut source)
    def _write_variable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #378 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
        if not _coconut_match_check_3:  #380 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tvar" not in _coconut_match_kwargs):  #380 (line in Coconut source)
                _coconut_match_set_name_tvar = _coconut_match_args[0]  #380 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #380 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #380 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21[0]  #380 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21[1]  #380 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Set):  #380 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, Set, 'Set', 1)  #380 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #380 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut_match_temp_23[0]  #380 (line in Coconut source)
                            if not _coconut_match_kwargs:  #380 (line in Coconut source)
                                _coconut_match_check_3 = True  #380 (line in Coconut source)
            if _coconut_match_check_3:  #380 (line in Coconut source)
                tvar = _coconut_match_set_name_tvar  #380 (line in Coconut source)
                x = _coconut_match_set_name_x  #380 (line in Coconut source)
                new = _coconut_match_set_name_new  #380 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #380 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _write_variable:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #380 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(tvar, new), STM.__pure__((x, Leave())))  #380 (line in Coconut source)

        if not _coconut_match_check_3:  #381 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #381 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #381 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_24  #381 (line in Coconut source)
                if not _coconut_match_kwargs:  #381 (line in Coconut source)
                    _coconut_match_check_3 = True  #381 (line in Coconut source)
            if _coconut_match_check_3:  #381 (line in Coconut source)
                found = _coconut_match_set_name_found  #381 (line in Coconut source)

                return _coconut_tail_call_of(STM.__pure__)(found)  #381 (line in Coconut source)



        if _coconut_match_check_3 is False:  #378 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_variable:', _coconut_match_args, _coconut_match_kwargs)  #378 (line in Coconut source)




def onTVarValue(focus: Focus[T.Any, T.Any]) -> Focus[TVar[T.Any], T.Any]:  #384 (line in Coconut source)
    """
    onTVarValue :: Focus a STM b -> Focus (TVar a) STM b
    """  #387 (line in Coconut source)
    return Focus(  #388 (line in Coconut source)
        (bind)(focus.absent, _new_variable),  #389 (line in Coconut source)
        lambda tvar: (bind)((bind)(readTVar(tvar), focus.present), _coconut_partial(_write_variable, tvar)))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onTVarValue)  #384 (line in Coconut source)


__all__ = [  #394 (line in Coconut source)
    "Focus",  #395 (line in Coconut source)
    "focusMaybe",  #396 (line in Coconut source)
    "Change",  #397 (line in Coconut source)
    "cases",  #398 (line in Coconut source)
    "unitCases",  #399 (line in Coconut source)
    "casesM",  #400 (line in Coconut source)
    "unitCasesM",  #401 (line in Coconut source)
    "member",  #402 (line in Coconut source)
    "lookup",  #403 (line in Coconut source)
    "lookupWithDefault",  #404 (line in Coconut source)
    "lookupWithDefaultM",  #405 (line in Coconut source)
    "delete",  #406 (line in Coconut source)
    "lookupAndDelete",  #407 (line in Coconut source)
    "insert",  #408 (line in Coconut source)
    "insertM",  #409 (line in Coconut source)
    "insertOrMerge",  #410 (line in Coconut source)
    "insertOrMergeM",  #411 (line in Coconut source)
    "alter",  #412 (line in Coconut source)
    "alterM",  #413 (line in Coconut source)
    "adjust",  #414 (line in Coconut source)
    "adjustM",  #415 (line in Coconut source)
    "update",  #416 (line in Coconut source)
    "updateM",  #417 (line in Coconut source)
    "accessAndAdjust",  #418 (line in Coconut source)
    "liftState",  #419 (line in Coconut source)
    "liftStateFn",  #420 (line in Coconut source)
    "mappingInput",  #421 (line in Coconut source)
    "extractingInput",  #422 (line in Coconut source)
    "projectingChange",  #423 (line in Coconut source)
    "extractingChange",  #424 (line in Coconut source)
    "testingIfModifies",  #425 (line in Coconut source)
    "testingIfRemoves",  #426 (line in Coconut source)
    "testingIfInserts",  #427 (line in Coconut source)
    "testingSizeChange",  #428 (line in Coconut source)
    "onTVarValue",  #429 (line in Coconut source)
    "Leave",  #430 (line in Coconut source)
    "Remove",  #431 (line in Coconut source)
    "Set"]  #432 (line in Coconut source)
