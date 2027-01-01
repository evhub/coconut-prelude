#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae3de68a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Semigroup/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Semigroup: the Semigroup class and its newtype instances.

Note that, as in Haskell, Data.Semigroup's First and Last differ from
Data.Monoid's: they wrap plain values rather than Maybes and have no mempty.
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import mappend  #10 (line in Coconut source)
from prelude.base.classes import sconcat  #10 (line in Coconut source)
from prelude.base.classes import stimes  #10 (line in Coconut source)
from prelude.base.classes import mempty  #15 (line in Coconut source)
from prelude.base.classes import mempty_as  #15 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #15 (line in Coconut source)
from prelude.base.deriving import deriving  #16 (line in Coconut source)
from prelude.base.deriving import Read  #16 (line in Coconut source)
from prelude.base.types import NonTermination  #17 (line in Coconut source)
from prelude.base.types import error  #17 (line in Coconut source)
from prelude.Data.Monoid import Newtype  #18 (line in Coconut source)
from prelude.Data.Monoid import Sum  #18 (line in Coconut source)
from prelude.Data.Monoid import Product  #18 (line in Coconut source)
from prelude.Data.Monoid import Min  #18 (line in Coconut source)
from prelude.Data.Monoid import Max  #18 (line in Coconut source)
from prelude.Data.Monoid import Any  #18 (line in Coconut source)
from prelude.Data.Monoid import All  #18 (line in Coconut source)
from prelude.Data.Monoid import Endo  #18 (line in Coconut source)
from prelude.Data.Monoid import Dual  #18 (line in Coconut source)
from prelude.Data.Monoid import getSum  #18 (line in Coconut source)
from prelude.Data.Monoid import getProduct  #18 (line in Coconut source)
from prelude.Data.Monoid import getMin  #18 (line in Coconut source)
from prelude.Data.Monoid import getMax  #18 (line in Coconut source)
from prelude.Data.Monoid import getAny  #18 (line in Coconut source)
from prelude.Data.Monoid import getAll  #18 (line in Coconut source)
from prelude.Data.Monoid import appEndo  #18 (line in Coconut source)
from prelude.Data.Monoid import getDual  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #45 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __match_args__ = ('getFirst',)  #40 (line in Coconut source)
        def __new__(cls, getFirst: '_coconut_typevar_A_0'):  #40 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def getFirst(self) -> '_coconut_typevar_A_0':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_First(_coconut.NamedTuple("First", [("getFirst", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
@deriving(Read)  #39 (line in Coconut source)
class First(_coconut_data_fields_First[_coconut_typevar_A_0], Newtype, _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
    """
    newtype First a = First {getFirst :: a}
    -- the Semigroup that keeps the leftmost value
    """  #44 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('getFirst',)  #40 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        getFirst: _coconut_typevar_A_0  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getFirst,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #40 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #40 (line in Coconut source)
        __iter_getitem__ = None  #40 (line in Coconut source)

    def __mappend__(self, other: First[_coconut_typevar_B_0]) -> First[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  #45 (line in Coconut source)
        return self  #45 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getFirst',))  #45 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #49 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #49 (line in Coconut source)
    class _coconut_data_fields_Last(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #49 (line in Coconut source)
        __match_args__ = ('getLast',)  #49 (line in Coconut source)
        def __new__(cls, getLast: '_coconut_typevar_A_1'):  #49 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #49 (line in Coconut source)
        @_coconut.property  #49 (line in Coconut source)
        def getLast(self) -> '_coconut_typevar_A_1':  #49 (line in Coconut source)
            raise _coconut.NotImplementedError()  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    class _coconut_data_fields_Last(_coconut.NamedTuple("Last", [("getLast", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #49 (line in Coconut source)
        __slots__ = ()  #49 (line in Coconut source)
@deriving(Read)  #48 (line in Coconut source)
class Last(_coconut_data_fields_Last[_coconut_typevar_A_1], Newtype, _coconut.typing.Generic[_coconut_typevar_A_1]):  #49 (line in Coconut source)
    """
    newtype Last a = Last {getLast :: a}
    -- the Semigroup that keeps the rightmost value
    """  #53 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('getLast',)  #49 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        getLast: _coconut_typevar_A_1  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getLast,) = _coconut.data_field_getters(1)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #49 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #49 (line in Coconut source)
        __iter_getitem__ = None  #49 (line in Coconut source)

    def __mappend__(self, other: Last[_coconut_typevar_B_1]) -> Last[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_1]]:  #54 (line in Coconut source)
        return other  #54 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getLast',))  #54 (line in Coconut source)

getFirst = ((lambda _coconut_obj: _coconut_obj.getFirst) if TYPE_CHECKING else _coconut.operator.attrgetter("getFirst"))  #57 (line in Coconut source)
getLast = ((lambda _coconut_obj: _coconut_obj.getLast) if TYPE_CHECKING else _coconut.operator.attrgetter("getLast"))  #58 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def diff(x: T.Any) -> T.Any:  #61 (line in Coconut source)
    """
    diff :: Semigroup m => m -> Endo m
    diff = Endo . (<>)
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(Endo)(_coconut_partial(mappend, x))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff)  #61 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #69 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def mtimesDefault(n: int, x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #69 (line in Coconut source)
    """
    mtimesDefault :: (Integral b, Monoid a) => b -> a -> a
    -- like stimes, but returns mempty for n == 0
    """  #73 (line in Coconut source)
    if n == 0:  #74 (line in Coconut source)
        from prelude.base.classes import mempty  #75 (line in Coconut source)
        from prelude.base.classes import asTypeOf  #75 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(mempty, x)  #76 (line in Coconut source)
    return _coconut_tail_call_of(stimes)(n, x)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mtimesDefault)  #69 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #95 (line in Coconut source)
if TYPE_CHECKING:  #82 (line in Coconut source)
    class _coconut_data_fields_Arg(_coconut.data_own.lt, _coconut.typing.Tuple['_coconut_typevar_A_3', '_coconut_typevar_B_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_3, _coconut_typevar_B_2]):  #82 (line in Coconut source)
        __match_args__ = ('arg', 'value')  #82 (line in Coconut source)
        def __new__(cls, arg: '_coconut_typevar_A_3', value: '_coconut_typevar_B_2'):  #82 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #82 (line in Coconut source)
        @_coconut.property  #82 (line in Coconut source)
        def arg(self) -> '_coconut_typevar_A_3':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
        @_coconut.property  #82 (line in Coconut source)
        def value(self) -> '_coconut_typevar_B_2':  #82 (line in Coconut source)
            raise _coconut.NotImplementedError()  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    class _coconut_data_fields_Arg(_coconut.NamedTuple("Arg", [("arg", '_coconut_typevar_A_3'), ("value", '_coconut_typevar_B_2')]), _coconut.typing.Generic[_coconut_typevar_A_3, _coconut_typevar_B_2]):  #82 (line in Coconut source)
        __slots__ = ()  #82 (line in Coconut source)
@deriving(Read)  #80 (line in Coconut source)
@derive_data_methods  #81 (line in Coconut source)
class Arg(_coconut_data_fields_Arg[_coconut_typevar_A_3, _coconut_typevar_B_2], _coconut.typing.Generic[_coconut_typevar_A_3, _coconut_typevar_B_2]):  #82 (line in Coconut source)
    """
    data Arg a b = Arg a b
    -- a value b tagged with a key a; Args are compared (and hashed) by
    --  their keys alone, so minimum and maximum (or Min and Max) of Args
    --  find the value with the smallest or largest key
    """  #88 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('arg', 'value')  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        arg: _coconut_typevar_A_3  #82 (line in Coconut source)
        value: _coconut_typevar_B_2  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arg, value,) = _coconut.data_field_getters(2)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  # type: ignore  #89 (line in Coconut source)
        return (isinstance)(other, Arg) and self.arg == other.arg  # type: ignore  #89 (line in Coconut source)


    def __hash__(self) -> int:  #91 (line in Coconut source)
        return hash(self.arg)  #91 (line in Coconut source)


    def __lt__(self, other: Arg[T.Any, T.Any]) -> bool:  # type: ignore  #93 (line in Coconut source)
        return self.arg < other.arg  # type: ignore  #93 (line in Coconut source)


    @_coconut_tco  #95 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_B_2], _coconut_typevar_C_0]) -> Arg[_coconut_typevar_A_3, _coconut_typevar_C_0]:  #95 (line in Coconut source)
        return _coconut_tail_call_of(Arg)(self.arg, func(self.value))  #95 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arg', 'value'))  #95 (line in Coconut source)

_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #98 (line in Coconut source)
if TYPE_CHECKING:  #98 (line in Coconut source)
    ArgMin = _coconut.TypeAliasType("ArgMin", 'Min[Arg[_coconut_typevar_A_4, _coconut_typevar_B_3]]', type_params=(_coconut_typevar_A_4, _coconut_typevar_B_3,))  # type: _coconut.typing.TypeAlias  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    ArgMin = _coconut_type_alias('ArgMin', 'Min[Arg[_coconut_typevar_A_4, _coconut_typevar_B_3]]', _coconut.globals(), None, None, (_coconut_typevar_A_4, _coconut_typevar_B_3,))  #98 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #99 (line in Coconut source)
if TYPE_CHECKING:  #99 (line in Coconut source)
    ArgMax = _coconut.TypeAliasType("ArgMax", 'Max[Arg[_coconut_typevar_A_5, _coconut_typevar_B_4]]', type_params=(_coconut_typevar_A_5, _coconut_typevar_B_4,))  # type: _coconut.typing.TypeAlias  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    ArgMax = _coconut_type_alias('ArgMax', 'Max[Arg[_coconut_typevar_A_5, _coconut_typevar_B_4]]', _coconut.globals(), None, None, (_coconut_typevar_A_5, _coconut_typevar_B_4,))  #99 (line in Coconut source)



_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #108 (line in Coconut source)
if TYPE_CHECKING:  #102 (line in Coconut source)
    class _coconut_data_fields_WrappedMonoid(_coconut.typing.Tuple['_coconut_typevar_M_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0]):  #102 (line in Coconut source)
        __match_args__ = ('unwrapMonoid',)  #102 (line in Coconut source)
        def __new__(cls, unwrapMonoid: '_coconut_typevar_M_0'):  #102 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #102 (line in Coconut source)
        @_coconut.property  #102 (line in Coconut source)
        def unwrapMonoid(self) -> '_coconut_typevar_M_0':  #102 (line in Coconut source)
            raise _coconut.NotImplementedError()  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    class _coconut_data_fields_WrappedMonoid(_coconut.NamedTuple("WrappedMonoid", [("unwrapMonoid", '_coconut_typevar_M_0')]), _coconut.typing.Generic[_coconut_typevar_M_0]):  #102 (line in Coconut source)
        __slots__ = ()  #102 (line in Coconut source)
class WrappedMonoid(_coconut_data_fields_WrappedMonoid[_coconut_typevar_M_0], Newtype, _coconut.typing.Generic[_coconut_typevar_M_0]):  #102 (line in Coconut source)
    """
    newtype WrappedMonoid m = WrapMonoid {unwrapMonoid :: m}
    -- a Monoid used as a Semigroup
    """  #106 (line in Coconut source)

    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('unwrapMonoid',)  #102 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #102 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #102 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        unwrapMonoid: _coconut_typevar_M_0  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unwrapMonoid,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #102 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #102 (line in Coconut source)
        __iter_getitem__ = None  #102 (line in Coconut source)

    def __mappend__(self, other: WrappedMonoid[_coconut_typevar_B_5]) -> WrappedMonoid[_coconut.Union[_coconut_typevar_M_0, _coconut_typevar_B_5]]:  #108 (line in Coconut source)
        return WrappedMonoid(mappend(self.unwrapMonoid, other.unwrapMonoid))  #109 (line in Coconut source)


    @staticmethod  #111 (line in Coconut source)
    def __mempty__() -> WrappedMonoid[T.Any]:  #112 (line in Coconut source)
        return WrappedMonoid(mempty)  #112 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unwrapMonoid',))  #112 (line in Coconut source)

WrapMonoid = WrappedMonoid  #115 (line in Coconut source)
unwrapMonoid = ((lambda _coconut_obj: _coconut_obj.unwrapMonoid) if TYPE_CHECKING else _coconut.operator.attrgetter("unwrapMonoid"))  #116 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    def cycle1(x: T.Any) -> T.Any:  #119 (line in Coconut source)
        """
    cycle1 :: Semigroup m => m -> m
    -- x <> x <> x <> …: an infinite (lazy) iterator for a list, and
    --  NonTermination for anything else, which can't be infinite
    """  #119 (line in Coconut source)

        _coconut_case_item_0 = x  #126 (line in Coconut source)
        if _coconut.bool():  #126 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #126 (line in Coconut source)
            return cycle(_coconut_case_xs_0)  #126 (line in Coconut source)
        _coconut_case_item_1 = x  #127 (line in Coconut source)
        if _coconut.bool():  #127 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #127 (line in Coconut source)
            return cycle(_coconut_case_xs_1)  #127 (line in Coconut source)
        raise NonTermination()  #129 (line in Coconut source)


else:  #119 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'T.Any', "return": 'T.Any'})  #119 (line in Coconut source)
    def cycle1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)
        """
    cycle1 :: Semigroup m => m -> m
    -- x <> x <> x <> …: an infinite (lazy) iterator for a list, and
    --  NonTermination for anything else, which can't be infinite
    """  #119 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #119 (line in Coconut source)
        if not _coconut_match_check_0:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #126 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, (list, str)):  #126 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_0  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #126 (line in Coconut source)

                return cycle(xs)  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #127 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_1):  #127 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #127 (line in Coconut source)
                    if not _coconut_match_kwargs:  #127 (line in Coconut source)
                        _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #127 (line in Coconut source)

                return cycle(xs)  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)

                raise NonTermination()  #129 (line in Coconut source)



        if _coconut_match_check_0 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cycle1', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #132 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def stimesMonoid(n: int, x: _coconut_typevar_A_6) -> _coconut_typevar_A_6:  #132 (line in Coconut source)
    """
    stimesMonoid :: (Integral b, Monoid a) => b -> a -> a
    -- stimes, with stimes 0 x = mempty
    """  #136 (line in Coconut source)
    if n == 0:  #137 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(x)  #137 (line in Coconut source)
    return _coconut_tail_call_of(stimes)(n, x)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimesMonoid)  #132 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def stimesIdempotent(n: int, x: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #140 (line in Coconut source)
    """
    stimesIdempotent :: Integral b => b -> a -> a
    -- stimes for an idempotent semigroup (x <> x == x), which is just x
    """  #144 (line in Coconut source)
    if n > 0:  #145 (line in Coconut source)
        return x  #145 (line in Coconut source)
    return _coconut_tail_call_of(error)("stimesIdempotent: positive multiplier expected")  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimesIdempotent)  #140 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def stimesIdempotentMonoid(n: int, x: _coconut_typevar_A_8) -> _coconut_typevar_A_8:  #148 (line in Coconut source)
    """
    stimesIdempotentMonoid :: (Integral b, Monoid a) => b -> a -> a
    -- stimesIdempotent, with stimes 0 x = mempty
    """  #152 (line in Coconut source)
    if n == 0:  #153 (line in Coconut source)
        return _coconut_tail_call_of(mempty_as)(x)  #153 (line in Coconut source)
    return _coconut_tail_call_of(stimesIdempotent)(n, x)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stimesIdempotentMonoid)  #148 (line in Coconut source)


__all__ = [  #156 (line in Coconut source)
    "Arg",  #157 (line in Coconut source)
    "ArgMin",  #158 (line in Coconut source)
    "ArgMax",  #159 (line in Coconut source)
    "WrappedMonoid",  #160 (line in Coconut source)
    "WrapMonoid",  #161 (line in Coconut source)
    "unwrapMonoid",  #162 (line in Coconut source)
    "cycle1",  #163 (line in Coconut source)
    "stimesMonoid",  #164 (line in Coconut source)
    "stimesIdempotent",  #165 (line in Coconut source)
    "mappend",  #166 (line in Coconut source)
    "sconcat",  #167 (line in Coconut source)
    "stimes",  #168 (line in Coconut source)
    "Sum",  #169 (line in Coconut source)
    "Product",  #170 (line in Coconut source)
    "Min",  #171 (line in Coconut source)
    "Max",  #172 (line in Coconut source)
    "Any",  #173 (line in Coconut source)
    "All",  #174 (line in Coconut source)
    "First",  #175 (line in Coconut source)
    "Last",  #176 (line in Coconut source)
    "Endo",  #177 (line in Coconut source)
    "Dual",  #178 (line in Coconut source)
    "getSum",  #179 (line in Coconut source)
    "getProduct",  #180 (line in Coconut source)
    "getMin",  #181 (line in Coconut source)
    "getMax",  #182 (line in Coconut source)
    "getAny",  #183 (line in Coconut source)
    "getAll",  #184 (line in Coconut source)
    "getFirst",  #185 (line in Coconut source)
    "getLast",  #186 (line in Coconut source)
    "appEndo",  #187 (line in Coconut source)
    "getDual",  #188 (line in Coconut source)
    "diff",  #189 (line in Coconut source)
    "mtimesDefault",  #190 (line in Coconut source)
    "stimesIdempotentMonoid"]  #191 (line in Coconut source)
