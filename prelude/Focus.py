#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x23a23325

# Compiled with Coconut version 3.4.0-post_dev36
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
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #23 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #23 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #23 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #23 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #23 (line in Coconut source)
from prelude.Control.Monad.State import State  #24 (line in Coconut source)
from prelude.Control.Monad.State import runState  #24 (line in Coconut source)
from prelude.util import deriving  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Change: 'Change[_coconut.typing.Any]'  #28 (line in Coconut source)
class _coconut_union_Change(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data Change a = Leave | Remove | Set a
    -- what to do with an element
    """  #32 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Change[_coconut.typing.Any]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Change[_coconut.typing.Any]]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Leave', 'Remove', 'Set')  #28 (line in Coconut source)

    def __fmap__(self: _coconut.typing.Union[Leave[_coconut_typevar_A_0], Remove[_coconut_typevar_A_0], Set[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Change[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #38 (line in Coconut source)
        return Set(func(self.element)) if (isinstance)(self, Set) else self  #39 (line in Coconut source)


    def __mappend__(self: _coconut.typing.Union[Leave[_coconut_typevar_A_0], Remove[_coconut_typevar_A_0], Set[_coconut_typevar_A_0]], other: Change[T.Any]) -> Change[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
        return self if (isinstance)(other, Leave) else other  #42 (line in Coconut source)


    @staticmethod  #44 (line in Coconut source)
    def __mempty__() -> Change[T.Any]:  #45 (line in Coconut source)
        return Leave()  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #28 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Change'))(_coconut_union_Change)  #28 (line in Coconut source)
class Leave(_coconut_union_Change[_coconut_typevar_A_0], _coconut.collections.namedtuple("Leave", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class Remove(_coconut_union_Change[_coconut_typevar_A_0], _coconut.collections.namedtuple("Remove", ()), _coconut.union_variant):  #34 (line in Coconut source)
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

if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_data_fields_Set(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __match_args__ = ('element',)  #35 (line in Coconut source)
        def __new__(cls, element: '_coconut_typevar_A_0'):  #35 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #35 (line in Coconut source)
        @_coconut.property  #35 (line in Coconut source)
        def element(self) -> '_coconut_typevar_A_0':  #35 (line in Coconut source)
            raise _coconut.NotImplementedError()  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    class _coconut_data_fields_Set(_coconut.typing.NamedTuple("Set", [("element", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #35 (line in Coconut source)
        __slots__ = ()  #35 (line in Coconut source)
class Set(_coconut_union_Change[_coconut_typevar_A_0], _coconut_data_fields_Set[_coconut_typevar_A_0], _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('element',)  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        element: _coconut_typevar_A_0  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #35 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    Change = _coconut.typing.Union[Leave[_coconut_typevar_A_0], Remove[_coconut_typevar_A_0], Set[_coconut_typevar_A_0]]  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_Change.__union_variants__ = (Leave, Remove, Set)  #28 (line in Coconut source)
    _coconut_union_Change.__union__ = _coconut_union_Change  #28 (line in Coconut source)
    Change = _coconut_union_Change  #28 (line in Coconut source)

deriving("Ord")(Change)  #48 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #60 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #51 (line in Coconut source)
    class _coconut_data_fields_Focus(_coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_1]):  #51 (line in Coconut source)
        __match_args__ = ('absent', 'present')  #51 (line in Coconut source)
        def __new__(cls, absent: 'T.Any', present: '_coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]') -> 'Focus[_coconut_typevar_E_0, _coconut.typing.Any]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def absent(self) -> 'T.Any':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
        @_coconut.property  #51 (line in Coconut source)
        def present(self) -> '_coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]':  #51 (line in Coconut source)
            raise _coconut.NotImplementedError()  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    class _coconut_data_fields_Focus(_coconut.typing.NamedTuple("Focus", [("absent", 'T.Any'), ("present", '_coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_1]):  #51 (line in Coconut source)
        __slots__ = ()  #51 (line in Coconut source)
class Focus(_coconut_data_fields_Focus[_coconut_typevar_E_0, _coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_1]):  #51 (line in Coconut source)
    """
    data Focus element m result = Focus (m (result, Change element)) (element -> m (result, Change element))
    -- what to do if there's no element, and if there is
    """  #55 (line in Coconut source)

    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('absent', 'present')  #51 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        absent: T.Any  #51 (line in Coconut source)
        present: _coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (absent, present,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

    @staticmethod  #57 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Focus[T.Any, _coconut_typevar_B_0]:  #58 (line in Coconut source)
        return _coconut_tail_call_of(cases)((x, Leave()), lambda _: (x, Leave()))  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Focus[_coconut_typevar_E_0, _coconut_typevar_B_1]:  #60 (line in Coconut source)
        return _coconut_tail_call_of(_changing)(lambda _, x, change: (func(x), change), self)  #61 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Focus[_coconut_typevar_E_0, _coconut_typevar_B_2]]) -> Focus[_coconut_typevar_E_0, _coconut_typevar_B_2]:  #63 (line in Coconut source)
        return Focus(  #63 (line in Coconut source)
            (bind)(self.absent, (lambda found: _then(found, func, nothing))),  #64 (line in Coconut source)
            lambda x: (bind)(self.present(x), (lambda found: _then(found, func, Just(x)))))  #65 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __lift__(m: T.Any) -> Focus[T.Any, T.Any]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(((lambda found: Focus(found, lambda _: found))))(fmap(_coconut_complex_partial((_coconut_comma_op), {1: Leave()}, 2, ()), m))  #70 (line in Coconut source)


    def __repr__(self) -> str:  #72 (line in Coconut source)
        return "<Focus>"  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('absent', 'present'))  #72 (line in Coconut source)

@_coconut_tco  #75 (line in Coconut source)
def _run_on(element: Maybe[T.Any], focus: Focus[T.Any, T.Any]) -> T.Any:  #75 (line in Coconut source)
    if (isinstance)(element, Just):  #76 (line in Coconut source)
        return _coconut_tail_call_of(focus.present)(element.x)  #76 (line in Coconut source)
    return focus.absent  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_on)  #75 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _then(found: (_coconut.typing.Tuple[T.Any, Change[T.Any]]), func: _coconut.typing.Callable[[T.Any], T.Any], element: Maybe[T.Any]) -> T.Any:  #79 (line in Coconut source)
    """The rest of a focus, on what the first part of it has left of the element."""  #80 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda after: (after[0], mappend(found[1], after[1])), _run_on(  #81 (line in Coconut source)
        _changed(element, found[1]), (asTypeOf)(func(found[0]), _nothing_to_do)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #79 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    def _changed(element: Maybe[T.Any], change: Change[T.Any]) -> Maybe[T.Any]:  #86 (line in Coconut source)

        if _coconut.isinstance(change, Leave):  #88 (line in Coconut source)
            return element  #88 (line in Coconut source)
        if _coconut.isinstance(change, Remove):  #89 (line in Coconut source)
            return nothing  #89 (line in Coconut source)
        if _coconut.isinstance(change, Set):  #90 (line in Coconut source)
            x = change.element  #90 (line in Coconut source)
            return Just(x)  #90 (line in Coconut source)


        raise _coconut.NotImplementedError  #86 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(element: Maybe[T.Any], change: Change[T.Any]) -> None:  #86 (line in Coconut source)
        if _coconut.isinstance(change, Leave) or _coconut.isinstance(change, Remove) or _coconut.isinstance(change, Set):  #86 (line in Coconut source)
            pass  #86 (line in Coconut source)
        else:  #86 (line in Coconut source)
            _coconut.match_must_be_total(change)  #86 (line in Coconut source)

else:  #86 (line in Coconut source)
    @_coconut_tco  #86 (line in Coconut source)
    @_coconut_match_params('2 element, change', {"element": 'Maybe[T.Any]', "change": 'Change[T.Any]', "return": 'Maybe[T.Any]'})  #87 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #86 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #86 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #86 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #86 (line in Coconut source)
        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("element" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_element = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leave):  #88 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Leave and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Leave, 'Leave', 0)  #88 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                element = _coconut_match_set_name_element  #88 (line in Coconut source)

                return element  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 2:  #89 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Remove):  #89 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Remove and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Remove, 'Remove', 0)  #89 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)

                return nothing  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Set):  #90 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Set and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Set, 'Set', 1)  #90 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #90 (line in Coconut source)



        if _coconut_match_check_0 is False:  #86 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed:', _coconut_match_args, _coconut_match_kwargs)  #86 (line in Coconut source)




def _changing(func: _coconut.typing.Callable[[Maybe[T.Any], T.Any, Change[T.Any]], (_coconut.typing.Tuple[T.Any, Change[T.Any]])], focus: Focus[T.Any, T.Any]) -> Focus[T.Any, T.Any]:  #93 (line in Coconut source)
    """A focus with func called on the element, result, and change."""  #94 (line in Coconut source)
    return Focus(  #95 (line in Coconut source)
        (fmap)(lambda found: func(nothing, *found), focus.absent),  #96 (line in Coconut source)
        lambda x: (fmap)(lambda found: func(Just(x), *found), focus.present(x)))  #97 (line in Coconut source)


# (put, for a Maybe that says what's there, and not whether it changes)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changing)  #93 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _put(x: Maybe[T.Any]) -> Change[T.Any]:  #102 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Remove(), lambda y: Set(y), x)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #102 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def focusMaybe(focus: Focus[T.Any, T.Any], element: Maybe[T.Any]) -> T.Any:  #105 (line in Coconut source)
    """
    focusMaybe :: Monad m => Focus a m b -> Maybe a -> m (b, Maybe a)
    -- (not in the focus package) runs a focus on an element that may be there
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda found: (found[0], _changed(element, found[1])), _run_on(element, focus))  #110 (line in Coconut source)


# Making focuses out of functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focusMaybe)  #105 (line in Coconut source)


def cases(absent: (_coconut.typing.Tuple[T.Any, Change[T.Any]]), present: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, Change[T.Any]])]) -> Focus[T.Any, T.Any]:  #116 (line in Coconut source)
    """
    cases :: Monad m => (b, Change a) -> (a -> (b, Change a)) -> Focus a m b
    """  #119 (line in Coconut source)
    return Focus(pure(absent), _coconut_base_compose(present, (pure, 0, False)))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cases)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def unitCases(absent: Change[T.Any], present: _coconut.typing.Callable[[T.Any], Change[T.Any]]) -> Focus[T.Any, Unit]:  #123 (line in Coconut source)
    """
    unitCases :: Monad m => Change a -> (a -> Change a) -> Focus a m ()
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(cases)(((), absent), lambda x: ((), present(x)))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unitCases)  #123 (line in Coconut source)


def casesM(absent: T.Any, present: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, T.Any]:  #130 (line in Coconut source)
    """
    casesM :: m (b, Change a) -> (a -> m (b, Change a)) -> Focus a m b
    """  #133 (line in Coconut source)
    return Focus(absent, present)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(casesM)  #130 (line in Coconut source)


def unitCasesM(absent: T.Any, present: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, Unit]:  #137 (line in Coconut source)
    """
    unitCasesM :: Monad m => m (Change a) -> (a -> m (Change a)) -> Focus a m ()
    """  #140 (line in Coconut source)
    return Focus((fmap)(lambda change: ((), change), absent), lambda x: (fmap)(lambda change: ((), change), present(x)))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unitCasesM)  #137 (line in Coconut source)


_nothing_to_do: Focus[T.Any, Unit] = unitCases(Leave(), const(Leave()))  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


# Reading:

#: member :: Monad m => Focus a m Bool
member: Focus[T.Any, bool] = cases((False, Leave()), lambda _: (True, Leave()))  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)

#: lookup :: Monad m => Focus a m (Maybe a)
lookup: Focus[T.Any, Maybe[T.Any]] = cases((nothing, Leave()), lambda x: (Just(x), Leave()))  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def lookupWithDefault(default: _coconut_typevar_A_2) -> Focus[_coconut_typevar_A_2, _coconut_typevar_A_2]:  #156 (line in Coconut source)
    """
    lookupWithDefault :: Monad m => a -> Focus a m a
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(cases)((default, Leave()), lambda x: (x, Leave()))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupWithDefault)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def lookupWithDefaultM(default: T.Any) -> Focus[T.Any, T.Any]:  #163 (line in Coconut source)
    """
    lookupWithDefaultM :: Monad m => m a -> Focus a m a
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(casesM)((fmap)(lambda x: (x, Leave()), default), lambda x: pure((x, Leave())))  #167 (line in Coconut source)


# Changing:

#: delete :: Monad m => Focus a m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupWithDefaultM)  #163 (line in Coconut source)


delete: Focus[T.Any, Unit] = unitCases(Leave(), const(Remove()))  #173 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #173 (line in Coconut source)

#: lookupAndDelete :: Monad m => Focus a m (Maybe a)
lookupAndDelete: Focus[T.Any, Maybe[T.Any]] = cases((nothing, Leave()), lambda x: (Just(x), Remove()))  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #176 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def insert(x: _coconut_typevar_A_3) -> Focus[_coconut_typevar_A_3, Unit]:  #179 (line in Coconut source)
    """
    insert :: Monad m => a -> Focus a m ()
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Set(x), const(Set(x)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def insertM(m: T.Any) -> Focus[T.Any, Unit]:  #186 (line in Coconut source)
    """
    insertM :: Monad m => m a -> Focus a m ()
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(fmap(Set, m), const(fmap(Set, m)))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertM)  #186 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #193 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def insertOrMerge(merge: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4], x: _coconut_typevar_A_4) -> Focus[_coconut_typevar_A_4, Unit]:  #193 (line in Coconut source)
    """
    insertOrMerge :: Monad m => (a -> a -> a) -> a -> Focus a m ()
    -- merge(new, old), if there's an old one
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Set(x), lambda old: Set(merge(x, old)))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertOrMerge)  #193 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def insertOrMergeM(merge: _coconut.typing.Callable[[T.Any, T.Any], T.Any], m: T.Any) -> Focus[T.Any, Unit]:  #201 (line in Coconut source)
    """
    insertOrMergeM :: Monad m => (a -> a -> m a) -> m a -> Focus a m ()
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(fmap(Set, m), lambda old: (bind)(m, (lambda x: (fmap)(Set, merge(x, old)))))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertOrMergeM)  #201 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #208 (line in Coconut source)

@_coconut_tco  #208 (line in Coconut source)
def alter(func: _coconut.typing.Callable[[Maybe[_coconut_typevar_A_5]], Maybe[_coconut_typevar_A_5]]) -> Focus[_coconut_typevar_A_5, Unit]:  #208 (line in Coconut source)
    """
    alter :: Monad m => (Maybe a -> Maybe a) -> Focus a m ()
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(maybe(Leave(), lambda x: Set(x), func(nothing)), lambda x: _put(func(Just(x))))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def alterM(func: _coconut.typing.Callable[[Maybe[T.Any]], T.Any]) -> Focus[T.Any, Unit]:  #215 (line in Coconut source)
    """
    alterM :: Monad m => (Maybe a -> m (Maybe a)) -> Focus a m ()
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)((fmap)(_coconut_lambda_partial(maybe, Leave(), lambda x: Set(x)), func(nothing)), lambda x: (fmap)(_put, func(Just(x))))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterM)  #215 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #222 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def adjust(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]) -> Focus[_coconut_typevar_A_6, Unit]:  #222 (line in Coconut source)
    """
    adjust :: Monad m => (a -> a) -> Focus a m ()
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Leave(), _coconut_base_compose(func, (Set, 0, False)))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def adjustM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, Unit]:  #229 (line in Coconut source)
    """
    adjustM :: Monad m => (a -> m a) -> Focus a m ()
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(pure(Leave()), lambda x: fmap(Set, func(x)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustM)  #229 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def update(func: _coconut.typing.Callable[[_coconut_typevar_A_7], Maybe[_coconut_typevar_A_7]]) -> Focus[_coconut_typevar_A_7, Unit]:  #236 (line in Coconut source)
    """
    update :: Monad m => (a -> Maybe a) -> Focus a m ()
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Leave(), _coconut_base_compose(func, (_put, 0, False)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def updateM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, Unit]:  #243 (line in Coconut source)
    """
    updateM :: Monad m => (a -> m (Maybe a)) -> Focus a m ()
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(pure(Leave()), lambda x: fmap(_put, func(x)))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateM)  #243 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #250 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #250 (line in Coconut source)

@_coconut_tco  #250 (line in Coconut source)
def accessAndAdjust(access: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_8], func: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_S_0]) -> Focus[_coconut_typevar_S_0, Maybe[_coconut_typevar_A_8]]:  #250 (line in Coconut source)
    """
    accessAndAdjust :: Monad m => (s -> a) -> (s -> s) -> Focus s m (Maybe a)
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(liftStateFn)(lambda s: (access(s), func(s)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accessAndAdjust)  #250 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #257 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #257 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def liftState(state: State[_coconut_typevar_S_1, _coconut_typevar_A_9]) -> Focus[_coconut_typevar_S_1, Maybe[_coconut_typevar_A_9]]:  #257 (line in Coconut source)
    """
    liftState :: Monad m => State s a -> Focus s m (Maybe a)
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(liftStateFn)(_coconut_partial(runState, state))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftState)  #257 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #264 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def liftStateFn(func: _coconut.typing.Callable[[_coconut_typevar_S_2], (_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_S_2])]) -> Focus[_coconut_typevar_S_2, Maybe[_coconut_typevar_A_10]]:  #264 (line in Coconut source)
    """
    liftStateFn :: Monad m => (s -> (a, s)) -> Focus s m (Maybe a)
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(cases)((nothing, Leave()), lambda s: ((lambda found: (Just(found[0]), Set(found[1]))))(func(s)))  #268 (line in Coconut source)


# Composition:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftStateFn)  #264 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def mappingInput(there: _coconut.typing.Callable[[T.Any], T.Any], back: _coconut.typing.Callable[[T.Any], T.Any], focus: Focus[T.Any, T.Any]) -> Focus[T.Any, T.Any]:  #274 (line in Coconut source)
    """
    mappingInput :: Monad m => (a -> b) -> (b -> a) -> Focus a m x -> Focus b m x
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda _, x, change: (x, fmap(there, change)), Focus(focus.absent, _coconut_base_compose(back, (focus.present, 0, False))))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mappingInput)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def extractingInput(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, T.Any]:  #281 (line in Coconut source)
    """
    extractingInput :: Monad m => Focus a m b -> Focus a m (b, Maybe a)
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda element, x, change: ((x, element), change), focus)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractingInput)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def projectingChange(func: _coconut.typing.Callable[[Change[T.Any]], T.Any], focus: Focus[T.Any, T.Any]) -> Focus[T.Any, T.Any]:  #288 (line in Coconut source)
    """
    projectingChange :: Monad m => (Change a -> c) -> Focus a m b -> Focus a m (b, c)
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda _, x, change: ((x, func(change)), change), focus)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(projectingChange)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def extractingChange(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, T.Any]:  #295 (line in Coconut source)
    """
    extractingChange :: Monad m => Focus a m b -> Focus a m (b, Change a)
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(projectingChange)(ident, focus)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractingChange)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def testingIfModifies(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, (_coconut.typing.Tuple[T.Any, bool])]:  #302 (line in Coconut source)
    """
    testingIfModifies :: Monad m => Focus a m b -> Focus a m (b, Bool)
    -- whether it changes the element at all
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(projectingChange)(lambda change: not (isinstance)(change, Leave), focus)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingIfModifies)  #302 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def testingIfRemoves(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, (_coconut.typing.Tuple[T.Any, bool])]:  #310 (line in Coconut source)
    """
    testingIfRemoves :: Monad m => Focus a m b -> Focus a m (b, Bool)
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(projectingChange)(lambda change: (isinstance)(change, Remove), focus)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingIfRemoves)  #310 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def testingIfInserts(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, (_coconut.typing.Tuple[T.Any, bool])]:  #317 (line in Coconut source)
    """
    testingIfInserts :: Monad m => Focus a m b -> Focus a m (b, Bool)
    -- whether there was no element, and now there is
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(testingSizeChange)(False, False, True, focus)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingIfInserts)  #317 (line in Coconut source)


if TYPE_CHECKING:  #325 (line in Coconut source)
    def _size_change(sizes: (_coconut.typing.Tuple[T.Any, T.Any, T.Any]), element: Maybe[T.Any], change: Change[T.Any]) -> T.Any:  #325 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
        _coconut_case_item_0 = sizes  #327 (line in Coconut source)
        _coconut_case_item_1 = element  #327 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #327 (line in Coconut source)
        _coconut_case_item_2 = change  #327 (line in Coconut source)
        if _coconut.bool():  #327 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #327 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 3  #327 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #327 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Set)  #327 (line in Coconut source)
            more = _coconut_case_item_0[2]  # pyright: ignore[reportGeneralTypeIssues]  #327 (line in Coconut source)
            return more  #327 (line in Coconut source)
        _coconut_case_item_3 = sizes  #328 (line in Coconut source)
        _coconut_case_item_4 = element  #328 (line in Coconut source)
        _coconut_case_item_5 = change  #328 (line in Coconut source)
        if _coconut.bool():  #328 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #328 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 3  #328 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #328 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Remove)  #328 (line in Coconut source)
            fewer = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #328 (line in Coconut source)
            return fewer  #328 (line in Coconut source)
        if _coconut.isinstance(sizes, _coconut.abc.Sequence) and _coconut.len(sizes) == 3:  #329 (line in Coconut source)
            same = sizes[1]  # pyright: ignore[reportGeneralTypeIssues]  #329 (line in Coconut source)
            return same  #329 (line in Coconut source)


        raise _coconut.NotImplementedError  #325 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(sizes: (_coconut.typing.Tuple[T.Any, T.Any, T.Any]), element: Maybe[T.Any], change: Change[T.Any]) -> None:  #325 (line in Coconut source)
        if _coconut.isinstance(sizes, _coconut.tuple) and _coconut.len(sizes) == 3:  #325 (line in Coconut source)
            pass  #325 (line in Coconut source)
        else:  #325 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(sizes, sizes if not _coconut.isinstance(sizes, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #325 (line in Coconut source)

else:  #325 (line in Coconut source)
    @_coconut_match_params('3 sizes, element, change', {"sizes": '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])', "element": 'Maybe[T.Any]', "change": 'Change[T.Any]', "return": 'T.Any'})  #325 (line in Coconut source)
    def _size_change(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #325 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #325 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #325 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #325 (line in Coconut source)
        if not _coconut_match_check_1:  #327 (line in Coconut source)
            if _coconut_match_args_len == 3:  #327 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #327 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #327 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #327 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 3) and (_coconut.isinstance(_coconut_match_temp_7, Nothing)) and (_coconut.isinstance(_coconut_match_temp_8, Set)):  #327 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_match_temp_6[2]  #327 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Set and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Set, 'Set', 1)  #327 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #327 (line in Coconut source)
                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                            _coconut_match_check_1 = True  #327 (line in Coconut source)
            if _coconut_match_check_1:  #327 (line in Coconut source)
                more = _coconut_match_set_name_more  #327 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #327 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _size_change:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #327 (line in Coconut source)

                return more  #327 (line in Coconut source)

        if not _coconut_match_check_1:  #328 (line in Coconut source)
            if not TYPE_CHECKING:  #328 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 3 else -1  #328 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #328 (line in Coconut source)
                if _coconut_match_args_len == 3:  #328 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #328 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #328 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2]  #328 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 3) and (_coconut.isinstance(_coconut_match_temp_12, Just)) and (_coconut.isinstance(_coconut_match_temp_13, Remove)):  #328 (line in Coconut source)
                        _coconut_match_set_name_fewer = _coconut_match_temp_11[0]  #328 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Remove and _coconut.len(_coconut_match_temp_13) == 0 else _coconut_match_data_fields(_coconut_match_temp_13, Remove, 'Remove', 0)  #328 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #328 (line in Coconut source)
                            if not _coconut_match_kwargs:  #328 (line in Coconut source)
                                _coconut_match_check_1 = True  #328 (line in Coconut source)
                if _coconut_match_check_1:  #328 (line in Coconut source)
                    fewer = _coconut_match_set_name_fewer  #328 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #328 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _size_change:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #328 (line in Coconut source)

                    return fewer  #328 (line in Coconut source)

        if not _coconut_match_check_1:  #329 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #329 (line in Coconut source)
                if _coconut_match_args_len == 3:  #329 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #329 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 3):  #329 (line in Coconut source)
                        _coconut_match_set_name_same = _coconut_match_temp_16[1]  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_1 = True  #329 (line in Coconut source)
                if _coconut_match_check_1:  #329 (line in Coconut source)
                    same = _coconut_match_set_name_same  #329 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #329 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _size_change:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #329 (line in Coconut source)

                    return same  #329 (line in Coconut source)



        if _coconut_match_check_1 is False:  #325 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _size_change:', _coconut_match_args, _coconut_match_kwargs)  #325 (line in Coconut source)




@_coconut_tco  #332 (line in Coconut source)
def testingSizeChange(fewer: T.Any, same: T.Any, more: T.Any, focus: Focus[T.Any, T.Any]) -> Focus[T.Any, T.Any]:  #332 (line in Coconut source)
    """
    testingSizeChange :: Monad m => sizeChange -> sizeChange -> sizeChange -> Focus a m b -> Focus a m (b, sizeChange)
    -- which of these happens to the number of elements
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda element, x, change: ((x, _size_change((fewer, same, more), element, change)), change), focus)  #337 (line in Coconut source)


# STM:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingSizeChange)  #332 (line in Coconut source)


if TYPE_CHECKING:  #343 (line in Coconut source)
    @_coconut_tco  #343 (line in Coconut source)
    def _new_variable(found: (_coconut.typing.Tuple[T.Any, Change[T.Any]])) -> STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]:  #343 (line in Coconut source)

        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #345 (line in Coconut source)
            _coconut_case_item_6 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #345 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Set)  #345 (line in Coconut source)
            _coconut_case_x_0 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #345 (line in Coconut source)
            new = _coconut_case_item_6.element  #345 (line in Coconut source)
            return (fmap)(lambda tvar: (_coconut_case_x_0, Set(tvar)), newTVar(new))  #345 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2:  #346 (line in Coconut source)
            _coconut_case_x_1 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #346 (line in Coconut source)
            return STM.__pure__((_coconut_case_x_1, Leave()))  #346 (line in Coconut source)


        raise _coconut.NotImplementedError  #343 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(found: (_coconut.typing.Tuple[T.Any, Change[T.Any]])) -> None:  #343 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.tuple) and _coconut.len(found) == 2:  #343 (line in Coconut source)
            pass  #343 (line in Coconut source)
        else:  #343 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(found, found if not _coconut.isinstance(found, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #343 (line in Coconut source)

else:  #343 (line in Coconut source)
    @_coconut_tco  #343 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": '(_coconut.typing.Tuple[T.Any, Change[T.Any]])', "return": 'STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]'})  #344 (line in Coconut source)
    def _new_variable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #343 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #343 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #343 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #343 (line in Coconut source)
        if not _coconut_match_check_2:  #345 (line in Coconut source)
            if _coconut_match_args_len == 1:  #345 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #345 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #345 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17[0]  #345 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17[1]  #345 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Set):  #345 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Set and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Set, 'Set', 1)  #345 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #345 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut_match_temp_19[0]  #345 (line in Coconut source)
                            if not _coconut_match_kwargs:  #345 (line in Coconut source)
                                _coconut_match_check_2 = True  #345 (line in Coconut source)
            if _coconut_match_check_2:  #345 (line in Coconut source)
                x = _coconut_match_set_name_x  #345 (line in Coconut source)
                new = _coconut_match_set_name_new  #345 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #345 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _new_variable:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #345 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda tvar: (x, Set(tvar)), newTVar(new))  #345 (line in Coconut source)

        if not _coconut_match_check_2:  #346 (line in Coconut source)
            if _coconut_match_args_len == 1:  #346 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #346 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #346 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_20[0]  #346 (line in Coconut source)
                    if not _coconut_match_kwargs:  #346 (line in Coconut source)
                        _coconut_match_check_2 = True  #346 (line in Coconut source)
            if _coconut_match_check_2:  #346 (line in Coconut source)
                x = _coconut_match_set_name_x  #346 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #346 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _new_variable:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #346 (line in Coconut source)

                return _coconut_tail_call_of(STM.__pure__)((x, Leave()))  #346 (line in Coconut source)



        if _coconut_match_check_2 is False:  #343 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _new_variable:', _coconut_match_args, _coconut_match_kwargs)  #343 (line in Coconut source)




if TYPE_CHECKING:  #349 (line in Coconut source)
    @_coconut_tco  #349 (line in Coconut source)
    def _write_variable(tvar: TVar[T.Any], found: (_coconut.typing.Tuple[T.Any, Change[T.Any]])) -> STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]:  #349 (line in Coconut source)

        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #351 (line in Coconut source)
            _coconut_case_item_7 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #351 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Set)  #351 (line in Coconut source)
            x = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #351 (line in Coconut source)
            new = _coconut_case_item_7.element  #351 (line in Coconut source)
            return (seqM)(writeTVar(tvar, new), STM.__pure__((x, Leave())))  #351 (line in Coconut source)
        _coconut_case_found_0 = _coconut_sentinel  #352 (line in Coconut source)
        return STM.__pure__(_coconut_case_found_0)  #352 (line in Coconut source)


else:  #349 (line in Coconut source)
    @_coconut_tco  #349 (line in Coconut source)
    @_coconut_match_params('0 tvar, found', {"tvar": 'TVar[T.Any]', "found": '(_coconut.typing.Tuple[T.Any, Change[T.Any]])', "return": 'STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]'})  #350 (line in Coconut source)
    def _write_variable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #349 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #349 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #349 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #349 (line in Coconut source)
        if not _coconut_match_check_3:  #351 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tvar" not in _coconut_match_kwargs):  #351 (line in Coconut source)
                _coconut_match_set_name_tvar = _coconut_match_args[0]  #351 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #351 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #351 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21[0]  #351 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21[1]  #351 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Set):  #351 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Set and _coconut.len(_coconut_match_temp_22) == 1 else _coconut_match_data_fields(_coconut_match_temp_22, Set, 'Set', 1)  #351 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #351 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut_match_temp_23[0]  #351 (line in Coconut source)
                            if not _coconut_match_kwargs:  #351 (line in Coconut source)
                                _coconut_match_check_3 = True  #351 (line in Coconut source)
            if _coconut_match_check_3:  #351 (line in Coconut source)
                tvar = _coconut_match_set_name_tvar  #351 (line in Coconut source)
                x = _coconut_match_set_name_x  #351 (line in Coconut source)
                new = _coconut_match_set_name_new  #351 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #351 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _write_variable:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #351 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(tvar, new), STM.__pure__((x, Leave())))  #351 (line in Coconut source)

        if not _coconut_match_check_3:  #352 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #352 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #352 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_24  #352 (line in Coconut source)
                if not _coconut_match_kwargs:  #352 (line in Coconut source)
                    _coconut_match_check_3 = True  #352 (line in Coconut source)
            if _coconut_match_check_3:  #352 (line in Coconut source)
                found = _coconut_match_set_name_found  #352 (line in Coconut source)

                return _coconut_tail_call_of(STM.__pure__)(found)  #352 (line in Coconut source)



        if _coconut_match_check_3 is False:  #349 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_variable:', _coconut_match_args, _coconut_match_kwargs)  #349 (line in Coconut source)




def onTVarValue(focus: Focus[T.Any, T.Any]) -> Focus[TVar[T.Any], T.Any]:  #355 (line in Coconut source)
    """
    onTVarValue :: Focus a STM b -> Focus (TVar a) STM b
    """  #358 (line in Coconut source)
    return Focus(  #359 (line in Coconut source)
        (bind)(focus.absent, _new_variable),  #360 (line in Coconut source)
        lambda tvar: (bind)((bind)(readTVar(tvar), focus.present), _coconut_partial(_write_variable, tvar)))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onTVarValue)  #355 (line in Coconut source)


__all__ = [  #365 (line in Coconut source)
    "Focus",  #366 (line in Coconut source)
    "focusMaybe",  #367 (line in Coconut source)
    "Change",  #368 (line in Coconut source)
    "cases",  #369 (line in Coconut source)
    "unitCases",  #370 (line in Coconut source)
    "casesM",  #371 (line in Coconut source)
    "unitCasesM",  #372 (line in Coconut source)
    "member",  #373 (line in Coconut source)
    "lookup",  #374 (line in Coconut source)
    "lookupWithDefault",  #375 (line in Coconut source)
    "lookupWithDefaultM",  #376 (line in Coconut source)
    "delete",  #377 (line in Coconut source)
    "lookupAndDelete",  #378 (line in Coconut source)
    "insert",  #379 (line in Coconut source)
    "insertM",  #380 (line in Coconut source)
    "insertOrMerge",  #381 (line in Coconut source)
    "insertOrMergeM",  #382 (line in Coconut source)
    "alter",  #383 (line in Coconut source)
    "alterM",  #384 (line in Coconut source)
    "adjust",  #385 (line in Coconut source)
    "adjustM",  #386 (line in Coconut source)
    "update",  #387 (line in Coconut source)
    "updateM",  #388 (line in Coconut source)
    "accessAndAdjust",  #389 (line in Coconut source)
    "liftState",  #390 (line in Coconut source)
    "liftStateFn",  #391 (line in Coconut source)
    "mappingInput",  #392 (line in Coconut source)
    "extractingInput",  #393 (line in Coconut source)
    "projectingChange",  #394 (line in Coconut source)
    "extractingChange",  #395 (line in Coconut source)
    "testingIfModifies",  #396 (line in Coconut source)
    "testingIfRemoves",  #397 (line in Coconut source)
    "testingIfInserts",  #398 (line in Coconut source)
    "testingSizeChange",  #399 (line in Coconut source)
    "onTVarValue",  #400 (line in Coconut source)
    "Leave",  #401 (line in Coconut source)
    "Remove",  #402 (line in Coconut source)
    "Set"]  #403 (line in Coconut source)
