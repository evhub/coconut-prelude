#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb085bc08

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_serialise.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Codec.Serialise and Codec.CBOR.Encoding, whose bytes were worked out by
hand from the instances of Haskell's package.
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



import dataclasses  #6 (line in Coconut source)
import math  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)
from fractions import Fraction  #9 (line in Coconut source)

from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import EQ  #12 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Ordering  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Codec.CBOR.Encoding")  # NOQA (all of it is tested)  #15 (line in Coconut source)
from prelude.Codec.CBOR.Encoding import *  # NOQA (all of it is tested)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #15 (line in Coconut source)
from prelude.Codec.CBOR.Term import Term  #16 (line in Coconut source)
from prelude.Codec.CBOR.Term import TSimple  #16 (line in Coconut source)
from prelude.Codec.CBOR.Term import TTagged  #16 (line in Coconut source)
from prelude.Codec.CBOR.Term import decodeTerm  #16 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Codec.Serialise")  # NOQA (all of it is tested)  #17 (line in Coconut source)
from prelude.Codec.Serialise import *  # NOQA (all of it is tested)  #17 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #17 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #18 (line in Coconut source)
from prelude.Data.Fixed import Centi  #19 (line in Coconut source)
from prelude.Data.Int import Int8  #20 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #21 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList  #21 (line in Coconut source)
from prelude.Data.Monoid import Sum  #22 (line in Coconut source)
from prelude.Data.Sequence import Seq  #23 (line in Coconut source)
from prelude.Data.These import That  #24 (line in Coconut source)
from prelude.Data.These import These  #24 (line in Coconut source)
from prelude.Data.These import These_  #24 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #25 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #25 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #26 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #26 (line in Coconut source)
from prelude.Data.Tree import Node  #27 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #28 (line in Coconut source)
from prelude.System.IO import WriteMode  #29 (line in Coconut source)
from prelude.System.IO import withFile  #29 (line in Coconut source)
from prelude.tests.helpers import raised  #30 (line in Coconut source)


class Point(_coconut.NamedTuple("Point", [("x", 'int'), ("y", 'float')])):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('x', 'y')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        x: int  #33 (line in Coconut source)
        y: float  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #33 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #36 (line in Coconut source)
if TYPE_CHECKING:  #36 (line in Coconut source)
    class _coconut_type_first_Shape(_coconut.type_first['Shape']): pass  # pyright: ignore[reportMissingTypeArgument]  #36 (line in Coconut source)
class _coconut_union_Shape(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Shape[_coconut.typing.Any]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape[_coconut.typing.Any]]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('Dot', 'Circle', 'Many')  #36 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #36 (line in Coconut source)
class Dot(_coconut_union_Shape[_coconut_typevar_A_0], _coconut.collections.namedtuple("Dot", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    class _coconut_data_tuple_Circle(_coconut.typing.Tuple['_coconut_typevar_A_0', 'float'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        pass  #38 (line in Coconut source)
    class _coconut_data_fields_Circle(_coconut_type_first_Shape, _coconut_data_tuple_Circle[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __match_args__ = ('at', 'radius')  #38 (line in Coconut source)
        def __new__(cls, at: '_coconut_typevar_A_0', radius: 'float'):  #38 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def at(self) -> '_coconut_typevar_A_0':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
        @_coconut.property  #38 (line in Coconut source)
        def radius(self) -> 'float':  #38 (line in Coconut source)
            raise _coconut.NotImplementedError()  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    class _coconut_data_fields_Circle(_coconut.NamedTuple("Circle", [("at", '_coconut_typevar_A_0'), ("radius", 'float')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #38 (line in Coconut source)
        __slots__ = ()  #38 (line in Coconut source)
class Circle(_coconut_union_Shape[_coconut_typevar_A_0], _coconut_data_fields_Circle[_coconut_typevar_A_0], _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('at', 'radius')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        at: _coconut_typevar_A_0  #38 (line in Coconut source)
        radius: float  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (at, radius,) = _coconut.data_field_getters(2)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('at', 'radius'))  #38 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_tuple_Many(_coconut.typing.Tuple['T.List[Shape[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        pass  #39 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut_type_first_Shape, _coconut_data_tuple_Many[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('shapes',)  #39 (line in Coconut source)
        def __new__(cls, shapes: 'T.List[Shape[_coconut_typevar_A_0]]'):  #39 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def shapes(self) -> 'T.List[Shape[_coconut_typevar_A_0]]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Many(_coconut.NamedTuple("Many", [("shapes", 'T.List[Shape[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Many(_coconut_union_Shape[_coconut_typevar_A_0], _coconut_data_fields_Many[_coconut_typevar_A_0], _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('shapes',)  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        shapes: T.List[Shape[_coconut_typevar_A_0]]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shapes,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shapes',))  #39 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    _coconut_never_type_Shape: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Circle[_coconut.typing.Any], _coconut_data_tuple_Many[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #36 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Shape, Dot[_coconut_typevar_A_0], Circle[_coconut_typevar_A_0], Many[_coconut_typevar_A_0]]  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Dot, Circle, Many)  #36 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #36 (line in Coconut source)
    Shape = _coconut_union_Shape  #36 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #42 (line in Coconut source)
@dataclasses.dataclass(frozen=True)  #42 (line in Coconut source)
class Settings(_coconut.typing.Generic[_coconut_typevar_A_1]):  #43 (line in Coconut source)
    level: int  #44 (line in Coconut source)
    extra: _coconut_typevar_A_1  #45 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #45 (line in Coconut source)

class Celsius(_coconut.NamedTuple("Celsius", [("degrees", 'float')])):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('degrees',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        degrees: float  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (degrees,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

    @_coconut_tco  #49 (line in Coconut source)
    def __encode__(self) -> bytes:  #49 (line in Coconut source)
        return _coconut_tail_call_of(encodeDouble)(self.degrees)  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __decode__(term: Term) -> Celsius:  #52 (line in Coconut source)
        return Celsius(decode(float, term))  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('degrees',))  #52 (line in Coconut source)

_coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, str])  #55 (line in Coconut source)
CASES = [  #55 (line in Coconut source)
    (int, 0, "00"),  #56 (line in Coconut source)
    (int, -500, "3901f3"),  #57 (line in Coconut source)
    (int, 2**64, "c249010000000000000000"),  #58 (line in Coconut source)
    (bool, True, "f5"),  #59 (line in Coconut source)
    (float, 1.5, "fb3ff8000000000000"),  #60 (line in Coconut source)
    (str, "é", "62c3a9"),  #61 (line in Coconut source)
    (bytes, b"ab", "426162"),  #62 (line in Coconut source)
    (Unit, (), "f6"),  #63 (line in Coconut source)
    (T.List[int], [], "80"),  #64 (line in Coconut source)
    (T.List[int], [1, 2], "9f0102ff"),  #65 (line in Coconut source)
    (_coconut.Annotated['(_coconut.tuple[int, str])', _coconut_type_expr_0], (1, "a"), "82016161"),  #66 (line in Coconut source)
    (Maybe[int], nothing, "80"),  #67 (line in Coconut source)
    (Maybe[int], Just(1), "8101"),  #68 (line in Coconut source)
    (Either[int, str], Right("a"), "82016161"),  #69 (line in Coconut source)
    (Ordering, EQ(), "8101"),  #70 (line in Coconut source)
    (These_[int, str], That("a"), "82016161"),  #71 (line in Coconut source)
    (These_[int, str], These(1, "a"), "8302016161"),  #72 (line in Coconut source)
    (T.Mapping[str, int], _coconut_frozendict({"b": 1, "a": 2}), "a2616102616201"),  #73 (line in Coconut source)
    (T.AbstractSet[int], _coconut.frozenset([3, 1, 2]), "83010203"),  #74 (line in Coconut source)
    (Fraction, Fraction(1, 3), "820103"),  #75 (line in Coconut source)
    (complex, 1j, "82fb0000000000000000fb3ff0000000000000"),  #76 (line in Coconut source)
    (Centi, Centi("1.25"), "187d"),  #77 (line in Coconut source)
    (Int8, Int8(-1), "20"),  #78 (line in Coconut source)
    (Natural, Natural(3), "03"),  #79 (line in Coconut source)
    (NonEmpty[int], fromList([1, 2]), "9f0102ff"),  #80 (line in Coconut source)
    (Seq[int], Seq(1, 2), "820102"),  #81 (line in Coconut source)
    (Sum[int], Sum(3), "03"),  #82 (line in Coconut source)
    (Node[int], Node(1, [Node(2, []),]), "82019f820280ff"),  #83 (line in Coconut source)
    (Point, Point(1, 2.5), "830001fb4004000000000000"),  #84 (line in Coconut source)
    (Shape[int], Dot(), "8100"),  #85 (line in Coconut source)
    (Shape[int], Many([Circle(3, 0.0), Dot()]), "82029f830103fb00000000000000008100ff"),  #86 (line in Coconut source)
    (Settings[str], Settings(1, "a"), "8300016161"),  #87 (line in Coconut source)
    (Celsius, Celsius(1.5), "fb3ff8000000000000"),  #88 (line in Coconut source)
    (Day, fromGregorian(1858, 11, 18), "820001"),  #89 (line in Coconut source)
    (T.Any, TTagged(9, [TSimple(23),]), "c981f7")]  #90 (line in Coconut source)


def test_bytes():  #94 (line in Coconut source)
    assert [serialise(x).hex() for _, x, _ in CASES] == [  #95 (line in Coconut source)
        expected for _, _, expected in CASES]  #96 (line in Coconut source)



def test_reading_them():  #100 (line in Coconut source)
    assert [deserialise(tp, bytes.fromhex(bs)) for tp, _, bs in CASES] == [  #101 (line in Coconut source)
        x for _, x, _ in CASES]  #102 (line in Coconut source)
    assert [type(deserialise(tp, bytes.fromhex(bs))) for tp, _, bs in CASES] == [  #104 (line in Coconut source)
        type(x) for _, x, _ in CASES]  #105 (line in Coconut source)



def test_times():  #109 (line in Coconut source)
    t = UTCTime(fromGregorian(2024, 2, 29), secondsToDiffTime(Fraction(3601, 2)))  #110 (line in Coconut source)
    assert deserialise(UTCTime, serialise(t)) == t  #111 (line in Coconut source)
    assert serialise(t)[:4].hex() == "d903e8a2"  #112 (line in Coconut source)
    noon = UTCTime(fromGregorian(1970, 1, 1), secondsToDiffTime(43200))  #113 (line in Coconut source)
    text = encodeTag(0) + encodeString("1970-01-01T12:00:00Z")  #114 (line in Coconut source)
    assert deserialise(UTCTime, text) == noon  #115 (line in Coconut source)
    assert deserialise(UTCTime, encodeTag(1) + encodeInt(43200)) == noon  #116 (line in Coconut source)
    assert deserialise(UTCTime, encodeTag(1) + encodeDouble(43200.0)) == noon  #117 (line in Coconut source)
    before = UTCTime(fromGregorian(1969, 12, 31), secondsToDiffTime(Fraction(1, 4)))  #118 (line in Coconut source)
    assert deserialise(UTCTime, serialise(before)) == before  #119 (line in Coconut source)
    assert (  #120 (line in Coconut source)
        (isinstance)(deserialiseOrFail(UTCTime, encodeTag(0) + encodeString("noon")), Left))  #121 (line in Coconut source)



def test_failures():  #125 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def why(tp: T.Any, hexed: str) -> str:  #126 (line in Coconut source)
        return _coconut_tail_call_of(either)(str, repr, deserialiseOrFail(tp, bytes.fromhex(hexed)))  #127 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(why, None, lambda: {"T": lambda: T, "str": lambda: str})  #126 (line in Coconut source)


    assert why(int, "f6") == "expected an integer, but got null"  #129 (line in Coconut source)
    assert why(int, "f5") == "expected an integer, but got a bool"  #130 (line in Coconut source)
    assert (  #131 (line in Coconut source)
        why(Int8, "1903e8")  #132 (line in Coconut source)
        == "expected a number in the range of Int8, but got an integer")  #133 (line in Coconut source)
    assert why(Natural, "20") == "expected a natural number, but got an integer"  #135 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (  #136 (line in Coconut source)
        _coconut.typing.Tuple[int, int])  #137 (line in Coconut source)
    assert (  #136 (line in Coconut source)
        why(_coconut.Annotated['(_coconut.tuple[int, int])', _coconut_type_expr_1], "8101")  #137 (line in Coconut source)
        == "expected a list of length 2, but got a list of length 1")  #138 (line in Coconut source)
    assert (  #140 (line in Coconut source)
        why(Shape[int], "8103")  #141 (line in Coconut source)
        == "expected one of the 3 constructors of Shape, but got an integer")  #142 (line in Coconut source)
    assert (  #144 (line in Coconut source)
        why(Shape[int], "820001")  #145 (line in Coconut source)
        == "expected a list of length 1, but got a list of length 2")  #146 (line in Coconut source)
    assert (  #148 (line in Coconut source)
        why(Maybe[int], "820101")  #149 (line in Coconut source)
        == "expected a list of length 0 or 1, but got a list of length 2")  #150 (line in Coconut source)
    assert why(NonEmpty[int], "80").startswith("expected a list that isn't empty")  #152 (line in Coconut source)
    assert "left" in why(int, "0101")  #153 (line in Coconut source)
    assert (isinstance)(raised(lambda: deserialise(str, b"\x01")), DeserialiseFailure)  #154 (line in Coconut source)
    assert (isinstance)(raised(lambda: serialise(object())), TypeError)  #155 (line in Coconut source)



def test_python_types():  #158 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Optional[int]  #159 (line in Coconut source)
    assert deserialise(_coconut.Annotated['_coconut.typing.Optional[int]', _coconut_type_expr_2], b"\xf6") is None  #159 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Union[int, str]  #160 (line in Coconut source)
    assert deserialise(_coconut.Annotated['_coconut.typing.Union[int, str]', _coconut_type_expr_3], b"\x61a") == "a"  #160 (line in Coconut source)
    assert deserialise(T.Tuple[int, ...], b"\x82\x01\x02") == (1, 2)  #161 (line in Coconut source)
    assert deserialise(float, b"\x01") == 1.0  #162 (line in Coconut source)



def test_encodings():  #165 (line in Coconut source)
    parts = [  #166 (line in Coconut source)
        encodeListLenIndef,  #167 (line in Coconut source)
        encodeMapLenIndef + encodeWord(1) + encodeBool(True) + encodeBreak,  #168 (line in Coconut source)
        encodeBytesIndef + encodeBytes(b"a") + encodeBytes(b"b") + encodeBreak,  #169 (line in Coconut source)
        encodeStringIndef + encodeString("a") + encodeBreak,  #170 (line in Coconut source)
        encodeListLen(1) + encodeInteger(-1),  #171 (line in Coconut source)
        encodeMapLen(1) + encodeNull + encodeUndef,  #172 (line in Coconut source)
        encodeSimple(100),  #173 (line in Coconut source)
        encodeFloat16(0.5) + encodeFloat(0.5) + encodeDouble(0.5),  #174 (line in Coconut source)
        encodePreEncoded(b"\x05"),  #175 (line in Coconut source)
        encodeBreak]  #176 (line in Coconut source)
    assert decodeTerm(b"".join(parts)) == Right([  #178 (line in Coconut source)
        {1: True}, b"ab", "a", [-1,], {None: TSimple(23)}, TSimple(100), 0.5, 0.5, 0.5, 5])  #179 (line in Coconut source)
    nans = [encodeFloat16(math.nan), encodeFloat(math.nan), encodeDouble(-math.nan)]  #181 (line in Coconut source)
    assert [nan.hex() for nan in nans] == ["f97e00", "fa7fc00000", "fb7ff8000000000000"]  #182 (line in Coconut source)



def test_files(tmp_path):  #185 (line in Coconut source)
    path = str(tmp_path / "point")  #186 (line in Coconut source)
    unIO(writeFileSerialise(path, Point(1, 2.5)))  #187 (line in Coconut source)
    assert unIO(readFileDeserialise(Point, path)) == Point(1, 2.5)  #188 (line in Coconut source)
    unIO(withFile(path, WriteMode(), _coconut_complex_partial(hPutSerialise, {1: [1,]}, 2, ())))  #189 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #190 (line in Coconut source)
    assert unIO(readFileDeserialise(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_4], path)) == [1,]  #190 (line in Coconut source)
    assert (  #191 (line in Coconut source)
        (isinstance)(  #193 (line in Coconut source)
        raised(lambda: unIO(readFileDeserialise(str, path))),  #192 (line in Coconut source)
        DeserialiseFailure))  #193 (line in Coconut source)
    assert toLazyByteString(serialiseIncremental([])) == b"\x80"  #195 (line in Coconut source)
    assert encode([]) == b"\x80"  #196 (line in Coconut source)



def test_a_break_has_to_end_something() -> None:  #199 (line in Coconut source)
    assert all(  #200 (line in Coconut source)
        (decodeTerm(bs) == Left("a break that doesn't end anything")  #201 (line in Coconut source)
        for bs in [b"\xff", b"\xc1\xff", b"\x81\xff"]))  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_break_has_to_end_something)  #199 (line in Coconut source)
