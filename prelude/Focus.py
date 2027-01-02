#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7dc24652

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split("."))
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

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
        return Set(func(self.element)) if (_coconut.isinstance)(self, Set) else self  #40 (line in Coconut source)


    def __mappend__(self: _coconut.typing.Union[Leave[_coconut_typevar_A_0], Remove[_coconut_typevar_A_0], Set[_coconut_typevar_A_0]], other: Change[T.Any]) -> Change[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
        return self if (_coconut.isinstance)(other, Leave) else other  #43 (line in Coconut source)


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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #34 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #35 (line in Coconut source)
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
    class _coconut_data_fields_Set(_coconut.NamedTuple("Set", [("element", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        element: _coconut_typevar_A_0  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #36 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    Change: _coconut.typing.TypeAlias = _coconut.typing.Union[Leave[_coconut_typevar_A_0], Remove[_coconut_typevar_A_0], Set[_coconut_typevar_A_0]]  #29 (line in Coconut source)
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
    class _coconut_data_fields_Focus(_coconut.NamedTuple("Focus", [("absent", 'T.Any'), ("present", '_coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_1]):  #49 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        absent: T.Any  #49 (line in Coconut source)
        present: _coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (absent, present,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)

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
def _then(  #77 (line in Coconut source)
    found: (_coconut.typing.Tuple[T.Any, Change[T.Any]]),  #78 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #79 (line in Coconut source)
    element: Maybe[T.Any]  #80 (line in Coconut source)
    ) -> T.Any:  #81 (line in Coconut source)
    """The rest of a focus, on what the first part of it has left of the element."""  #82 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda after: (after[0], mappend(found[1], after[1])), _run_on(  #83 (line in Coconut source)
        _changed(element, found[1]), (asTypeOf)(func(found[0]), _nothing_to_do)))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #77 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def _changed(element: Maybe[T.Any], change: Change[T.Any]) -> Maybe[T.Any]:  #88 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #88 (line in Coconut source)
            if _coconut.isinstance(change, Leave) or _coconut.isinstance(change, Remove) or _coconut.isinstance(change, Set):  #88 (line in Coconut source)
                pass  #88 (line in Coconut source)
            else:  #88 (line in Coconut source)
                _coconut.match_must_be_total(change)  #88 (line in Coconut source)
        if _coconut.isinstance(change, Leave):  #90 (line in Coconut source)
            return element  #90 (line in Coconut source)
        if _coconut.isinstance(change, Remove):  #91 (line in Coconut source)
            return nothing  #91 (line in Coconut source)
        if _coconut.isinstance(change, Set):  #92 (line in Coconut source)
            x = change.element  #92 (line in Coconut source)
            return Just(x)  #92 (line in Coconut source)


        raise _coconut.NotImplementedError  #88 (line in Coconut source)
else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('2 element, change', {"element": 'Maybe[T.Any]', "change": 'Change[T.Any]', "return": 'Maybe[T.Any]'})  #88 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("element" not in _coconut_match_kwargs):  #90 (line in Coconut source)
                _coconut_match_set_name_element = _coconut_match_args[0]  #90 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leave):  #90 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Leave, 'Leave', 0)  #90 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                element = _coconut_match_set_name_element  #90 (line in Coconut source)

                return element  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Remove):  #91 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Remove, 'Remove', 0)  #91 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)

                return nothing  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Set):  #92 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Set, 'Set', 1)  #92 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #92 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                x = _coconut_match_set_name_x  #92 (line in Coconut source)

                return _coconut_tail_call_of(Just)(x)  #92 (line in Coconut source)



        if _coconut_match_check_0 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




def _changing(  #95 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[T.Any], T.Any, Change[T.Any]], (_coconut.typing.Tuple[T.Any, Change[T.Any]])],  #96 (line in Coconut source)
    focus: Focus[T.Any, T.Any]  #97 (line in Coconut source)
    ) -> Focus[T.Any, T.Any]:  #98 (line in Coconut source)
    """A focus with func called on the element, result, and change."""  #99 (line in Coconut source)
    return Focus(  #100 (line in Coconut source)
        (fmap)(lambda found: func(nothing, *found), focus.absent),  #101 (line in Coconut source)
        lambda x: (fmap)(lambda found: func(Just(x), *found), focus.present(x)))  #102 (line in Coconut source)


# (put, for a Maybe that says what's there, and not whether it changes)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changing)  #95 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _put(x: Maybe[T.Any]) -> Change[T.Any]:  #107 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Remove(), lambda y: Set(y), x)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #107 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def focusMaybe(focus: Focus[T.Any, T.Any], element: Maybe[T.Any]) -> T.Any:  #110 (line in Coconut source)
    """
    focusMaybe :: Monad m => Focus a m b -> Maybe a -> m (b, Maybe a)
    -- (not in the focus package) runs a focus on an element that may be there
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda found: (found[0], _changed(element, found[1])), _run_on(element, focus))  #115 (line in Coconut source)


# Making focuses out of functions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(focusMaybe)  #110 (line in Coconut source)


def cases(  #121 (line in Coconut source)
    absent: (_coconut.typing.Tuple[T.Any, Change[T.Any]]),  #122 (line in Coconut source)
    present: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, Change[T.Any]])]  #123 (line in Coconut source)
    ) -> Focus[T.Any, T.Any]:  #124 (line in Coconut source)
    """
    cases :: Monad m => (b, Change a) -> (a -> (b, Change a)) -> Focus a m b
    """  #127 (line in Coconut source)
    return Focus(pure(absent), _coconut_base_compose(present, (pure, 0, False)))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cases)  #121 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def unitCases(  #131 (line in Coconut source)
    absent: Change[T.Any],  #132 (line in Coconut source)
    present: _coconut.typing.Callable[[T.Any], Change[T.Any]]  #133 (line in Coconut source)
    ) -> Focus[T.Any, Unit]:  #134 (line in Coconut source)
    """
    unitCases :: Monad m => Change a -> (a -> Change a) -> Focus a m ()
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(cases)(((), absent), lambda x: ((), present(x)))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unitCases)  #131 (line in Coconut source)


def casesM(absent: T.Any, present: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, T.Any]:  #141 (line in Coconut source)
    """
    casesM :: m (b, Change a) -> (a -> m (b, Change a)) -> Focus a m b
    """  #144 (line in Coconut source)
    return Focus(absent, present)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(casesM)  #141 (line in Coconut source)


def unitCasesM(absent: T.Any, present: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, Unit]:  #148 (line in Coconut source)
    """
    unitCasesM :: Monad m => m (Change a) -> (a -> m (Change a)) -> Focus a m ()
    """  #151 (line in Coconut source)
    return Focus(  #152 (line in Coconut source)
        (fmap)(lambda change: ((), change), absent),  #153 (line in Coconut source)
        lambda x: (fmap)(lambda change: ((), change), present(x)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unitCasesM)  #148 (line in Coconut source)


_nothing_to_do: Focus[T.Any, Unit] = unitCases(Leave(), const(Leave()))  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)


# Reading:

#: member :: Monad m => Focus a m Bool
member: Focus[T.Any, bool] = cases((False, Leave()), lambda _: (True, Leave()))  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #164 (line in Coconut source)

#: lookup :: Monad m => Focus a m (Maybe a)
lookup: Focus[T.Any, Maybe[T.Any]] = cases((nothing, Leave()), lambda x: (Just(x), Leave()))  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def lookupWithDefault(default: _coconut_typevar_A_2) -> Focus[_coconut_typevar_A_2, _coconut_typevar_A_2]:  #170 (line in Coconut source)
    """
    lookupWithDefault :: Monad m => a -> Focus a m a
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(cases)((default, Leave()), lambda x: (x, Leave()))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupWithDefault)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def lookupWithDefaultM(default: T.Any) -> Focus[T.Any, T.Any]:  #177 (line in Coconut source)
    """
    lookupWithDefaultM :: Monad m => m a -> Focus a m a
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(casesM)((fmap)(lambda x: (x, Leave()), default), lambda x: pure((x, Leave())))  #181 (line in Coconut source)


# Changing:

#: delete :: Monad m => Focus a m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupWithDefaultM)  #177 (line in Coconut source)


delete: Focus[T.Any, Unit] = unitCases(Leave(), const(Remove()))  #187 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)

#: lookupAndDelete :: Monad m => Focus a m (Maybe a)
lookupAndDelete: Focus[T.Any, Maybe[T.Any]] = cases(  #190 (line in Coconut source)
    (nothing, Leave()), lambda x: (Just(x), Remove()))  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #195 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def insert(x: _coconut_typevar_A_3) -> Focus[_coconut_typevar_A_3, Unit]:  #195 (line in Coconut source)
    """
    insert :: Monad m => a -> Focus a m ()
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Set(x), const(Set(x)))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def insertM(m: T.Any) -> Focus[T.Any, Unit]:  #202 (line in Coconut source)
    """
    insertM :: Monad m => m a -> Focus a m ()
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(fmap(Set, m), const(fmap(Set, m)))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertM)  #202 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def insertOrMerge(merge: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4], x: _coconut_typevar_A_4) -> Focus[_coconut_typevar_A_4, Unit]:  #209 (line in Coconut source)
    """
    insertOrMerge :: Monad m => (a -> a -> a) -> a -> Focus a m ()
    -- merge(new, old), if there's an old one
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Set(x), lambda old: Set(merge(x, old)))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertOrMerge)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def insertOrMergeM(merge: _coconut.typing.Callable[[T.Any, T.Any], T.Any], m: T.Any) -> Focus[T.Any, Unit]:  #217 (line in Coconut source)
    """
    insertOrMergeM :: Monad m => (a -> a -> m a) -> m a -> Focus a m ()
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(fmap(Set, m), lambda old: (bind)(m, (lambda x: (fmap)(Set, merge(x, old)))))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertOrMergeM)  #217 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def alter(func: _coconut.typing.Callable[[Maybe[_coconut_typevar_A_5]], Maybe[_coconut_typevar_A_5]]) -> Focus[_coconut_typevar_A_5, Unit]:  #224 (line in Coconut source)
    """
    alter :: Monad m => (Maybe a -> Maybe a) -> Focus a m ()
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(maybe(Leave(), lambda x: Set(x), func(nothing)), lambda x: _put(func(Just(x))))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def alterM(func: _coconut.typing.Callable[[Maybe[T.Any]], T.Any]) -> Focus[T.Any, Unit]:  #231 (line in Coconut source)
    """
    alterM :: Monad m => (Maybe a -> m (Maybe a)) -> Focus a m ()
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(  #235 (line in Coconut source)
        (fmap)(_coconut_lambda_partial(maybe, Leave(), lambda x: Set(x)), func(nothing)),  #236 (line in Coconut source)
        lambda x: (fmap)(_put, func(Just(x))))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterM)  #231 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #241 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def adjust(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_A_6]) -> Focus[_coconut_typevar_A_6, Unit]:  #241 (line in Coconut source)
    """
    adjust :: Monad m => (a -> a) -> Focus a m ()
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Leave(), _coconut_base_compose(func, (Set, 0, False)))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def adjustM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, Unit]:  #248 (line in Coconut source)
    """
    adjustM :: Monad m => (a -> m a) -> Focus a m ()
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(pure(Leave()), lambda x: fmap(Set, func(x)))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustM)  #248 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #255 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def update(func: _coconut.typing.Callable[[_coconut_typevar_A_7], Maybe[_coconut_typevar_A_7]]) -> Focus[_coconut_typevar_A_7, Unit]:  #255 (line in Coconut source)
    """
    update :: Monad m => (a -> Maybe a) -> Focus a m ()
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(unitCases)(Leave(), _coconut_base_compose(func, (_put, 0, False)))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def updateM(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Focus[T.Any, Unit]:  #262 (line in Coconut source)
    """
    updateM :: Monad m => (a -> m (Maybe a)) -> Focus a m ()
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(unitCasesM)(pure(Leave()), lambda x: fmap(_put, func(x)))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateM)  #262 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #269 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #269 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def accessAndAdjust(access: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_A_8], func: _coconut.typing.Callable[[_coconut_typevar_S_0], _coconut_typevar_S_0]) -> Focus[_coconut_typevar_S_0, Maybe[_coconut_typevar_A_8]]:  #269 (line in Coconut source)
    """
    accessAndAdjust :: Monad m => (s -> a) -> (s -> s) -> Focus s m (Maybe a)
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(liftStateFn)(lambda s: (access(s), func(s)))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accessAndAdjust)  #269 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #276 (line in Coconut source)
_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #276 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def liftState(state: State[_coconut_typevar_S_1, _coconut_typevar_A_9]) -> Focus[_coconut_typevar_S_1, Maybe[_coconut_typevar_A_9]]:  #276 (line in Coconut source)
    """
    liftState :: Monad m => State s a -> Focus s m (Maybe a)
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(liftStateFn)(_coconut_partial(runState, state))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftState)  #276 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #283 (line in Coconut source)
_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #283 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def liftStateFn(func: _coconut.typing.Callable[[_coconut_typevar_S_2], (_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_S_2])]) -> Focus[_coconut_typevar_S_2, Maybe[_coconut_typevar_A_10]]:  #283 (line in Coconut source)
    """
    liftStateFn :: Monad m => (s -> (a, s)) -> Focus s m (Maybe a)
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(cases)((nothing, Leave()), lambda s: ((lambda found: (Just(found[0]), Set(found[1]))))(func(s)))  #287 (line in Coconut source)


# Composition:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftStateFn)  #283 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def mappingInput(  #293 (line in Coconut source)
    there: _coconut.typing.Callable[[T.Any], T.Any],  #294 (line in Coconut source)
    back: _coconut.typing.Callable[[T.Any], T.Any],  #295 (line in Coconut source)
    focus: Focus[T.Any, T.Any]  #296 (line in Coconut source)
    ) -> Focus[T.Any, T.Any]:  #297 (line in Coconut source)
    """
    mappingInput :: Monad m => (a -> b) -> (b -> a) -> Focus a m x -> Focus b m x
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(  #301 (line in Coconut source)
        lambda _, x, change: (x, fmap(there, change)),  #302 (line in Coconut source)
        Focus(focus.absent, _coconut_base_compose(back, (focus.present, 0, False))))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mappingInput)  #293 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def extractingInput(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, T.Any]:  #307 (line in Coconut source)
    """
    extractingInput :: Monad m => Focus a m b -> Focus a m (b, Maybe a)
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda element, x, change: ((x, element), change), focus)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractingInput)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def projectingChange(  #314 (line in Coconut source)
    func: _coconut.typing.Callable[[Change[T.Any]], T.Any],  #315 (line in Coconut source)
    focus: Focus[T.Any, T.Any]  #316 (line in Coconut source)
    ) -> Focus[T.Any, T.Any]:  #317 (line in Coconut source)
    """
    projectingChange :: Monad m => (Change a -> c) -> Focus a m b -> Focus a m (b, c)
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(lambda _, x, change: ((x, func(change)), change), focus)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(projectingChange)  #314 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def extractingChange(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, T.Any]:  #324 (line in Coconut source)
    """
    extractingChange :: Monad m => Focus a m b -> Focus a m (b, Change a)
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(projectingChange)(ident, focus)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractingChange)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def testingIfModifies(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, (_coconut.typing.Tuple[T.Any, bool])]:  #331 (line in Coconut source)
    """
    testingIfModifies :: Monad m => Focus a m b -> Focus a m (b, Bool)
    -- whether it changes the element at all
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(projectingChange)(lambda change: not (_coconut.isinstance)(change, Leave), focus)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingIfModifies)  #331 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def testingIfRemoves(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, (_coconut.typing.Tuple[T.Any, bool])]:  #339 (line in Coconut source)
    """
    testingIfRemoves :: Monad m => Focus a m b -> Focus a m (b, Bool)
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(projectingChange)(lambda change: (_coconut.isinstance)(change, Remove), focus)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingIfRemoves)  #339 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def testingIfInserts(focus: Focus[T.Any, T.Any]) -> Focus[T.Any, (_coconut.typing.Tuple[T.Any, bool])]:  #346 (line in Coconut source)
    """
    testingIfInserts :: Monad m => Focus a m b -> Focus a m (b, Bool)
    -- whether there was no element, and now there is
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(testingSizeChange)(False, False, True, focus)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingIfInserts)  #346 (line in Coconut source)


if TYPE_CHECKING:  #354 (line in Coconut source)
    def _size_change(sizes: (_coconut.typing.Tuple[T.Any, T.Any, T.Any]), element: Maybe[T.Any], change: Change[T.Any]) -> T.Any:  #354 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #354 (line in Coconut source)
            if _coconut.isinstance(sizes, _coconut.tuple) and _coconut.len(sizes) == 3:  #354 (line in Coconut source)
                pass  #354 (line in Coconut source)
            else:  #354 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(sizes, sizes if not _coconut.isinstance(sizes, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #354 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #360 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((sizes,)))  #360 (line in Coconut source)
        _coconut_case_item_0 = sizes  #360 (line in Coconut source)
        _coconut_case_item_1 = element  #360 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #360 (line in Coconut source)
        _coconut_case_item_2 = change  #360 (line in Coconut source)
        if _coconut.bool():  #360 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #360 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 3  #360 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #360 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Set)  #360 (line in Coconut source)
            more = _coconut_case_item_0[2]  # pyright: ignore[reportGeneralTypeIssues]  #360 (line in Coconut source)
            return more  #360 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((sizes,)))  #361 (line in Coconut source)
        _coconut_case_item_3 = sizes  #361 (line in Coconut source)
        _coconut_case_item_4 = element  #361 (line in Coconut source)
        _coconut_case_item_5 = change  #361 (line in Coconut source)
        if _coconut.bool():  #361 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #361 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 3  #361 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Just)  #361 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Remove)  #361 (line in Coconut source)
            fewer = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #361 (line in Coconut source)
            return fewer  #361 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((sizes,)))  #362 (line in Coconut source)
        if _coconut.isinstance(sizes, _coconut.abc.Sequence) and _coconut.len(sizes) == 3:  #362 (line in Coconut source)
            same = sizes[1]  # pyright: ignore[reportGeneralTypeIssues]  #362 (line in Coconut source)
            return same  #362 (line in Coconut source)


        raise _coconut.NotImplementedError  #354 (line in Coconut source)
else:  #354 (line in Coconut source)
    @_coconut_match_params('3 sizes, element, change', {"sizes": '(_coconut.typing.Tuple[T.Any, T.Any, T.Any])', "element": 'Maybe[T.Any]', "change": 'Change[T.Any]', "return": 'T.Any'})  #354 (line in Coconut source)
    def _size_change(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #354 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
        if not _coconut_match_check_1:  #360 (line in Coconut source)
            if not TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #360 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #360 (line in Coconut source)
                if _coconut_match_args_len == 3:  #360 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #360 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #360 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #360 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 3) and (_coconut.isinstance(_coconut_match_temp_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) and (_coconut.isinstance(_coconut_match_temp_8, Set)):  #360 (line in Coconut source)
                        _coconut_match_set_name_more = _coconut_match_temp_6[2]  #360 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #360 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, Set, 'Set', 1)  #360 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #360 (line in Coconut source)
                            if not _coconut_match_kwargs:  #360 (line in Coconut source)
                                _coconut_match_check_1 = True  #360 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #360 (line in Coconut source)
                            _coconut_match_check_1 = None  #360 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, Nothing, 'Nothing', 0, ())  #360 (line in Coconut source)
                if _coconut_match_check_1:  #360 (line in Coconut source)
                    more = _coconut_match_set_name_more  #360 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #360 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, _, more), Nothing(), Set(_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #360 (line in Coconut source)

                    return more  #360 (line in Coconut source)

        if not _coconut_match_check_1:  #361 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #361 (line in Coconut source)
                if _coconut_match_args_len == 3:  #361 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #361 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #361 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2]  #361 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 3) and (_coconut.isinstance(_coconut_match_temp_12, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_13, Remove)):  #361 (line in Coconut source)
                        _coconut_match_set_name_fewer = _coconut_match_temp_11[0]  #361 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Remove, 'Remove', 0)  #361 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #361 (line in Coconut source)
                            if not _coconut_match_kwargs:  #361 (line in Coconut source)
                                _coconut_match_check_1 = True  #361 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #361 (line in Coconut source)
                            _coconut_match_check_1 = None  #361 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, Just, 'Just', 1, ())  #361 (line in Coconut source)
                if _coconut_match_check_1:  #361 (line in Coconut source)
                    fewer = _coconut_match_set_name_fewer  #361 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #361 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((fewer, _, _), Just(_), Remove())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #361 (line in Coconut source)

                    return fewer  #361 (line in Coconut source)

        if not _coconut_match_check_1:  #362 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 3:  #362 (line in Coconut source)
                if _coconut_match_args_len == 3:  #362 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #362 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 3):  #362 (line in Coconut source)
                        _coconut_match_set_name_same = _coconut_match_temp_16[1]  #362 (line in Coconut source)
                        if not _coconut_match_kwargs:  #362 (line in Coconut source)
                            _coconut_match_check_1 = True  #362 (line in Coconut source)
                if _coconut_match_check_1:  #362 (line in Coconut source)
                    same = _coconut_match_set_name_same  #362 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #362 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_, same, _), _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #362 (line in Coconut source)

                    return same  #362 (line in Coconut source)



        if not _coconut_match_check_1:  #354 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _size_change', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #354 (line in Coconut source)




@_coconut_tco  #365 (line in Coconut source)
def testingSizeChange(  #365 (line in Coconut source)
    fewer: T.Any,  #366 (line in Coconut source)
    same: T.Any,  #367 (line in Coconut source)
    more: T.Any,  #368 (line in Coconut source)
    focus: Focus[T.Any, T.Any]  #369 (line in Coconut source)
    ) -> Focus[T.Any, T.Any]:  #370 (line in Coconut source)
    """
    testingSizeChange :: Monad m => sizeChange -> sizeChange -> sizeChange -> Focus a m b -> Focus a m (b, sizeChange)
    -- which of these happens to the number of elements
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(_changing)(  #375 (line in Coconut source)
        lambda element, x, change: (  #376 (line in Coconut source)
            (x, _size_change((fewer, same, more), element, change)), change),  #377 (line in Coconut source)
        focus)  #379 (line in Coconut source)


# STM:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testingSizeChange)  #365 (line in Coconut source)


if TYPE_CHECKING:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    def _new_variable(found: (_coconut.typing.Tuple[T.Any, Change[T.Any]])) -> STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]:  #386 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #386 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.tuple) and _coconut.len(found) == 2:  #386 (line in Coconut source)
                pass  #386 (line in Coconut source)
            else:  #386 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(found, found if not _coconut.isinstance(found, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #386 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #388 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #388 (line in Coconut source)
            _coconut_case_item_6 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #388 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Set)  #388 (line in Coconut source)
            _coconut_case_x_0 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #388 (line in Coconut source)
            new = _coconut_case_item_6.element  #388 (line in Coconut source)
            return (fmap)(lambda tvar: (_coconut_case_x_0, Set(tvar)), newTVar(new))  #388 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #389 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2:  #389 (line in Coconut source)
            _coconut_case_x_1 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #389 (line in Coconut source)
            return STM.__pure__((_coconut_case_x_1, Leave()))  #389 (line in Coconut source)


        raise _coconut.NotImplementedError  #386 (line in Coconut source)
else:  #386 (line in Coconut source)
    @_coconut_tco  #386 (line in Coconut source)
    @_coconut_match_params('1 found', {"found": '(_coconut.typing.Tuple[T.Any, Change[T.Any]])', "return": 'STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]'})  #386 (line in Coconut source)
    def _new_variable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #386 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #386 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #386 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #386 (line in Coconut source)
        if not _coconut_match_check_2:  #388 (line in Coconut source)
            if not TYPE_CHECKING:  #388 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #388 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #388 (line in Coconut source)
                if _coconut_match_args_len == 1:  #388 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #388 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #388 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #388 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[1]  #388 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, Set):  #388 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, Set, 'Set', 1)  #388 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #388 (line in Coconut source)
                                _coconut_match_set_name_new = _coconut_match_temp_19[0]  #388 (line in Coconut source)
                                if not _coconut_match_kwargs:  #388 (line in Coconut source)
                                    _coconut_match_check_2 = True  #388 (line in Coconut source)
                if _coconut_match_check_2:  #388 (line in Coconut source)
                    x = _coconut_match_set_name_x  #388 (line in Coconut source)
                    new = _coconut_match_set_name_new  #388 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #388 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, Set(new)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #388 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda tvar: (x, Set(tvar)), newTVar(new))  #388 (line in Coconut source)

        if not _coconut_match_check_2:  #389 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #389 (line in Coconut source)
                if _coconut_match_args_len == 1:  #389 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #389 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2):  #389 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #389 (line in Coconut source)
                        if not _coconut_match_kwargs:  #389 (line in Coconut source)
                            _coconut_match_check_2 = True  #389 (line in Coconut source)
                if _coconut_match_check_2:  #389 (line in Coconut source)
                    x = _coconut_match_set_name_x  #389 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #389 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((x, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #389 (line in Coconut source)

                    return _coconut_tail_call_of(STM.__pure__)((x, Leave()))  #389 (line in Coconut source)



        if _coconut_match_check_2 is False:  #386 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _new_variable', _coconut_match_args, _coconut_match_kwargs)  #386 (line in Coconut source)




if TYPE_CHECKING:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    def _write_variable(tvar: TVar[T.Any], found: (_coconut.typing.Tuple[T.Any, Change[T.Any]])) -> STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]:  #392 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #394 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and _coconut.len(found) == 2 and _coconut.bool():  #394 (line in Coconut source)
            _coconut_case_item_7 = found[1]  # pyright: ignore[reportGeneralTypeIssues]  #394 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Set)  #394 (line in Coconut source)
            x = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #394 (line in Coconut source)
            new = _coconut_case_item_7.element  #394 (line in Coconut source)
            return (seqM)(writeTVar(tvar, new), STM.__pure__((x, Leave())))  #394 (line in Coconut source)
        return STM.__pure__(found)  #395 (line in Coconut source)


else:  #392 (line in Coconut source)
    @_coconut_tco  #392 (line in Coconut source)
    @_coconut_match_params('0 tvar, found', {"tvar": 'TVar[T.Any]', "found": '(_coconut.typing.Tuple[T.Any, Change[T.Any]])', "return": 'STM[(_coconut.typing.Tuple[T.Any, Change[T.Any]])]'})  #392 (line in Coconut source)
    def _write_variable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #392 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #392 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #392 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #392 (line in Coconut source)
        if not _coconut_match_check_3:  #394 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tvar" not in _coconut_match_kwargs):  #394 (line in Coconut source)
                _coconut_match_set_name_tvar = _coconut_match_args[0]  #394 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #394 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2):  #394 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_21[0]  #394 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21[1]  #394 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Set):  #394 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, Set, 'Set', 1)  #394 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #394 (line in Coconut source)
                            _coconut_match_set_name_new = _coconut_match_temp_23[0]  #394 (line in Coconut source)
                            if not _coconut_match_kwargs:  #394 (line in Coconut source)
                                _coconut_match_check_3 = True  #394 (line in Coconut source)
            if _coconut_match_check_3:  #394 (line in Coconut source)
                tvar = _coconut_match_set_name_tvar  #394 (line in Coconut source)
                x = _coconut_match_set_name_x  #394 (line in Coconut source)
                new = _coconut_match_set_name_new  #394 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #394 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tvar, (x, Set(new)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #394 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(tvar, new), STM.__pure__((x, Leave())))  #394 (line in Coconut source)

        if not _coconut_match_check_3:  #395 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("found" in _coconut_match_kwargs)):  #395 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("found")  #395 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_24  #395 (line in Coconut source)
                if not _coconut_match_kwargs:  #395 (line in Coconut source)
                    _coconut_match_check_3 = True  #395 (line in Coconut source)
            if _coconut_match_check_3:  #395 (line in Coconut source)
                found = _coconut_match_set_name_found  #395 (line in Coconut source)

                return _coconut_tail_call_of(STM.__pure__)(found)  #395 (line in Coconut source)



        if _coconut_match_check_3 is False:  #392 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _write_variable', _coconut_match_args, _coconut_match_kwargs)  #392 (line in Coconut source)




def onTVarValue(focus: Focus[T.Any, T.Any]) -> Focus[TVar[T.Any], T.Any]:  #398 (line in Coconut source)
    """
    onTVarValue :: Focus a STM b -> Focus (TVar a) STM b
    """  #401 (line in Coconut source)
    return Focus(  #402 (line in Coconut source)
        (bind)(focus.absent, _new_variable),  #403 (line in Coconut source)
        lambda tvar: (bind)((bind)(readTVar(tvar), focus.present), _coconut_partial(_write_variable, tvar)))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onTVarValue)  #398 (line in Coconut source)


__all__ = [  #408 (line in Coconut source)
    "Focus",  #409 (line in Coconut source)
    "focusMaybe",  #410 (line in Coconut source)
    "Change",  #411 (line in Coconut source)
    "cases",  #412 (line in Coconut source)
    "unitCases",  #413 (line in Coconut source)
    "casesM",  #414 (line in Coconut source)
    "unitCasesM",  #415 (line in Coconut source)
    "member",  #416 (line in Coconut source)
    "lookup",  #417 (line in Coconut source)
    "lookupWithDefault",  #418 (line in Coconut source)
    "lookupWithDefaultM",  #419 (line in Coconut source)
    "delete",  #420 (line in Coconut source)
    "lookupAndDelete",  #421 (line in Coconut source)
    "insert",  #422 (line in Coconut source)
    "insertM",  #423 (line in Coconut source)
    "insertOrMerge",  #424 (line in Coconut source)
    "insertOrMergeM",  #425 (line in Coconut source)
    "alter",  #426 (line in Coconut source)
    "alterM",  #427 (line in Coconut source)
    "adjust",  #428 (line in Coconut source)
    "adjustM",  #429 (line in Coconut source)
    "update",  #430 (line in Coconut source)
    "updateM",  #431 (line in Coconut source)
    "accessAndAdjust",  #432 (line in Coconut source)
    "liftState",  #433 (line in Coconut source)
    "liftStateFn",  #434 (line in Coconut source)
    "mappingInput",  #435 (line in Coconut source)
    "extractingInput",  #436 (line in Coconut source)
    "projectingChange",  #437 (line in Coconut source)
    "extractingChange",  #438 (line in Coconut source)
    "testingIfModifies",  #439 (line in Coconut source)
    "testingIfRemoves",  #440 (line in Coconut source)
    "testingIfInserts",  #441 (line in Coconut source)
    "testingSizeChange",  #442 (line in Coconut source)
    "onTVarValue",  #443 (line in Coconut source)
    "Leave",  #444 (line in Coconut source)
    "Remove",  #445 (line in Coconut source)
    "Set"]  #446 (line in Coconut source)
