#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf6f5182

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Numeric/Units/Dimensional/UnitNames.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Units.Dimensional.UnitNames (the dimensional package): the names of
units, which are abbreviated to print them, and have a name for other programs
(from the UCUM) too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.num import Rational  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.ExactPi import asExactPi  #12 (line in Coconut source)
from prelude.Data.ExactPi import toExactRational  #12 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #13 (line in Coconut source)
from prelude.Numeric.Units.Dimensional.Dimensions import Dim  #14 (line in Coconut source)


@deriving(Ord, Read)  #17 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('InterchangeNameAuthority'))  #18 (line in Coconut source)
class _coconut_union_InterchangeNameAuthority(_coconut.union_base):  #18 (line in Coconut source)
    """
    data InterchangeNameAuthority = UCUM | DimensionalLibrary | Custom
    -- who chose a name
    """  #22 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UCUM], _coconut.typing.Type[DimensionalLibrary], _coconut.typing.Type[Custom]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_InterchangeNameAuthority]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('UCUM', 'DimensionalLibrary', 'Custom')  #18 (line in Coconut source)
class UCUM(_coconut_union_InterchangeNameAuthority, _coconut.collections.namedtuple("UCUM", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

class DimensionalLibrary(_coconut_union_InterchangeNameAuthority, _coconut.collections.namedtuple("DimensionalLibrary", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class Custom(_coconut_union_InterchangeNameAuthority, _coconut.collections.namedtuple("Custom", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)



if TYPE_CHECKING:  #18 (line in Coconut source)
    InterchangeNameAuthority = UCUM | DimensionalLibrary | Custom  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_InterchangeNameAuthority.__union_variants__ = (UCUM, DimensionalLibrary, Custom)  #18 (line in Coconut source)
    _coconut_union_InterchangeNameAuthority.__union__ = _coconut_union_InterchangeNameAuthority  #18 (line in Coconut source)
    InterchangeNameAuthority = _coconut_union_InterchangeNameAuthority  #18 (line in Coconut source)

class InterchangeName(_coconut.typing.NamedTuple("InterchangeName", [("name", 'str'), ("authority", 'InterchangeNameAuthority'), ("isAtomic", 'bool')])):  #28 (line in Coconut source)
    """
    data InterchangeName = InterchangeName { name :: String, authority :: InterchangeNameAuthority, isAtomic :: Bool }
    """  #31 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('name', 'authority', 'isAtomic')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        name: str  #28 (line in Coconut source)
        authority: InterchangeNameAuthority  #28 (line in Coconut source)
        isAtomic: bool  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, authority, isAtomic,) = _coconut.data_field_getters(3)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    def __show__(self) -> str:  #32 (line in Coconut source)
        return f"{self.name} (Issued by {type(self.authority).__name__})"  #32 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'authority', 'isAtomic'))  #32 (line in Coconut source)

class NameAtom(_coconut.typing.NamedTuple("NameAtom", [("interchangeName", 'InterchangeName'), ("abbreviation_en", 'str'), ("name_en", 'str')])):  #35 (line in Coconut source)
    """
    data NameAtom (m :: NameAtomType)
    -- a unit's names: for other programs, abbreviated, and in full
    """  #39 (line in Coconut source)


    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('interchangeName', 'abbreviation_en', 'name_en')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        interchangeName: InterchangeName  #35 (line in Coconut source)
        abbreviation_en: str  #35 (line in Coconut source)
        name_en: str  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interchangeName, abbreviation_en, name_en,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interchangeName', 'abbreviation_en', 'name_en'))  #35 (line in Coconut source)

@derive_data_methods  #42 (line in Coconut source)
class Prefix(_coconut.typing.NamedTuple("Prefix", [("prefixName", 'NameAtom'), ("scaleFactor", 'Rational')])):  #43 (line in Coconut source)
    """
    data Prefix = Prefix { prefixName :: PrefixName, scaleFactor :: Rational }
    """  #46 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('prefixName', 'scaleFactor')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        prefixName: NameAtom  #43 (line in Coconut source)
        scaleFactor: Rational  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefixName, scaleFactor,) = _coconut.data_field_getters(2)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

    def __lt__(self, other) -> bool:  #47 (line in Coconut source)
        return self.scaleFactor < other.scaleFactor  #47 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefixName', 'scaleFactor'))  #47 (line in Coconut source)

class _coconut_union_UnitName(_coconut.union_base):  #50 (line in Coconut source)
    """
    data UnitName (m :: Metricality)
    -- only a MetricAtomic can have a prefix. They're combined with *, /, and **
    """  #54 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[One], _coconut.typing.Type[MetricAtomic], _coconut.typing.Type[Atomic], _coconut.typing.Type[Prefixed], _coconut.typing.Type[Product], _coconut.typing.Type[Quotient], _coconut.typing.Type[Power], _coconut.typing.Type[Grouped]], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UnitName]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('One', 'MetricAtomic', 'Atomic', 'Prefixed', 'Product', 'Quotient', 'Power', 'Grouped')  #50 (line in Coconut source)

    @_coconut_tco  #65 (line in Coconut source)
    def __show__(self: UnitName) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #65 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(self)  #65 (line in Coconut source)


    def __mul__(self: UnitName, other: UnitName) -> UnitName:  # type: ignore[override]  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
        return Product(self, other)  # type: ignore[override]  #67 (line in Coconut source)


    def __truediv__(self: UnitName, other: UnitName) -> UnitName:  # pyright: ignore[reportGeneralTypeIssues]  #69 (line in Coconut source)
        return Quotient(self if isAtomic(self) or (isinstance)(self, Product) else Grouped(self), other)  #70 (line in Coconut source)


    def __pow__(self: UnitName, n: int) -> UnitName:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
        return Power(self if isAtomic(self) else Grouped(self), n)  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)
_coconut.class_named(_coconut_py_str('UnitName'))(_coconut_union_UnitName)  #50 (line in Coconut source)
class One(_coconut_union_UnitName, _coconut.collections.namedtuple("One", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class MetricAtomic(_coconut_union_UnitName, _coconut.typing.NamedTuple("MetricAtomic", [("atom", 'NameAtom')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('atom',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        atom: NameAtom  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (atom,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('atom',))  #56 (line in Coconut source)
class Atomic(_coconut_union_UnitName, _coconut.typing.NamedTuple("Atomic", [("atom", 'NameAtom')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('atom',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        atom: NameAtom  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (atom,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('atom',))  #57 (line in Coconut source)
class Prefixed(_coconut_union_UnitName, _coconut.typing.NamedTuple("Prefixed", [("prefix", 'NameAtom'), ("name", 'UnitName')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('prefix', 'name')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        prefix: NameAtom  #58 (line in Coconut source)
        name: UnitName  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix, name,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix', 'name'))  #58 (line in Coconut source)
class Product(_coconut_union_UnitName, _coconut.typing.NamedTuple("Product", [("first", 'UnitName'), ("second", 'UnitName')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('first', 'second')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        first: UnitName  #59 (line in Coconut source)
        second: UnitName  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #59 (line in Coconut source)
class Quotient(_coconut_union_UnitName, _coconut.typing.NamedTuple("Quotient", [("first", 'UnitName'), ("second", 'UnitName')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('first', 'second')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        first: UnitName  #60 (line in Coconut source)
        second: UnitName  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #60 (line in Coconut source)
class Power(_coconut_union_UnitName, _coconut.typing.NamedTuple("Power", [("name", 'UnitName'), ("power", 'int')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('name', 'power')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        name: UnitName  #61 (line in Coconut source)
        power: int  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, power,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'power'))  #61 (line in Coconut source)
class Grouped(_coconut_union_UnitName, _coconut.typing.NamedTuple("Grouped", [("name", 'UnitName')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('name',)  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        name: UnitName  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #62 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    UnitName = One | MetricAtomic | Atomic | Prefixed | Product | Quotient | Power | Grouped  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_UnitName.__union_variants__ = (One, MetricAtomic, Atomic, Prefixed, Product, Quotient, Power, Grouped)  #50 (line in Coconut source)
    _coconut_union_UnitName.__union__ = _coconut_union_UnitName  #50 (line in Coconut source)
    UnitName = _coconut_union_UnitName  #50 (line in Coconut source)

if TYPE_CHECKING:  #75 (line in Coconut source)
    def _shown(name: UnitName) -> str:  #75 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #75 (line in Coconut source)
            if _coconut.isinstance(name, One) or _coconut.isinstance(name, MetricAtomic) or _coconut.isinstance(name, Atomic) or _coconut.isinstance(name, Prefixed) or _coconut.isinstance(name, Product) or _coconut.isinstance(name, Quotient) or _coconut.isinstance(name, Power) or _coconut.isinstance(name, Grouped):  #75 (line in Coconut source)
                pass  #75 (line in Coconut source)
            else:  #75 (line in Coconut source)
                _coconut.match_must_be_total(name)  #75 (line in Coconut source)
        if _coconut.isinstance(name, One):  #77 (line in Coconut source)
            return "1"  #77 (line in Coconut source)
        if (_coconut.isinstance(name, MetricAtomic) or _coconut.isinstance(name, Atomic)):  #78 (line in Coconut source)
            a = _coconut_sentinel  #78 (line in Coconut source)
            return a.abbreviation_en  #78 (line in Coconut source)
        if _coconut.isinstance(name, Prefixed):  #79 (line in Coconut source)
            p = name.prefix  #79 (line in Coconut source)
            _coconut_case_n_0 = name.name  #79 (line in Coconut source)
            return p.abbreviation_en + _shown(_coconut_case_n_0)  #79 (line in Coconut source)
        if _coconut.isinstance(name, Product):  #80 (line in Coconut source)
            _coconut_case_x_0 = name.first  #80 (line in Coconut source)
            _coconut_case_y_0 = name.second  #80 (line in Coconut source)
            return f"{_shown(_coconut_case_x_0)}\xa0{_shown(_coconut_case_y_0)}"  #80 (line in Coconut source)
        if _coconut.isinstance(name, Quotient):  #81 (line in Coconut source)
            _coconut_case_x_1 = name.first  #81 (line in Coconut source)
            _coconut_case_y_1 = name.second  #81 (line in Coconut source)
            return f"{_shown(_coconut_case_x_1)}\xa0/\xa0{_shown(_coconut_case_y_1)}"  #81 (line in Coconut source)
        if _coconut.isinstance(name, Power):  #82 (line in Coconut source)
            _coconut_case_x_2 = name.name  #82 (line in Coconut source)
            _coconut_case_n_1 = name.power  #82 (line in Coconut source)
            return f"{_shown(_coconut_case_x_2)}^{_coconut_case_n_1}"  #82 (line in Coconut source)
        if _coconut.isinstance(name, Grouped):  #83 (line in Coconut source)
            _coconut_case_x_3 = name.name  #83 (line in Coconut source)
            return f"({_shown(_coconut_case_x_3)})"  #83 (line in Coconut source)


        raise _coconut.NotImplementedError  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'str'})  #75 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, One):  #77 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is One and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, One, 'One', 0)  #77 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)

                return "1"  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                _coconut_match_check_0 = False  #78 (line in Coconut source)
                if not _coconut_match_check_0:  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, MetricAtomic):  #78 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is MetricAtomic and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, MetricAtomic, 'MetricAtomic', 1)  #78 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #78 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_3[0]  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
                    if _coconut_match_check_0:  #78 (line in Coconut source)
                        a = _coconut_match_set_name_a  #78 (line in Coconut source)

                if not _coconut_match_check_0:  #78 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Atomic):  #78 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Atomic and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Atomic, 'Atomic', 1)  #78 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #78 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_5[0]  #78 (line in Coconut source)
                            _coconut_match_check_0 = True  #78 (line in Coconut source)
                    if _coconut_match_check_0:  #78 (line in Coconut source)
                        a = _coconut_match_set_name_a  #78 (line in Coconut source)


            if _coconut_match_check_0:  #78 (line in Coconut source)

                return a.abbreviation_en  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Prefixed):  #79 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Prefixed and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Prefixed, 'Prefixed', 2)  #79 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_7[0]  #79 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_7[1]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                p = _coconut_match_set_name_p  #79 (line in Coconut source)
                n = _coconut_match_set_name_n  #79 (line in Coconut source)

                return p.abbreviation_en + _shown(n)  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Product):  #80 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Product and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Product, 'Product', 2)  #80 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #80 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[1]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)
                y = _coconut_match_set_name_y  #80 (line in Coconut source)

                return f"{_shown(x)}\xa0{_shown(y)}"  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Quotient):  #81 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Quotient and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Quotient, 'Quotient', 2)  #81 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #81 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_11[1]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)
                y = _coconut_match_set_name_y  #81 (line in Coconut source)

                return f"{_shown(x)}\xa0/\xa0{_shown(y)}"  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Power):  #82 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Power and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Power, 'Power', 2)  #82 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #82 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #82 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_13[1]  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)
                n = _coconut_match_set_name_n  #82 (line in Coconut source)

                return f"{_shown(x)}^{n}"  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Grouped):  #83 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Grouped and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Grouped, 'Grouped', 1)  #83 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                return f"({_shown(x)})"  #83 (line in Coconut source)



        if _coconut_match_check_0 is False:  #75 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown:', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)




def isAtomic(name: UnitName) -> bool:  #86 (line in Coconut source)
    """
    isAtomic :: UnitName m -> Bool
    """  #89 (line in Coconut source)
    return not (isinstance)(name, (Product, Quotient, Power))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAtomic)  #86 (line in Coconut source)


if TYPE_CHECKING:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    def asAtomic(name: UnitName) -> Maybe[NameAtom]:  #93 (line in Coconut source)
        """
    asAtomic :: UnitName m -> Maybe (NameAtom (UnitAtom m))
    """  #93 (line in Coconut source)

        if (_coconut.isinstance(name, MetricAtomic) or _coconut.isinstance(name, Atomic)):  #98 (line in Coconut source)
            a = _coconut_sentinel  #98 (line in Coconut source)
            return Just(a)  #98 (line in Coconut source)
        return nothing  #99 (line in Coconut source)


else:  #93 (line in Coconut source)
    @_coconut_tco  #93 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'Maybe[NameAtom]'})  #96 (line in Coconut source)
    def asAtomic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #93 (line in Coconut source)
        """
    asAtomic :: UnitName m -> Maybe (NameAtom (UnitAtom m))
    """  #93 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #93 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #93 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #93 (line in Coconut source)
        if not _coconut_match_check_1:  #98 (line in Coconut source)
            if _coconut_match_args_len == 1:  #98 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                _coconut_match_check_1 = False  #98 (line in Coconut source)
                if not _coconut_match_check_1:  #98 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, MetricAtomic):  #98 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is MetricAtomic and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, MetricAtomic, 'MetricAtomic', 1)  #98 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #98 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_17[0]  #98 (line in Coconut source)
                            _coconut_match_check_1 = True  #98 (line in Coconut source)
                    if _coconut_match_check_1:  #98 (line in Coconut source)
                        a = _coconut_match_set_name_a  #98 (line in Coconut source)

                if not _coconut_match_check_1:  #98 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_16  #98 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Atomic):  #98 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Atomic and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Atomic, 'Atomic', 1)  #98 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #98 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_19[0]  #98 (line in Coconut source)
                            _coconut_match_check_1 = True  #98 (line in Coconut source)
                    if _coconut_match_check_1:  #98 (line in Coconut source)
                        a = _coconut_match_set_name_a  #98 (line in Coconut source)


            if _coconut_match_check_1:  #98 (line in Coconut source)

                return _coconut_tail_call_of(Just)(a)  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            if _coconut_match_args_len == 1:  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)

                return nothing  #99 (line in Coconut source)



        if _coconut_match_check_1 is False:  #93 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asAtomic:', _coconut_match_args, _coconut_match_kwargs)  #93 (line in Coconut source)




if TYPE_CHECKING:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def reduce_(name: UnitName) -> UnitName:  #102 (line in Coconut source)
        """
    reduce :: UnitName m -> UnitName m
    -- without the parts that say nothing, such as * 1 and ^ 1
    """  #102 (line in Coconut source)

        if _coconut.isinstance(name, Product):  #108 (line in Coconut source)
            _coconut_case_x_4 = name.first  #108 (line in Coconut source)
            _coconut_case_y_2 = name.second  #108 (line in Coconut source)
            return _reduced(reduce_(_coconut_case_x_4) * reduce_(_coconut_case_y_2))  #108 (line in Coconut source)
        if _coconut.isinstance(name, Quotient):  #109 (line in Coconut source)
            _coconut_case_x_5 = name.first  #109 (line in Coconut source)
            _coconut_case_y_3 = name.second  #109 (line in Coconut source)
            return _reduced(reduce_(_coconut_case_x_5) / reduce_(_coconut_case_y_3))  #109 (line in Coconut source)
        if _coconut.isinstance(name, Power):  #110 (line in Coconut source)
            _coconut_case_x_6 = name.name  #110 (line in Coconut source)
            n = name.power  #110 (line in Coconut source)
            return _reduced(reduce_(_coconut_case_x_6)**n)  #110 (line in Coconut source)
        if _coconut.isinstance(name, Grouped):  #111 (line in Coconut source)
            _coconut_case_x_7 = name.name  #111 (line in Coconut source)
            return reduce_(_coconut_case_x_7)  #111 (line in Coconut source)
        _coconut_case_x_8 = name  #112 (line in Coconut source)
        return _coconut_case_x_8  #112 (line in Coconut source)


else:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'UnitName'})  #106 (line in Coconut source)
    def reduce_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
        """
    reduce :: UnitName m -> UnitName m
    -- without the parts that say nothing, such as * 1 and ^ 1
    """  #102 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #102 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #102 (line in Coconut source)
        while True:  #102 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #102 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #102 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
            if not _coconut_match_check_2:  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Product):  #108 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Product and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, Product, 'Product', 2)  #108 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #108 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_21[0]  #108 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_21[1]  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_2 = True  #108 (line in Coconut source)
                if _coconut_match_check_2:  #108 (line in Coconut source)
                    x = _coconut_match_set_name_x  #108 (line in Coconut source)
                    y = _coconut_match_set_name_y  #108 (line in Coconut source)

                    return _coconut_tail_call_of(_reduced)(reduce_(x) * reduce_(y))  #108 (line in Coconut source)

            if not _coconut_match_check_2:  #109 (line in Coconut source)
                if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Quotient):  #109 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Quotient and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, Quotient, 'Quotient', 2)  #109 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #109 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_23[0]  #109 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_23[1]  #109 (line in Coconut source)
                            if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                _coconut_match_check_2 = True  #109 (line in Coconut source)
                if _coconut_match_check_2:  #109 (line in Coconut source)
                    x = _coconut_match_set_name_x  #109 (line in Coconut source)
                    y = _coconut_match_set_name_y  #109 (line in Coconut source)

                    return _coconut_tail_call_of(_reduced)(reduce_(x) / reduce_(y))  #109 (line in Coconut source)

            if not _coconut_match_check_2:  #110 (line in Coconut source)
                if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Power):  #110 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Power and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, Power, 'Power', 2)  #110 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #110 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_25[0]  #110 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_25[1]  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_2 = True  #110 (line in Coconut source)
                if _coconut_match_check_2:  #110 (line in Coconut source)
                    x = _coconut_match_set_name_x  #110 (line in Coconut source)
                    n = _coconut_match_set_name_n  #110 (line in Coconut source)

                    return _coconut_tail_call_of(_reduced)(reduce_(x)**n)  #110 (line in Coconut source)

            if not _coconut_match_check_2:  #111 (line in Coconut source)
                if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Grouped):  #111 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Grouped and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Grouped, 'Grouped', 1)  #111 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #111 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_27[0]  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_2 = True  #111 (line in Coconut source)
                if _coconut_match_check_2:  #111 (line in Coconut source)
                    x = _coconut_match_set_name_x  #111 (line in Coconut source)

                    try:  #111 (line in Coconut source)
                        _coconut_tre_check_0 = reduce_ is _coconut_recursive_func_0  #111 (line in Coconut source)
                    except _coconut.NameError:  #111 (line in Coconut source)
                        _coconut_tre_check_0 = False  #111 (line in Coconut source)
                    if _coconut_tre_check_0:  #111 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #111 (line in Coconut source)
                        continue  #111 (line in Coconut source)
                    else:  #111 (line in Coconut source)
                        return _coconut_tail_call_of(reduce_)(x)  #111 (line in Coconut source)


            if not _coconut_match_check_2:  #112 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #112 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_2 = True  #112 (line in Coconut source)
                if _coconut_match_check_2:  #112 (line in Coconut source)
                    x = _coconut_match_set_name_x  #112 (line in Coconut source)

                    return x  #112 (line in Coconut source)



            if _coconut_match_check_2 is False:  #102 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def reduce_:', _coconut_match_args, _coconut_match_kwargs)  #102 (line in Coconut source)
            return None  #102 (line in Coconut source)

    _coconut_recursive_func_0 = reduce_  #102 (line in Coconut source)



if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def _reduced(name: UnitName) -> UnitName:  #115 (line in Coconut source)
        """reduce_, when the parts have been."""  #115 (line in Coconut source)

        if (_coconut.isinstance(name, Product) and _coconut.isinstance(name.first, One) or _coconut.isinstance(name, Product) and _coconut.isinstance(name.second, One) or _coconut.isinstance(name, Quotient) and _coconut.isinstance(name.second, One)) and _coconut.bool():  #118 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #118 (line in Coconut source)
            return _coconut_case_x_9  #118 (line in Coconut source)
        if _coconut.isinstance(name, Power) and (_coconut.isinstance(name.name, Power) or _coconut.isinstance(name.name, Grouped) and _coconut.isinstance(name.name.name, Power)) and _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_x_10 = m = _coconut_sentinel  #119 (line in Coconut source)
            n = name.power  #119 (line in Coconut source)
            return _reduced(_coconut_case_x_10**(m * n))  #119 (line in Coconut source)
        if _coconut.isinstance(name, Power) and name.power == 0:  #120 (line in Coconut source)
            return One()  #120 (line in Coconut source)
        if _coconut.isinstance(name, Power) and name.power == 1:  #121 (line in Coconut source)
            _coconut_case_x_11 = name.name  #121 (line in Coconut source)
            return _reduced(_coconut_case_x_11)  #121 (line in Coconut source)
        if _coconut.isinstance(name, Grouped):  #122 (line in Coconut source)
            _coconut_case_x_12 = name.name  #122 (line in Coconut source)
            return _coconut_case_x_12  #122 (line in Coconut source)
        _coconut_case_x_13 = _coconut_sentinel  #123 (line in Coconut source)
        return _coconut_case_x_13  #123 (line in Coconut source)


else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'UnitName'})  #116 (line in Coconut source)
    def _reduced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        """reduce_, when the parts have been."""  #115 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #115 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #115 (line in Coconut source)
        while True:  #115 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #115 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
            if not _coconut_match_check_3:  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_3 = True  #118 (line in Coconut source)
                if _coconut_match_check_3:  #118 (line in Coconut source)
                    _coconut_match_check_3 = False  #118 (line in Coconut source)
                    if not _coconut_match_check_3:  #118 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_29, Product):  #118 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Product and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Product, 'Product', 2)  #118 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #118 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_temp_30[0]  #118 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_30[1]  #118 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_31, One):  #118 (line in Coconut source)
                                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is One and _coconut.len(_coconut_match_temp_31) == 0 else _coconut_match_data_fields(_coconut_match_temp_31, One, 'One', 0)  #118 (line in Coconut source)
                                    if _coconut_match_temp_32 is not None:  #118 (line in Coconut source)
                                        _coconut_match_check_3 = True  #118 (line in Coconut source)
                        if _coconut_match_check_3:  #118 (line in Coconut source)
                            x = _coconut_match_set_name_x  #118 (line in Coconut source)

                    if not _coconut_match_check_3:  #118 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_29  #118 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_33, Product):  #118 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Product and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, Product, 'Product', 2)  #118 (line in Coconut source)
                            if _coconut_match_temp_34 is not None:  #118 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_34[0]  #118 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_match_temp_34[1]  #118 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_35, One):  #118 (line in Coconut source)
                                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is One and _coconut.len(_coconut_match_temp_35) == 0 else _coconut_match_data_fields(_coconut_match_temp_35, One, 'One', 0)  #118 (line in Coconut source)
                                    if _coconut_match_temp_36 is not None:  #118 (line in Coconut source)
                                        _coconut_match_check_3 = True  #118 (line in Coconut source)
                        if _coconut_match_check_3:  #118 (line in Coconut source)
                            x = _coconut_match_set_name_x  #118 (line in Coconut source)

                    if not _coconut_match_check_3:  #118 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_29  #118 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_37, Quotient):  #118 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Quotient and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, Quotient, 'Quotient', 2)  #118 (line in Coconut source)
                            if _coconut_match_temp_38 is not None:  #118 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_38[0]  #118 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_temp_38[1]  #118 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_39, One):  #118 (line in Coconut source)
                                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is One and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, One, 'One', 0)  #118 (line in Coconut source)
                                    if _coconut_match_temp_40 is not None:  #118 (line in Coconut source)
                                        _coconut_match_check_3 = True  #118 (line in Coconut source)
                        if _coconut_match_check_3:  #118 (line in Coconut source)
                            x = _coconut_match_set_name_x  #118 (line in Coconut source)


                if _coconut_match_check_3:  #118 (line in Coconut source)

                    return x  #118 (line in Coconut source)

            if not _coconut_match_check_3:  #119 (line in Coconut source)
                if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #119 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Power):  #119 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Power and _coconut.len(_coconut_match_temp_41) == 2 else _coconut_match_data_fields(_coconut_match_temp_41, Power, 'Power', 2)  #119 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #119 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_42[0]  #119 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_42[1]  #119 (line in Coconut source)
                            if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                _coconut_match_check_3 = True  #119 (line in Coconut source)
                if _coconut_match_check_3:  #119 (line in Coconut source)
                    _coconut_match_check_3 = False  #119 (line in Coconut source)
                    if not _coconut_match_check_3:  #119 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_43, Power):  #119 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Power and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, Power, 'Power', 2)  #119 (line in Coconut source)
                            if _coconut_match_temp_44 is not None:  #119 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_44[0]  #119 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_44[1]  #119 (line in Coconut source)
                                _coconut_match_check_3 = True  #119 (line in Coconut source)
                        if _coconut_match_check_3:  #119 (line in Coconut source)
                            x = _coconut_match_set_name_x  #119 (line in Coconut source)
                            m = _coconut_match_set_name_m  #119 (line in Coconut source)

                    if not _coconut_match_check_3:  #119 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_43  #119 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_45, Grouped):  #119 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Grouped and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, Grouped, 'Grouped', 1)  #119 (line in Coconut source)
                            if _coconut_match_temp_46 is not None:  #119 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_temp_46[0]  #119 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_47, Power):  #119 (line in Coconut source)
                                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Power and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, Power, 'Power', 2)  #119 (line in Coconut source)
                                    if _coconut_match_temp_48 is not None:  #119 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_48[0]  #119 (line in Coconut source)
                                        _coconut_match_set_name_m = _coconut_match_temp_48[1]  #119 (line in Coconut source)
                                        _coconut_match_check_3 = True  #119 (line in Coconut source)
                        if _coconut_match_check_3:  #119 (line in Coconut source)
                            x = _coconut_match_set_name_x  #119 (line in Coconut source)
                            m = _coconut_match_set_name_m  #119 (line in Coconut source)


                if _coconut_match_check_3:  #119 (line in Coconut source)
                    n = _coconut_match_set_name_n  #119 (line in Coconut source)

                    try:  #119 (line in Coconut source)
                        _coconut_tre_check_0 = _reduced is _coconut_recursive_func_1  #119 (line in Coconut source)
                    except _coconut.NameError:  #119 (line in Coconut source)
                        _coconut_tre_check_0 = False  #119 (line in Coconut source)
                    if _coconut_tre_check_0:  #119 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x**(m * n))  #119 (line in Coconut source)
                        continue  #119 (line in Coconut source)
                    else:  #119 (line in Coconut source)
                        return _coconut_tail_call_of(_reduced)(x**(m * n))  #119 (line in Coconut source)


            if not _coconut_match_check_3:  #120 (line in Coconut source)
                if not TYPE_CHECKING:  #120 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Power)) if _coconut_match_args_len == 1 else False  #120 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #120 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[0]  #120 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, Power):  #120 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Power and _coconut.len(_coconut_match_temp_49) == 2 else _coconut_match_data_fields(_coconut_match_temp_49, Power, 'Power', 2)  #120 (line in Coconut source)
                            if (_coconut_match_temp_50 is not None) and (_coconut_match_temp_50[1] == 0):  #120 (line in Coconut source)
                                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                                    _coconut_match_check_3 = True  #120 (line in Coconut source)
                    if _coconut_match_check_3:  #120 (line in Coconut source)

                        return One()  #120 (line in Coconut source)

            if not _coconut_match_check_3:  #121 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #121 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_args[0]  #121 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_51, Power):  #121 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Power and _coconut.len(_coconut_match_temp_51) == 2 else _coconut_match_data_fields(_coconut_match_temp_51, Power, 'Power', 2)  #121 (line in Coconut source)
                            if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_52[1] == 1):  #121 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_52[0]  #121 (line in Coconut source)
                                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                    _coconut_match_check_3 = True  #121 (line in Coconut source)
                    if _coconut_match_check_3:  #121 (line in Coconut source)
                        x = _coconut_match_set_name_x  #121 (line in Coconut source)

                        try:  #121 (line in Coconut source)
                            _coconut_tre_check_0 = _reduced is _coconut_recursive_func_1  #121 (line in Coconut source)
                        except _coconut.NameError:  #121 (line in Coconut source)
                            _coconut_tre_check_0 = False  #121 (line in Coconut source)
                        if _coconut_tre_check_0:  #121 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x)  #121 (line in Coconut source)
                            continue  #121 (line in Coconut source)
                        else:  #121 (line in Coconut source)
                            return _coconut_tail_call_of(_reduced)(x)  #121 (line in Coconut source)


            if not _coconut_match_check_3:  #122 (line in Coconut source)
                if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0]  #122 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, Grouped):  #122 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Grouped and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, Grouped, 'Grouped', 1)  #122 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #122 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_54[0]  #122 (line in Coconut source)
                            if not _coconut_match_kwargs:  #122 (line in Coconut source)
                                _coconut_match_check_3 = True  #122 (line in Coconut source)
                if _coconut_match_check_3:  #122 (line in Coconut source)
                    x = _coconut_match_set_name_x  #122 (line in Coconut source)

                    return x  #122 (line in Coconut source)

            if not _coconut_match_check_3:  #123 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #123 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_55  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_3 = True  #123 (line in Coconut source)
                if _coconut_match_check_3:  #123 (line in Coconut source)
                    x = _coconut_match_set_name_x  #123 (line in Coconut source)

                    return x  #123 (line in Coconut source)



            if _coconut_match_check_3 is False:  #115 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _reduced:', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)
            return None  #115 (line in Coconut source)

    _coconut_recursive_func_1 = _reduced  #115 (line in Coconut source)



if TYPE_CHECKING:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    def strengthen(name: UnitName) -> Maybe[UnitName]:  #126 (line in Coconut source)
        """
    strengthen :: UnitName m -> Maybe (UnitName Metric)
    -- the name, if it can have a prefix
    """  #126 (line in Coconut source)

        if _coconut.isinstance(name, MetricAtomic):  #132 (line in Coconut source)
            _coconut_case_name_0 = name  #132 (line in Coconut source)
            return Just(_coconut_case_name_0)  #132 (line in Coconut source)
        return nothing  #133 (line in Coconut source)


else:  #126 (line in Coconut source)
    @_coconut_tco  #126 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'UnitName', "return": 'Maybe[UnitName]'})  #130 (line in Coconut source)
    def strengthen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
        """
    strengthen :: UnitName m -> Maybe (UnitName Metric)
    -- the name, if it can have a prefix
    """  #126 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #126 (line in Coconut source)
        if not _coconut_match_check_4:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, MetricAtomic):  #132 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_56  #132 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is MetricAtomic and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, MetricAtomic, 'MetricAtomic', 1)  #132 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_4 = True  #132 (line in Coconut source)
            if _coconut_match_check_4:  #132 (line in Coconut source)
                name = _coconut_match_set_name_name  #132 (line in Coconut source)

                return _coconut_tail_call_of(Just)(name)  #132 (line in Coconut source)

        if not _coconut_match_check_4:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_4 = True  #133 (line in Coconut source)
            if _coconut_match_check_4:  #133 (line in Coconut source)

                return nothing  #133 (line in Coconut source)



        if _coconut_match_check_4 is False:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def strengthen:', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def interchangeName(x: T.Any) -> InterchangeName:  #136 (line in Coconut source)
        """
    interchangeName :: HasInterchangeName a => a -> InterchangeName
    """  #136 (line in Coconut source)

        if _coconut.isinstance(x, InterchangeName):  #141 (line in Coconut source)
            _coconut_case_x_14 = x  #141 (line in Coconut source)
            return _coconut_case_x_14  #141 (line in Coconut source)
        if _coconut.isinstance(x, NameAtom):  #142 (line in Coconut source)
            _coconut_case_x_15 = x  #142 (line in Coconut source)
            return _coconut_case_x_15.interchangeName  #142 (line in Coconut source)
        if _coconut.isinstance(x, Prefix):  #143 (line in Coconut source)
            _coconut_case_x_16 = x  #143 (line in Coconut source)
            return interchangeName(_coconut_case_x_16.prefixName)  #143 (line in Coconut source)
        if _coconut.isinstance(x, One):  #144 (line in Coconut source)
            return InterchangeName("1", UCUM(), True)  #144 (line in Coconut source)
        if (_coconut.isinstance(x, MetricAtomic) or _coconut.isinstance(x, Atomic)):  #145 (line in Coconut source)
            a = _coconut_sentinel  #145 (line in Coconut source)
            return a.interchangeName  #145 (line in Coconut source)
        if _coconut.isinstance(x, Prefixed):  #146 (line in Coconut source)
            p = x.prefix  #146 (line in Coconut source)
            _coconut_case_n_2 = x.name  #146 (line in Coconut source)
            return _joined("", p, _coconut_case_n_2)  #146 (line in Coconut source)
        if _coconut.isinstance(x, Product):  #147 (line in Coconut source)
            _coconut_case_x_17 = x.first  #147 (line in Coconut source)
            _coconut_case_y_4 = x.second  #147 (line in Coconut source)
            return _joined(".", _coconut_case_x_17, _coconut_case_y_4)  #147 (line in Coconut source)
        if _coconut.isinstance(x, Quotient):  #148 (line in Coconut source)
            _coconut_case_x_18 = x.first  #148 (line in Coconut source)
            _coconut_case_y_5 = x.second  #148 (line in Coconut source)
            return _joined("/", _coconut_case_x_18, _coconut_case_y_5)  #148 (line in Coconut source)
        if _coconut.isinstance(x, Power):  #149 (line in Coconut source)
            _coconut_case_x_19 = x.name  #149 (line in Coconut source)
            _coconut_case_n_3 = x.power  #149 (line in Coconut source)
            _coconut_case_inner_0 = interchangeName(_coconut_case_x_19)  #150 (line in Coconut source)
            return InterchangeName(f"{_coconut_case_inner_0.name}{_coconut_case_n_3}", _coconut_case_inner_0.authority, False)  #151 (line in Coconut source)
        if _coconut.isinstance(x, Grouped):  #152 (line in Coconut source)
            _coconut_case_x_20 = x.name  #152 (line in Coconut source)
            _coconut_case_inner_1 = interchangeName(_coconut_case_x_20)  #153 (line in Coconut source)
            return InterchangeName(f"({_coconut_case_inner_1.name})", _coconut_case_inner_1.authority, False)  #154 (line in Coconut source)
        unit = x  #155 (line in Coconut source)
        return interchangeName(unit.name)  #155 (line in Coconut source)


else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'InterchangeName'})  #139 (line in Coconut source)
    def interchangeName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)
        """
    interchangeName :: HasInterchangeName a => a -> InterchangeName
    """  #136 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #136 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #136 (line in Coconut source)
        while True:  #136 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #136 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
            if not _coconut_match_check_5:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #141 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, InterchangeName):  #141 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_58  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_5 = True  #141 (line in Coconut source)
                if _coconut_match_check_5:  #141 (line in Coconut source)
                    x = _coconut_match_set_name_x  #141 (line in Coconut source)

                    return x  #141 (line in Coconut source)

            if not _coconut_match_check_5:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #142 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, NameAtom):  #142 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_59  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_5 = True  #142 (line in Coconut source)
                if _coconut_match_check_5:  #142 (line in Coconut source)
                    x = _coconut_match_set_name_x  #142 (line in Coconut source)

                    return x.interchangeName  #142 (line in Coconut source)

            if not _coconut_match_check_5:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, Prefix):  #143 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_60  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_5 = True  #143 (line in Coconut source)
                if _coconut_match_check_5:  #143 (line in Coconut source)
                    x = _coconut_match_set_name_x  #143 (line in Coconut source)

                    try:  #143 (line in Coconut source)
                        _coconut_tre_check_0 = interchangeName is _coconut_recursive_func_2  #143 (line in Coconut source)
                    except _coconut.NameError:  #143 (line in Coconut source)
                        _coconut_tre_check_0 = False  #143 (line in Coconut source)
                    if _coconut_tre_check_0:  #143 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(x.prefixName)  #143 (line in Coconut source)
                        continue  #143 (line in Coconut source)
                    else:  #143 (line in Coconut source)
                        return _coconut_tail_call_of(interchangeName)(x.prefixName)  #143 (line in Coconut source)


            if not _coconut_match_check_5:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
                if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #144 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, One):  #144 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is One and _coconut.len(_coconut_match_temp_61) == 0 else _coconut_match_data_fields(_coconut_match_temp_61, One, 'One', 0)  #144 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #144 (line in Coconut source)
                            if not _coconut_match_kwargs:  #144 (line in Coconut source)
                                _coconut_match_check_5 = True  #144 (line in Coconut source)
                if _coconut_match_check_5:  #144 (line in Coconut source)

                    return InterchangeName("1", UCUM(), True)  #144 (line in Coconut source)

            if not _coconut_match_check_5:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
                if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_5 = True  #145 (line in Coconut source)
                if _coconut_match_check_5:  #145 (line in Coconut source)
                    _coconut_match_check_5 = False  #145 (line in Coconut source)
                    if not _coconut_match_check_5:  #145 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_63, MetricAtomic):  #145 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is MetricAtomic and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, MetricAtomic, 'MetricAtomic', 1)  #145 (line in Coconut source)
                            if _coconut_match_temp_64 is not None:  #145 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_64[0]  #145 (line in Coconut source)
                                _coconut_match_check_5 = True  #145 (line in Coconut source)
                        if _coconut_match_check_5:  #145 (line in Coconut source)
                            a = _coconut_match_set_name_a  #145 (line in Coconut source)

                    if not _coconut_match_check_5:  #145 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_63  #145 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_65, Atomic):  #145 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is Atomic and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, Atomic, 'Atomic', 1)  #145 (line in Coconut source)
                            if _coconut_match_temp_66 is not None:  #145 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_66[0]  #145 (line in Coconut source)
                                _coconut_match_check_5 = True  #145 (line in Coconut source)
                        if _coconut_match_check_5:  #145 (line in Coconut source)
                            a = _coconut_match_set_name_a  #145 (line in Coconut source)


                if _coconut_match_check_5:  #145 (line in Coconut source)

                    return a.interchangeName  #145 (line in Coconut source)

            if not _coconut_match_check_5:  #146 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
                if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #146 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, Prefixed):  #146 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is Prefixed and _coconut.len(_coconut_match_temp_67) == 2 else _coconut_match_data_fields(_coconut_match_temp_67, Prefixed, 'Prefixed', 2)  #146 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #146 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_68[0]  #146 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_68[1]  #146 (line in Coconut source)
                            if not _coconut_match_kwargs:  #146 (line in Coconut source)
                                _coconut_match_check_5 = True  #146 (line in Coconut source)
                if _coconut_match_check_5:  #146 (line in Coconut source)
                    p = _coconut_match_set_name_p  #146 (line in Coconut source)
                    n = _coconut_match_set_name_n  #146 (line in Coconut source)

                    return _coconut_tail_call_of(_joined)("", p, n)  #146 (line in Coconut source)

            if not _coconut_match_check_5:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
                if _coconut_match_args_len == 1:  #147 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #147 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, Product):  #147 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_temp_69 if _coconut_type(_coconut_match_temp_69) is Product and _coconut.len(_coconut_match_temp_69) == 2 else _coconut_match_data_fields(_coconut_match_temp_69, Product, 'Product', 2)  #147 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #147 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_70[0]  #147 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_70[1]  #147 (line in Coconut source)
                            if not _coconut_match_kwargs:  #147 (line in Coconut source)
                                _coconut_match_check_5 = True  #147 (line in Coconut source)
                if _coconut_match_check_5:  #147 (line in Coconut source)
                    x = _coconut_match_set_name_x  #147 (line in Coconut source)
                    y = _coconut_match_set_name_y  #147 (line in Coconut source)

                    return _coconut_tail_call_of(_joined)(".", x, y)  #147 (line in Coconut source)

            if not _coconut_match_check_5:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
                if _coconut_match_args_len == 1:  #148 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[0]  #148 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Quotient):  #148 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Quotient and _coconut.len(_coconut_match_temp_71) == 2 else _coconut_match_data_fields(_coconut_match_temp_71, Quotient, 'Quotient', 2)  #148 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #148 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_72[0]  #148 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_72[1]  #148 (line in Coconut source)
                            if not _coconut_match_kwargs:  #148 (line in Coconut source)
                                _coconut_match_check_5 = True  #148 (line in Coconut source)
                if _coconut_match_check_5:  #148 (line in Coconut source)
                    x = _coconut_match_set_name_x  #148 (line in Coconut source)
                    y = _coconut_match_set_name_y  #148 (line in Coconut source)

                    return _coconut_tail_call_of(_joined)("/", x, y)  #148 (line in Coconut source)

            if not _coconut_match_check_5:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
                if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[0]  #149 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Power):  #149 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Power and _coconut.len(_coconut_match_temp_73) == 2 else _coconut_match_data_fields(_coconut_match_temp_73, Power, 'Power', 2)  #149 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #149 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_74[0]  #149 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_74[1]  #149 (line in Coconut source)
                            if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                _coconut_match_check_5 = True  #149 (line in Coconut source)
                if _coconut_match_check_5:  #149 (line in Coconut source)
                    x = _coconut_match_set_name_x  #149 (line in Coconut source)
                    n = _coconut_match_set_name_n  #149 (line in Coconut source)

                    inner = interchangeName(x)  #150 (line in Coconut source)
                    return InterchangeName(f"{inner.name}{n}", inner.authority, False)  #151 (line in Coconut source)

            if not _coconut_match_check_5:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
                if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[0]  #152 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_75, Grouped):  #152 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is Grouped and _coconut.len(_coconut_match_temp_75) == 1 else _coconut_match_data_fields(_coconut_match_temp_75, Grouped, 'Grouped', 1)  #152 (line in Coconut source)
                        if _coconut_match_temp_76 is not None:  #152 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_76[0]  #152 (line in Coconut source)
                            if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                _coconut_match_check_5 = True  #152 (line in Coconut source)
                if _coconut_match_check_5:  #152 (line in Coconut source)
                    x = _coconut_match_set_name_x  #152 (line in Coconut source)

                    inner = interchangeName(x)  #153 (line in Coconut source)
                    return InterchangeName(f"({inner.name})", inner.authority, False)  #154 (line in Coconut source)

            if not _coconut_match_check_5:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("unit" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("unit")  #155 (line in Coconut source)
                    _coconut_match_set_name_unit = _coconut_match_temp_77  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_5 = True  #155 (line in Coconut source)
                if _coconut_match_check_5:  #155 (line in Coconut source)
                    unit = _coconut_match_set_name_unit  #155 (line in Coconut source)

                    try:  #155 (line in Coconut source)
                        _coconut_tre_check_0 = interchangeName is _coconut_recursive_func_2  #155 (line in Coconut source)
                    except _coconut.NameError:  #155 (line in Coconut source)
                        _coconut_tre_check_0 = False  #155 (line in Coconut source)
                    if _coconut_tre_check_0:  #155 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(unit.name)  #155 (line in Coconut source)
                        continue  #155 (line in Coconut source)
                    else:  #155 (line in Coconut source)
                        return _coconut_tail_call_of(interchangeName)(unit.name)  #155 (line in Coconut source)




            if _coconut_match_check_5 is False:  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def interchangeName:', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)
            return None  #136 (line in Coconut source)

    _coconut_recursive_func_2 = interchangeName  #136 (line in Coconut source)



def _joined(between: str, x: T.Any, y: T.Any) -> InterchangeName:  #158 (line in Coconut source)
    first, second = interchangeName(x), interchangeName(y)  #159 (line in Coconut source)
    authority = max(first.authority, second.authority)  # type: ignore[type-var]  #160 (line in Coconut source)
    return InterchangeName(first.name + between + second.name, authority, False)  #161 (line in Coconut source)


# Making names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #158 (line in Coconut source)


def ucumMetric(i: str, abbreviation: str, name: str) -> UnitName:  #167 (line in Coconut source)
    """
    ucumMetric :: String -> String -> String -> UnitName Metric
    -- the name of a unit that can have prefixes, from its name in the UCUM
    """  #171 (line in Coconut source)
    return MetricAtomic(NameAtom(InterchangeName(i, UCUM(), True), abbreviation, name))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ucumMetric)  #167 (line in Coconut source)


def ucum(i: str, abbreviation: str, name: str) -> UnitName:  #175 (line in Coconut source)
    """
    ucum :: String -> String -> String -> UnitName NonMetric
    """  #178 (line in Coconut source)
    return Atomic(NameAtom(InterchangeName(i, UCUM(), True), abbreviation, name))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ucum)  #175 (line in Coconut source)


def dimensionalAtom(i: str, abbreviation: str, name: str) -> UnitName:  #182 (line in Coconut source)
    """
    dimensionalAtom :: String -> String -> String -> UnitName NonMetric
    """  #185 (line in Coconut source)
    return Atomic(NameAtom(InterchangeName(i, DimensionalLibrary(), True), abbreviation, name))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimensionalAtom)  #182 (line in Coconut source)


def atom(i: str, abbreviation: str, name: str) -> UnitName:  #189 (line in Coconut source)
    """
    atom :: String -> String -> String -> UnitName NonMetric
    -- the name of a unit of your own: for other programs, abbreviated, and in full
    """  #193 (line in Coconut source)
    return Atomic(NameAtom(InterchangeName(i, Custom(), True), abbreviation, name))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atom)  #189 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def prefix(i: str, abbreviation: str, name: str, factor: T.Any) -> Prefix:  #197 (line in Coconut source)
    """
    prefix :: String -> String -> String -> Rational -> Prefix
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(Prefix)(  #201 (line in Coconut source)
        NameAtom(InterchangeName(i, UCUM(), True), abbreviation, name), fromJust(toExactRational(asExactPi(factor))))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefix)  #197 (line in Coconut source)


def applyPrefix(p: Prefix, name: UnitName) -> UnitName:  #206 (line in Coconut source)
    """
    applyPrefix :: Prefix -> UnitName Metric -> UnitName NonMetric
    """  #209 (line in Coconut source)
    if not (isinstance)(name, MetricAtomic):  #210 (line in Coconut source)
        raise TypeError(f"{_shown(name)} can't have a prefix, such as {p.prefixName.name_en}")  #211 (line in Coconut source)
    return Prefixed(p.prefixName, name)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyPrefix)  #206 (line in Coconut source)


def product(names: _coconut.typing.Iterable[UnitName]) -> UnitName:  #215 (line in Coconut source)
    """
    product :: Foldable f => f (UnitName NonMetric) -> UnitName NonMetric
    """  #218 (line in Coconut source)
    _coconut_case_match_to_0 = [*names,]  #219 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #220 (line in Coconut source)
    if TYPE_CHECKING:  #220 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #220 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #220 (line in Coconut source)
        _coconut_case_match_check_0 = True  #220 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #220 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = One()\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #220 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #220 (line in Coconut source)
        return One()  #220 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #221 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_sentinel  #221 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_sentinel  #221 (line in Coconut source)
            last = _coconut_sentinel  #221 (line in Coconut source)
            before = _coconut_sentinel  #221 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #221 (line in Coconut source)
            _coconut_match_temp_78 = _coconut.list(_coconut_case_match_to_0)  #221 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_78) >= 1:  #221 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_match_temp_78[-1]  #221 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_temp_78[:-1]  #221 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_79  #221 (line in Coconut source)
                _coconut_case_match_check_0 = True  #221 (line in Coconut source)
        if _coconut_case_match_check_0:  #221 (line in Coconut source)
            last = _coconut_match_set_name_last  #221 (line in Coconut source)
            before = _coconut_match_set_name_before  #221 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #221 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [*before, last] = reduce((y, x) => x * y, reversed(before), last)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #221 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #221 (line in Coconut source)
            return reduce(lambda y, x: x * y, reversed(before), last)  #221 (line in Coconut source)


    raise _coconut_MatchError('match [*names]:', _coconut_case_match_to_0)  #219 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #215 (line in Coconut source)


nOne: UnitName = One()  #224 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #224 (line in Coconut source)
nMeter: UnitName = ucumMetric("m", "m", "metre")  #225 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #225 (line in Coconut source)
nGram: UnitName = ucumMetric("g", "g", "gram")  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)
nSecond: UnitName = ucumMetric("s", "s", "second")  #227 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #227 (line in Coconut source)
nAmpere: UnitName = ucumMetric("A", "A", "Ampere")  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)
nKelvin: UnitName = ucumMetric("K", "K", "Kelvin")  #229 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #229 (line in Coconut source)
nMole: UnitName = ucumMetric("mol", "mol", "mole")  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)
nCandela: UnitName = ucumMetric("cd", "cd", "candela")  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)

# SI prefixes, from the smallest:
siPrefixes: _coconut.typing.Sequence[Prefix] = [  #234 (line in Coconut source)
    prefix("q", "q", "quecto", 1e-30),  #235 (line in Coconut source)
    prefix("r", "r", "ronto", 1e-27),  #236 (line in Coconut source)
    prefix("y", "y", "yocto", 1e-24),  #237 (line in Coconut source)
    prefix("z", "z", "zepto", 1e-21),  #238 (line in Coconut source)
    prefix("a", "a", "atto", 1e-18),  #239 (line in Coconut source)
    prefix("f", "f", "femto", 1e-15),  #240 (line in Coconut source)
    prefix("p", "p", "pico", 1e-12),  #241 (line in Coconut source)
    prefix("n", "n", "nano", 1e-9),  #242 (line in Coconut source)
    prefix("u", "μ", "micro", 1e-6),  #243 (line in Coconut source)
    prefix("m", "m", "milli", 1e-3),  #244 (line in Coconut source)
    prefix("c", "c", "centi", 1e-2),  #245 (line in Coconut source)
    prefix("d", "d", "deci", 1e-1),  #246 (line in Coconut source)
    prefix("da", "da", "deca", 1e1),  #247 (line in Coconut source)
    prefix("h", "h", "hecto", 1e2),  #248 (line in Coconut source)
    prefix("k", "k", "kilo", 1e3),  #249 (line in Coconut source)
    prefix("M", "M", "mega", 1e6),  #250 (line in Coconut source)
    prefix("G", "G", "giga", 1e9),  #251 (line in Coconut source)
    prefix("T", "T", "tera", 1e12),  #252 (line in Coconut source)
    prefix("P", "P", "peta", 1e15),  #253 (line in Coconut source)
    prefix("E", "E", "exa", 1e18),  #254 (line in Coconut source)
    prefix("Z", "Z", "zetta", 1e21),  #255 (line in Coconut source)
    prefix("Y", "Y", "yotta", 1e24),  #256 (line in Coconut source)
    prefix("R", "R", "ronna", 1e27),  #257 (line in Coconut source)
    prefix("Q", "Q", "quetta", 1e30)]  #258 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)

nKilogram: UnitName = applyPrefix(prefix("k", "k", "kilo", 1000), nGram)  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)
baseUnitNames: _coconut.typing.Sequence[UnitName] = [nMeter, nKilogram, nSecond, nAmpere, nKelvin, nMole, nCandela]  #262 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #262 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def baseUnitName(dim: Dim) -> UnitName:  #265 (line in Coconut source)
    """
    baseUnitName :: Dimension' -> UnitName NonMetric
    -- of the SI's unit for this dimension
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(reduce_)(product(map((_coconut.operator.pow), baseUnitNames, dim)))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(baseUnitName)  #265 (line in Coconut source)


__all__ = [  #273 (line in Coconut source)
    "InterchangeNameAuthority",  #274 (line in Coconut source)
    "UCUM",  #275 (line in Coconut source)
    "DimensionalLibrary",  #276 (line in Coconut source)
    "Custom",  #277 (line in Coconut source)
    "InterchangeName",  #278 (line in Coconut source)
    "NameAtom",  #279 (line in Coconut source)
    "Prefix",  #280 (line in Coconut source)
    "UnitName",  #281 (line in Coconut source)
    "One",  #282 (line in Coconut source)
    "MetricAtomic",  #283 (line in Coconut source)
    "Atomic",  #284 (line in Coconut source)
    "Prefixed",  #285 (line in Coconut source)
    "Product",  #286 (line in Coconut source)
    "Quotient",  #287 (line in Coconut source)
    "Power",  #288 (line in Coconut source)
    "Grouped",  #289 (line in Coconut source)
    "isAtomic",  #290 (line in Coconut source)
    "asAtomic",  #291 (line in Coconut source)
    "reduce_",  #292 (line in Coconut source)
    "strengthen",  #293 (line in Coconut source)
    "interchangeName",  #294 (line in Coconut source)
    "ucumMetric",  #295 (line in Coconut source)
    "ucum",  #296 (line in Coconut source)
    "dimensionalAtom",  #297 (line in Coconut source)
    "atom",  #298 (line in Coconut source)
    "prefix",  #299 (line in Coconut source)
    "applyPrefix",  #300 (line in Coconut source)
    "product",  #301 (line in Coconut source)
    "nOne",  #302 (line in Coconut source)
    "nMeter",  #303 (line in Coconut source)
    "nGram",  #304 (line in Coconut source)
    "nSecond",  #305 (line in Coconut source)
    "nAmpere",  #306 (line in Coconut source)
    "nKelvin",  #307 (line in Coconut source)
    "nMole",  #308 (line in Coconut source)
    "nCandela",  #309 (line in Coconut source)
    "siPrefixes",  #310 (line in Coconut source)
    "nKilogram",  #311 (line in Coconut source)
    "baseUnitNames",  #312 (line in Coconut source)
    "baseUnitName"]  #313 (line in Coconut source)
