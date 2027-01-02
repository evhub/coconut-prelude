#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x58a8d711

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Tools/Range.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Tools.Range: for which numbers a condition is true, as intervals.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.SBV.Control import checkSat  #13 (line in Coconut source)
from prelude.Data.SBV.Control import getValue  #13 (line in Coconut source)
from prelude.Data.SBV.Control import query  #13 (line in Coconut source)
from prelude.Data.SBV.Control import Sat  #13 (line in Coconut source)
from prelude.Data.SBV.Control import Unk  #13 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Data import showReal  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Data import toValue  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Model import Condition  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sNot  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import constrain  #16 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import defaultSMTCfg  #16 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import free  #16 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import kindsOfArguments  #16 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import maximize  #16 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import minimize  #16 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import runSMTWith  #16 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import SMTConfig  #16 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import Symbolic  #16 (line in Coconut source)
from prelude.Data.SBV.Provers import Lexicographic  #27 (line in Coconut source)
from prelude.Data.SBV.Provers import LexicographicResult  #27 (line in Coconut source)
from prelude.Data.SBV.Provers import optimizeWith  #27 (line in Coconut source)
from prelude.Data.SBV.Provers import Satisfiable  #27 (line in Coconut source)
from prelude.Data.SBV.Provers import SatExtField  #27 (line in Coconut source)
from prelude.Data.SBV.Provers import Unsatisfiable  #27 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #37 (line in Coconut source)
class _coconut_union_Boundary(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
    """
    data Boundary a = Unbounded | Open a | Closed a
    """  #40 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    if TYPE_CHECKING:  #37 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Boundary[_coconut.typing.Any]], ...]]'  #37 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Boundary[_coconut.typing.Any]]]'  #37 (line in Coconut source)
    else:  #37 (line in Coconut source)
        _coconut_union_variants = ('Unbounded', 'Open', 'Closed')  #37 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Boundary = _coconut.class_named(_coconut_py_str('Boundary'))(_coconut_union_Boundary)  #37 (line in Coconut source)
class Unbounded(_coconut_union_Boundary[_coconut_typevar_A_0], _coconut.collections.namedtuple("Unbounded", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_Open(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
        __match_args__ = ('x',)  #42 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #42 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_Open(_coconut.NamedTuple("Open", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class Open(_coconut_union_Boundary[_coconut_typevar_A_0], _coconut_data_fields_Open[_coconut_typevar_A_0], _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('x',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        x: _coconut_typevar_A_0  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #42 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_Closed(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __match_args__ = ('x',)  #43 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #43 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_Closed(_coconut.NamedTuple("Closed", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class Closed(_coconut_union_Boundary[_coconut_typevar_A_0], _coconut_data_fields_Closed[_coconut_typevar_A_0], _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('x',)  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        x: _coconut_typevar_A_0  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #43 (line in Coconut source)


if TYPE_CHECKING:  #37 (line in Coconut source)
    Boundary: _coconut.typing.TypeAlias = _coconut.typing.Union[Unbounded[_coconut_typevar_A_0], Open[_coconut_typevar_A_0], Closed[_coconut_typevar_A_0]]  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    _coconut_union_Boundary.__union_variants__ = (Unbounded, Open, Closed)  #37 (line in Coconut source)
    _coconut_union_Boundary.__union__ = _coconut_union_Boundary  #37 (line in Coconut source)
    Boundary = _coconut_union_Boundary  #37 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #46 (line in Coconut source)
if TYPE_CHECKING:  #46 (line in Coconut source)
    class _coconut_data_fields_Range(_coconut.typing.Tuple['Boundary[_coconut_typevar_A_1]', 'Boundary[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #46 (line in Coconut source)
        __match_args__ = ('lower', 'upper')  #46 (line in Coconut source)
        def __new__(cls, lower: 'Boundary[_coconut_typevar_A_1]', upper: 'Boundary[_coconut_typevar_A_1]'):  #46 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def lower(self) -> 'Boundary[_coconut_typevar_A_1]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
        @_coconut.property  #46 (line in Coconut source)
        def upper(self) -> 'Boundary[_coconut_typevar_A_1]':  #46 (line in Coconut source)
            raise _coconut.NotImplementedError()  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    class _coconut_data_fields_Range(_coconut.NamedTuple("Range", [("lower", 'Boundary[_coconut_typevar_A_1]'), ("upper", 'Boundary[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #46 (line in Coconut source)
        __slots__ = ()  #46 (line in Coconut source)
class Range(_coconut_data_fields_Range[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #46 (line in Coconut source)
    """
    data Range a = Range (Boundary a) (Boundary a)
    """  #49 (line in Coconut source)

    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('lower', 'upper')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        lower: Boundary[_coconut_typevar_A_1]  #46 (line in Coconut source)
        upper: Boundary[_coconut_typevar_A_1]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lower, upper,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

    def __show__(self) -> str:  #51 (line in Coconut source)
        return f"{_lower_end(self.lower)},{_upper_end(self.upper)}"  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def __repr__(self) -> str:  #53 (line in Coconut source)
        return _coconut_tail_call_of(show)(self)  #53 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lower', 'upper'))  #53 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def _shown(x: T.Any) -> str:  #56 (line in Coconut source)
    if (isinstance)(x, Fraction):  #56 (line in Coconut source)
        return _coconut_tail_call_of(showReal)(x)  #56 (line in Coconut source)
    return _coconut_tail_call_of(show)(x)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #56 (line in Coconut source)


if TYPE_CHECKING:  #59 (line in Coconut source)
    def _lower_end(x: Boundary[T.Any]) -> str:  #59 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #59 (line in Coconut source)
            if _coconut.isinstance(x, Unbounded) or _coconut.isinstance(x, Open) or _coconut.isinstance(x, Closed):  #59 (line in Coconut source)
                pass  #59 (line in Coconut source)
            else:  #59 (line in Coconut source)
                _coconut.match_must_be_total(x)  #59 (line in Coconut source)
        if _coconut.isinstance(x, Unbounded):  #61 (line in Coconut source)
            return "(-oo"  #61 (line in Coconut source)
        if _coconut.isinstance(x, Open):  #62 (line in Coconut source)
            _coconut_case_x_0 = x.x  #62 (line in Coconut source)
            return f"({_shown(_coconut_case_x_0)}"  #62 (line in Coconut source)
        if _coconut.isinstance(x, Closed):  #63 (line in Coconut source)
            _coconut_case_x_1 = x.x  #63 (line in Coconut source)
            return f"[{_shown(_coconut_case_x_1)}"  #63 (line in Coconut source)


        raise _coconut.NotImplementedError  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Boundary[T.Any]', "return": 'str'})  #59 (line in Coconut source)
    def _lower_end(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #59 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Unbounded):  #61 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Unbounded and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Unbounded, 'Unbounded', 0)  #61 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)

                return "(-oo"  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Open):  #62 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Open and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Open, 'Open', 1)  #62 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3[0]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                x = _coconut_match_set_name_x  #62 (line in Coconut source)

                return f"({_shown(x)}"  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Closed):  #63 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Closed and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Closed, 'Closed', 1)  #63 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)

                return f"[{_shown(x)}"  #63 (line in Coconut source)



        if _coconut_match_check_0 is False:  #59 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lower_end', _coconut_match_args, _coconut_match_kwargs)  #59 (line in Coconut source)




if TYPE_CHECKING:  #66 (line in Coconut source)
    def _upper_end(x: Boundary[T.Any]) -> str:  #66 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #66 (line in Coconut source)
            if _coconut.isinstance(x, Unbounded) or _coconut.isinstance(x, Open) or _coconut.isinstance(x, Closed):  #66 (line in Coconut source)
                pass  #66 (line in Coconut source)
            else:  #66 (line in Coconut source)
                _coconut.match_must_be_total(x)  #66 (line in Coconut source)
        if _coconut.isinstance(x, Unbounded):  #68 (line in Coconut source)
            return "oo)"  #68 (line in Coconut source)
        if _coconut.isinstance(x, Open):  #69 (line in Coconut source)
            _coconut_case_x_2 = x.x  #69 (line in Coconut source)
            return f"{_shown(_coconut_case_x_2)})"  #69 (line in Coconut source)
        if _coconut.isinstance(x, Closed):  #70 (line in Coconut source)
            _coconut_case_x_3 = x.x  #70 (line in Coconut source)
            return f"{_shown(_coconut_case_x_3)}]"  #70 (line in Coconut source)


        raise _coconut.NotImplementedError  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Boundary[T.Any]', "return": 'str'})  #66 (line in Coconut source)
    def _upper_end(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        if not _coconut_match_check_1:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Unbounded):  #68 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Unbounded and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, Unbounded, 'Unbounded', 0)  #68 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_1 = True  #68 (line in Coconut source)
            if _coconut_match_check_1:  #68 (line in Coconut source)

                return "oo)"  #68 (line in Coconut source)

        if not _coconut_match_check_1:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Open):  #69 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Open and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Open, 'Open', 1)  #69 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #69 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_1 = True  #69 (line in Coconut source)
            if _coconut_match_check_1:  #69 (line in Coconut source)
                x = _coconut_match_set_name_x  #69 (line in Coconut source)

                return f"{_shown(x)})"  #69 (line in Coconut source)

        if not _coconut_match_check_1:  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Closed):  #70 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Closed and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, Closed, 'Closed', 1)  #70 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_1 = True  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                x = _coconut_match_set_name_x  #70 (line in Coconut source)

                return f"{_shown(x)}]"  #70 (line in Coconut source)



        if _coconut_match_check_1 is False:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _upper_end', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




@_coconut_tco  #73 (line in Coconut source)
def ranges(prop: _coconut.typing.Callable[[T.Any], Condition]) -> IO[T.List[Range[T.Any]]]:  #73 (line in Coconut source)
    """
    ranges :: (OrdSymbolic (SBV a), Num a, SymVal a, SatModel a, Metric a) => (SBV a -> SBool) -> IO [Range a]
    -- the intervals in which a condition on one number is true. The function's parameter needs
    --  an annotation. It takes one question for each of them, so there shouldn't be too many
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(rangesWith)(defaultSMTCfg, prop)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ranges)  #73 (line in Coconut source)


@do  #82 (line in Coconut source)
@_coconut_lazy_annotated  #83 (line in Coconut source)
async def rangesWith(  #83 (line in Coconut source)
    config: SMTConfig,  #84 (line in Coconut source)
    prop: _coconut.typing.Callable[[T.Any], Condition]  #85 (line in Coconut source)
    ) -> IO[T.List[Range[T.Any]]]:  #86 (line in Coconut source)
    """
    rangesWith :: SMTConfig -> (SBV a -> SBool) -> IO [Range a]
    """  #89 (line in Coconut source)
    kind: T.Any = kindsOfArguments(prop)[0]  #90 (line in Coconut source)

    @do  #92 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"bool": lambda: not TYPE_CHECKING and bool, "Symbolic": lambda: not TYPE_CHECKING and Symbolic, "T": lambda: not TYPE_CHECKING and T})  #93 (line in Coconut source)
    async def bound(smallest: bool) -> Symbolic[T.Any]:  #93 (line in Coconut source)
        x = await free(kind, "x")  #94 (line in Coconut source)
        await constrain(prop(x))  #95 (line in Coconut source)
        return (minimize if smallest else maximize)("boundValue", x)  #96 (line in Coconut source)


    @do  #98 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Range": lambda: not TYPE_CHECKING and Range, "T": lambda: not TYPE_CHECKING and T, "bool": lambda: not TYPE_CHECKING and bool, "Symbolic": lambda: not TYPE_CHECKING and Symbolic, "Maybe": lambda: not TYPE_CHECKING and Maybe})  #99 (line in Coconut source)
    async def inside(now: Range[T.Any], wrong: bool) -> Symbolic[Maybe[T.Any]]:  #99 (line in Coconut source)
        x = await free(kind, "x")  #100 (line in Coconut source)
        await constrain(_above(now.lower, x))  #101 (line in Coconut source)
        await constrain(_below(now.upper, x))  #102 (line in Coconut source)
        await constrain(sNot(prop(x)) if wrong else True)  #103 (line in Coconut source)
        answer = await query(checkSat)  #104 (line in Coconut source)
        if answer == Unk():  #105 (line in Coconut source)
            return error("ranges: the solver doesn't know")  #106 (line in Coconut source)
        return getValue(x).__fmap__(Just) if answer == Sat() else pure(nothing)  #107 (line in Coconut source)


    @do  #109 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "Range": lambda: not TYPE_CHECKING and Range, "IO": lambda: not TYPE_CHECKING and  #110 (line in Coconut source)
        IO})  #113 (line in Coconut source)
    async def search(  #110 (line in Coconut source)
        left: T.List[Range[T.Any]],  #111 (line in Coconut source)
        found: T.List[Range[T.Any]]  #112 (line in Coconut source)
        ) -> IO[T.Any]:  #113 (line in Coconut source)
        if not left:  #114 (line in Coconut source)
            return pure(found)  #115 (line in Coconut source)
        now, *rest = left  #116 (line in Coconut source)
        if await runSMTWith(config, inside(now, False)) == nothing:  #117 (line in Coconut source)
            return search(rest, found)  #118 (line in Coconut source)
        outside: T.Any = await runSMTWith(config, inside(now, True))  #119 (line in Coconut source)
        if outside == nothing:  #120 (line in Coconut source)
            return search(rest, [*found, now])  #121 (line in Coconut source)
        middle: T.Any = Open(outside.x)  #122 (line in Coconut source)
        return search([Range(now.lower, middle), Range(middle, now.upper), *rest], found)  #123 (line in Coconut source)


    low = await optimizeWith(config, Lexicographic(), bound(True))  #125 (line in Coconut source)
    high = await optimizeWith(config, Lexicographic(), bound(False))  #126 (line in Coconut source)
    lowest, highest = _boundary(kind, low), _boundary(kind, high)  #127 (line in Coconut source)
    return pure([]) if lowest is None or highest is None else (  #128 (line in Coconut source)
        search([Range(lowest, highest),], []))  #129 (line in Coconut source)



if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def _boundary(kind: T.Any, result: T.Any) -> _coconut.typing.Optional[Boundary[T.Any]]:  #133 (line in Coconut source)
        """The smallest or largest number, or None if there isn't any."""  #133 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, LexicographicResult, 'LexicographicResult', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Unsatisfiable, 'Unsatisfiable', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, LexicographicResult, 'LexicographicResult', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Satisfiable, 'Satisfiable', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, SatExtField, 'SatExtField', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        if _coconut.isinstance(result, LexicographicResult) and _coconut.bool():  #136 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(LexicographicResult)(result))[0]  #136 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Unsatisfiable)  #136 (line in Coconut source)
            return None  #136 (line in Coconut source)
        if _coconut.isinstance(result, LexicographicResult) and _coconut.bool():  #139 (line in Coconut source)
            model = _coconut_sentinel  #137 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(LexicographicResult)(result))[0]  #139 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_1, Satisfiable) or _coconut.isinstance(_coconut_case_item_1, SatExtField))  #139 (line in Coconut source)
            return _end(kind, model.objectives[0][2])  #140 (line in Coconut source)
        return error("ranges: the solver doesn't know")  #141 (line in Coconut source)


else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('2 kind, result', {"kind": 'T.Any', "result": 'T.Any', "return": '_coconut.typing.Optional[Boundary[T.Any]]'})  #133 (line in Coconut source)
    def _boundary(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """The smallest or largest number, or None if there isn't any."""  #133 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        if not TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_sentinel  #133 (line in Coconut source)
        if not _coconut_match_check_2:  #136 (line in Coconut source)
            if not TYPE_CHECKING:  #136 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], LexicographicResult if TYPE_CHECKING or _coconut_type(LexicographicResult) is _coconut_type else _coconut_checkable(LexicographicResult))) if _coconut_match_args_len == 2 else False  #136 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #136 (line in Coconut source)
                if _coconut_match_args_len == 2:  #136 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #136 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, LexicographicResult if TYPE_CHECKING or _coconut_type(LexicographicResult) is _coconut_type else _coconut_checkable(LexicographicResult))):  #136 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_13, LexicographicResult, 'LexicographicResult', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #136 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_12[0]  #136 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_14, Unsatisfiable if TYPE_CHECKING or _coconut_type(Unsatisfiable) is _coconut_type else _coconut_checkable(Unsatisfiable)):  #136 (line in Coconut source)
                                _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Unsatisfiable, 'Unsatisfiable', 1)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                                if _coconut_match_temp_15 is not None:  #136 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #136 (line in Coconut source)
                                        _coconut_match_check_2 = True  #136 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #136 (line in Coconut source)
                                    _coconut_match_check_2 = None  #136 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_14, Unsatisfiable, 'Unsatisfiable', 1, ())  #136 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #136 (line in Coconut source)
                            _coconut_match_check_2 = None  #136 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_13, LexicographicResult, 'LexicographicResult', 1, ())  #136 (line in Coconut source)
                if _coconut_match_check_2:  #136 (line in Coconut source)

                    return None  #136 (line in Coconut source)

        if not _coconut_match_check_2:  #137 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #137 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("kind" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[0]  #137 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #137 (line in Coconut source)
                    if (not TYPE_CHECKING or  #137 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_16,  #138 (line in Coconut source)
                        LexicographicResult if TYPE_CHECKING or _coconut_type(LexicographicResult) is _coconut_type else _coconut_checkable(LexicographicResult))):  #139 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, LexicographicResult, 'LexicographicResult', 1) if TYPE_CHECKING or _coconut_match_temp_12 is not _coconut_match_temp_16 else _coconut_match_temp_16  # type: _coconut_matched_fields  #137 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #137 (line in Coconut source)
                            _coconut_match_temp_18 = _coconut_match_temp_17[0]  #137 (line in Coconut source)
                            if not _coconut_match_kwargs:  #137 (line in Coconut source)
                                _coconut_match_check_2 = True  #137 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #137 (line in Coconut source)
                            _coconut_match_check_2 = None  #137 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, LexicographicResult, 'LexicographicResult', 1, ())  #137 (line in Coconut source)
                if _coconut_match_check_2:  #137 (line in Coconut source)
                    _coconut_match_check_2 = False  #137 (line in Coconut source)
                    if not _coconut_match_check_2:  #137 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, Satisfiable if TYPE_CHECKING or _coconut_type(Satisfiable) is _coconut_type else _coconut_checkable(Satisfiable)):  #137 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, Satisfiable, 'Satisfiable', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #137 (line in Coconut source)
                                _coconut_match_set_name_model = _coconut_match_temp_19[0]  #137 (line in Coconut source)
                                _coconut_match_check_2 = True  #137 (line in Coconut source)
                        if _coconut_match_check_2:  #137 (line in Coconut source)
                            model = _coconut_match_set_name_model  #137 (line in Coconut source)

                    if not _coconut_match_check_2:  #137 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_18  #137 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_20, SatExtField if TYPE_CHECKING or _coconut_type(SatExtField) is _coconut_type else _coconut_checkable(SatExtField)):  #137 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, SatExtField, 'SatExtField', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #137 (line in Coconut source)
                                _coconut_match_set_name_model = _coconut_match_temp_21[0]  #137 (line in Coconut source)
                                _coconut_match_check_2 = True  #137 (line in Coconut source)
                        if _coconut_match_check_2:  #137 (line in Coconut source)
                            model = _coconut_match_set_name_model  #137 (line in Coconut source)

                if _coconut_match_check_2:  #137 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #137 (line in Coconut source)

                    return _coconut_tail_call_of(_end)(kind, model.objectives[0][2])  #140 (line in Coconut source)

        if not _coconut_match_check_2:  #141 (line in Coconut source)
            if _coconut_match_args_len == 2:  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_2 = True  #141 (line in Coconut source)
            if _coconut_match_check_2:  #141 (line in Coconut source)

                return _coconut_tail_call_of(error)("ranges: the solver doesn't know")  #141 (line in Coconut source)



        if not _coconut_match_check_2:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _boundary', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #133 (line in Coconut source)




@_coconut_tco  #144 (line in Coconut source)
def _end(kind: T.Any, best: T.Any) -> Boundary[T.Any]:  #144 (line in Coconut source)
    if best.infinite:  #145 (line in Coconut source)
        return Unbounded()  #145 (line in Coconut source)
    return _coconut_tail_call_of((Open if best.beside else Closed))(toValue(kind, best.value))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_end)  #144 (line in Coconut source)


if TYPE_CHECKING:  #150 (line in Coconut source)
    def _above(bound: Boundary[T.Any], x: SBV[T.Any]) -> Condition:  #150 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #150 (line in Coconut source)
            if _coconut.isinstance(bound, Unbounded) or _coconut.isinstance(bound, Open) or _coconut.isinstance(bound, Closed):  #150 (line in Coconut source)
                pass  #150 (line in Coconut source)
            else:  #150 (line in Coconut source)
                _coconut.match_must_be_total(bound)  #150 (line in Coconut source)
        if _coconut.isinstance(bound, Unbounded):  #152 (line in Coconut source)
            return True  #152 (line in Coconut source)
        if _coconut.isinstance(bound, Open):  #153 (line in Coconut source)
            _coconut_case_y_0 = bound.x  #153 (line in Coconut source)
            return x > _coconut_case_y_0  #153 (line in Coconut source)
        if _coconut.isinstance(bound, Closed):  #154 (line in Coconut source)
            _coconut_case_y_1 = bound.x  #154 (line in Coconut source)
            return x >= _coconut_case_y_1  #154 (line in Coconut source)


        raise _coconut.NotImplementedError  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    @_coconut_match_params('1 bound, x', {"bound": 'Boundary[T.Any]', "x": 'SBV[T.Any]', "return": 'Condition'})  #150 (line in Coconut source)
    def _above(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #150 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #150 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #150 (line in Coconut source)
        if not _coconut_match_check_3:  #152 (line in Coconut source)
            if _coconut_match_args_len == 2:  #152 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, Unbounded):  #152 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Unbounded and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, Unbounded, 'Unbounded', 0)  #152 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_3 = True  #152 (line in Coconut source)
            if _coconut_match_check_3:  #152 (line in Coconut source)

                return True  #152 (line in Coconut source)

        if not _coconut_match_check_3:  #153 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #153 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #153 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Open):  #153 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Open and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, Open, 'Open', 1)  #153 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #153 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_26[0]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_3 = True  #153 (line in Coconut source)
            if _coconut_match_check_3:  #153 (line in Coconut source)
                y = _coconut_match_set_name_y  #153 (line in Coconut source)
                x = _coconut_match_set_name_x  #153 (line in Coconut source)

                return x > y  #153 (line in Coconut source)

        if not _coconut_match_check_3:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #154 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Closed):  #154 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Closed and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, Closed, 'Closed', 1)  #154 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #154 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_29[0]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_3 = True  #154 (line in Coconut source)
            if _coconut_match_check_3:  #154 (line in Coconut source)
                y = _coconut_match_set_name_y  #154 (line in Coconut source)
                x = _coconut_match_set_name_x  #154 (line in Coconut source)

                return x >= y  #154 (line in Coconut source)



        if _coconut_match_check_3 is False:  #150 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _above', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)




if TYPE_CHECKING:  #157 (line in Coconut source)
    def _below(bound: Boundary[T.Any], x: SBV[T.Any]) -> Condition:  #157 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #157 (line in Coconut source)
            if _coconut.isinstance(bound, Unbounded) or _coconut.isinstance(bound, Open) or _coconut.isinstance(bound, Closed):  #157 (line in Coconut source)
                pass  #157 (line in Coconut source)
            else:  #157 (line in Coconut source)
                _coconut.match_must_be_total(bound)  #157 (line in Coconut source)
        if _coconut.isinstance(bound, Unbounded):  #159 (line in Coconut source)
            return True  #159 (line in Coconut source)
        if _coconut.isinstance(bound, Open):  #160 (line in Coconut source)
            _coconut_case_y_2 = bound.x  #160 (line in Coconut source)
            return x < _coconut_case_y_2  #160 (line in Coconut source)
        if _coconut.isinstance(bound, Closed):  #161 (line in Coconut source)
            _coconut_case_y_3 = bound.x  #161 (line in Coconut source)
            return x <= _coconut_case_y_3  #161 (line in Coconut source)


        raise _coconut.NotImplementedError  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    @_coconut_match_params('1 bound, x', {"bound": 'Boundary[T.Any]', "x": 'SBV[T.Any]', "return": 'Condition'})  #157 (line in Coconut source)
    def _below(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #157 (line in Coconut source)
        if not _coconut_match_check_4:  #159 (line in Coconut source)
            if _coconut_match_args_len == 2:  #159 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Unbounded):  #159 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Unbounded and _coconut.len(_coconut_match_temp_30) == 0 else _coconut_match_data_fields(_coconut_match_temp_30, Unbounded, 'Unbounded', 0)  #159 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_4 = True  #159 (line in Coconut source)
            if _coconut_match_check_4:  #159 (line in Coconut source)

                return True  #159 (line in Coconut source)

        if not _coconut_match_check_4:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #160 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Open):  #160 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is Open and _coconut.len(_coconut_match_temp_32) == 1 else _coconut_match_data_fields(_coconut_match_temp_32, Open, 'Open', 1)  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33  #160 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_34[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_4 = True  #160 (line in Coconut source)
            if _coconut_match_check_4:  #160 (line in Coconut source)
                y = _coconut_match_set_name_y  #160 (line in Coconut source)
                x = _coconut_match_set_name_x  #160 (line in Coconut source)

                return x < y  #160 (line in Coconut source)

        if not _coconut_match_check_4:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #161 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Closed):  #161 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is Closed and _coconut.len(_coconut_match_temp_35) == 1 else _coconut_match_data_fields(_coconut_match_temp_35, Closed, 'Closed', 1)  #161 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #161 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_37[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_4 = True  #161 (line in Coconut source)
            if _coconut_match_check_4:  #161 (line in Coconut source)
                y = _coconut_match_set_name_y  #161 (line in Coconut source)
                x = _coconut_match_set_name_x  #161 (line in Coconut source)

                return x <= y  #161 (line in Coconut source)



        if _coconut_match_check_4 is False:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _below', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)




__all__ = [  #164 (line in Coconut source)
    "Boundary",  #165 (line in Coconut source)
    "Closed",  #166 (line in Coconut source)
    "Open",  #167 (line in Coconut source)
    "Range",  #168 (line in Coconut source)
    "ranges",  #169 (line in Coconut source)
    "rangesWith",  #170 (line in Coconut source)
    "Unbounded"]  #171 (line in Coconut source)
