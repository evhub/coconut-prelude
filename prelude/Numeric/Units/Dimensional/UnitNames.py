#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4ea8bed

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
        return (f"{self.name} (Issued by {type(self.authority).__name__})")  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'authority', 'isAtomic'))  #32 (line in Coconut source)

class NameAtom(_coconut.typing.NamedTuple("NameAtom", [("interchangeName", 'InterchangeName'), ("abbreviation_en", 'str'), ("name_en", 'str')])):  #37 (line in Coconut source)
    """
    data NameAtom (m :: NameAtomType)
    -- a unit's names: for other programs, abbreviated, and in full
    """  #41 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('interchangeName', 'abbreviation_en', 'name_en')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        interchangeName: InterchangeName  #37 (line in Coconut source)
        abbreviation_en: str  #37 (line in Coconut source)
        name_en: str  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interchangeName, abbreviation_en, name_en,) = _coconut.data_field_getters(3)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interchangeName', 'abbreviation_en', 'name_en'))  #37 (line in Coconut source)

@derive_data_methods  #44 (line in Coconut source)
class Prefix(_coconut.typing.NamedTuple("Prefix", [("prefixName", 'NameAtom'), ("scaleFactor", 'Rational')])):  #45 (line in Coconut source)
    """
    data Prefix = Prefix { prefixName :: PrefixName, scaleFactor :: Rational }
    """  #48 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('prefixName', 'scaleFactor')  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        prefixName: NameAtom  #45 (line in Coconut source)
        scaleFactor: Rational  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefixName, scaleFactor,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

    def __lt__(self, other) -> bool:  #49 (line in Coconut source)
        return self.scaleFactor < other.scaleFactor  #49 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefixName', 'scaleFactor'))  #49 (line in Coconut source)

class _coconut_union_UnitName(_coconut.union_base):  #52 (line in Coconut source)
    """
    data UnitName (m :: Metricality)
    -- only a MetricAtomic can have a prefix. They're combined with *, /, and **
    """  #56 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[One], _coconut.typing.Type[MetricAtomic], _coconut.typing.Type[Atomic], _coconut.typing.Type[Prefixed], _coconut.typing.Type[Product], _coconut.typing.Type[Quotient], _coconut.typing.Type[Power], _coconut.typing.Type[Grouped]], ...]]'  #52 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UnitName]]'  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        _coconut_union_variants = ('One', 'MetricAtomic', 'Atomic', 'Prefixed', 'Product', 'Quotient', 'Power', 'Grouped')  #52 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def __show__(self: UnitName) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #67 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(self)  #67 (line in Coconut source)


    def __mul__(self: UnitName, other: UnitName) -> UnitName:  # type: ignore[override]  # pyright: ignore[reportGeneralTypeIssues]  #69 (line in Coconut source)
        return Product(self, other)  # type: ignore[override]  #69 (line in Coconut source)


    def __truediv__(self: UnitName, other: UnitName) -> UnitName:  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
        return Quotient(  #72 (line in Coconut source)
            self if isAtomic(self) or (isinstance)(self, Product) else Grouped(self),  #73 (line in Coconut source)
            other)  #74 (line in Coconut source)


    def __pow__(self: UnitName, n: int) -> UnitName:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
        return Power(  #77 (line in Coconut source)
            self if isAtomic(self) else Grouped(self), n)  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #52 (line in Coconut source)
_coconut.class_named(_coconut_py_str('UnitName'))(_coconut_union_UnitName)  #52 (line in Coconut source)
class One(_coconut_union_UnitName, _coconut.collections.namedtuple("One", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class MetricAtomic(_coconut_union_UnitName, _coconut.typing.NamedTuple("MetricAtomic", [("atom", 'NameAtom')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('atom',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        atom: NameAtom  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (atom,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('atom',))  #58 (line in Coconut source)
class Atomic(_coconut_union_UnitName, _coconut.typing.NamedTuple("Atomic", [("atom", 'NameAtom')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('atom',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        atom: NameAtom  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (atom,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('atom',))  #59 (line in Coconut source)
class Prefixed(_coconut_union_UnitName, _coconut.typing.NamedTuple("Prefixed", [("prefix", 'NameAtom'), ("name", 'UnitName')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('prefix', 'name')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        prefix: NameAtom  #60 (line in Coconut source)
        name: UnitName  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix, name,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix', 'name'))  #60 (line in Coconut source)
class Product(_coconut_union_UnitName, _coconut.typing.NamedTuple("Product", [("first", 'UnitName'), ("second", 'UnitName')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('first', 'second')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        first: UnitName  #61 (line in Coconut source)
        second: UnitName  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #61 (line in Coconut source)
class Quotient(_coconut_union_UnitName, _coconut.typing.NamedTuple("Quotient", [("first", 'UnitName'), ("second", 'UnitName')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('first', 'second')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        first: UnitName  #62 (line in Coconut source)
        second: UnitName  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #62 (line in Coconut source)
class Power(_coconut_union_UnitName, _coconut.typing.NamedTuple("Power", [("name", 'UnitName'), ("power", 'int')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('name', 'power')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        name: UnitName  #63 (line in Coconut source)
        power: int  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, power,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'power'))  #63 (line in Coconut source)
class Grouped(_coconut_union_UnitName, _coconut.typing.NamedTuple("Grouped", [("name", 'UnitName')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('name',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        name: UnitName  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #64 (line in Coconut source)

if TYPE_CHECKING:  #52 (line in Coconut source)
    UnitName = One | MetricAtomic | Atomic | Prefixed | Product | Quotient | Power | Grouped  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union_UnitName.__union_variants__ = (One, MetricAtomic, Atomic, Prefixed, Product, Quotient, Power, Grouped)  #52 (line in Coconut source)
    _coconut_union_UnitName.__union__ = _coconut_union_UnitName  #52 (line in Coconut source)
    UnitName = _coconut_union_UnitName  #52 (line in Coconut source)

if TYPE_CHECKING:  #82 (line in Coconut source)
    def _shown(name: UnitName) -> str:  #82 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #82 (line in Coconut source)
            if _coconut.isinstance(name, One) or _coconut.isinstance(name, MetricAtomic) or _coconut.isinstance(name, Atomic) or _coconut.isinstance(name, Prefixed) or _coconut.isinstance(name, Product) or _coconut.isinstance(name, Quotient) or _coconut.isinstance(name, Power) or _coconut.isinstance(name, Grouped):  #82 (line in Coconut source)
                pass  #82 (line in Coconut source)
            else:  #82 (line in Coconut source)
                _coconut.match_must_be_total(name)  #82 (line in Coconut source)
        if _coconut.isinstance(name, One):  #84 (line in Coconut source)
            return "1"  #84 (line in Coconut source)
        if (_coconut.isinstance(name, MetricAtomic) or _coconut.isinstance(name, Atomic)):  #85 (line in Coconut source)
            a = _coconut_sentinel  #85 (line in Coconut source)
            return a.abbreviation_en  #85 (line in Coconut source)
        if _coconut.isinstance(name, Prefixed):  #86 (line in Coconut source)
            p = name.prefix  #86 (line in Coconut source)
            _coconut_case_n_0 = name.name  #86 (line in Coconut source)
            return p.abbreviation_en + _shown(_coconut_case_n_0)  #86 (line in Coconut source)
        if _coconut.isinstance(name, Product):  #87 (line in Coconut source)
            _coconut_case_x_0 = name.first  #87 (line in Coconut source)
            _coconut_case_y_0 = name.second  #87 (line in Coconut source)
            return f"{_shown(_coconut_case_x_0)}\xa0{_shown(_coconut_case_y_0)}"  #87 (line in Coconut source)
        if _coconut.isinstance(name, Quotient):  #88 (line in Coconut source)
            _coconut_case_x_1 = name.first  #88 (line in Coconut source)
            _coconut_case_y_1 = name.second  #88 (line in Coconut source)
            return f"{_shown(_coconut_case_x_1)}\xa0/\xa0{_shown(_coconut_case_y_1)}"  #88 (line in Coconut source)
        if _coconut.isinstance(name, Power):  #89 (line in Coconut source)
            _coconut_case_x_2 = name.name  #89 (line in Coconut source)
            _coconut_case_n_1 = name.power  #89 (line in Coconut source)
            return f"{_shown(_coconut_case_x_2)}^{_coconut_case_n_1}"  #89 (line in Coconut source)
        if _coconut.isinstance(name, Grouped):  #90 (line in Coconut source)
            _coconut_case_x_3 = name.name  #90 (line in Coconut source)
            return f"({_shown(_coconut_case_x_3)})"  #90 (line in Coconut source)


        raise _coconut.NotImplementedError  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'str'})  #82 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, One):  #84 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is One and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, One, 'One', 0)  #84 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)

                return "1"  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                _coconut_match_check_0 = False  #85 (line in Coconut source)
                if not _coconut_match_check_0:  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, MetricAtomic):  #85 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is MetricAtomic and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, MetricAtomic, 'MetricAtomic', 1)  #85 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #85 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_3[0]  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                    if _coconut_match_check_0:  #85 (line in Coconut source)
                        a = _coconut_match_set_name_a  #85 (line in Coconut source)

                if not _coconut_match_check_0:  #85 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2  #85 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Atomic):  #85 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Atomic and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Atomic, 'Atomic', 1)  #85 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #85 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_5[0]  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                    if _coconut_match_check_0:  #85 (line in Coconut source)
                        a = _coconut_match_set_name_a  #85 (line in Coconut source)


            if _coconut_match_check_0:  #85 (line in Coconut source)

                return a.abbreviation_en  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Prefixed):  #86 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Prefixed and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Prefixed, 'Prefixed', 2)  #86 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_7[0]  #86 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_7[1]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                p = _coconut_match_set_name_p  #86 (line in Coconut source)
                n = _coconut_match_set_name_n  #86 (line in Coconut source)

                return p.abbreviation_en + _shown(n)  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Product):  #87 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Product and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Product, 'Product', 2)  #87 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[1]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
                y = _coconut_match_set_name_y  #87 (line in Coconut source)

                return f"{_shown(x)}\xa0{_shown(y)}"  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Quotient):  #88 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Quotient and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Quotient, 'Quotient', 2)  #88 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_11[1]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                y = _coconut_match_set_name_y  #88 (line in Coconut source)

                return f"{_shown(x)}\xa0/\xa0{_shown(y)}"  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Power):  #89 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Power and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Power, 'Power', 2)  #89 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #89 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_13[1]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                x = _coconut_match_set_name_x  #89 (line in Coconut source)
                n = _coconut_match_set_name_n  #89 (line in Coconut source)

                return f"{_shown(x)}^{n}"  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Grouped):  #90 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Grouped and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Grouped, 'Grouped', 1)  #90 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)

                return f"({_shown(x)})"  #90 (line in Coconut source)



        if _coconut_match_check_0 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown:', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




def isAtomic(name: UnitName) -> bool:  #93 (line in Coconut source)
    """
    isAtomic :: UnitName m -> Bool
    """  #96 (line in Coconut source)
    return not (isinstance)(name, (Product, Quotient, Power))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAtomic)  #93 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def asAtomic(name: UnitName) -> Maybe[NameAtom]:  #100 (line in Coconut source)
        """
    asAtomic :: UnitName m -> Maybe (NameAtom (UnitAtom m))
    """  #100 (line in Coconut source)

        if (_coconut.isinstance(name, MetricAtomic) or _coconut.isinstance(name, Atomic)):  #105 (line in Coconut source)
            a = _coconut_sentinel  #105 (line in Coconut source)
            return Just(a)  #105 (line in Coconut source)
        return nothing  #106 (line in Coconut source)


else:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'Maybe[NameAtom]'})  #103 (line in Coconut source)
    def asAtomic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
        """
    asAtomic :: UnitName m -> Maybe (NameAtom (UnitAtom m))
    """  #100 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        if not _coconut_match_check_1:  #105 (line in Coconut source)
            if _coconut_match_args_len == 1:  #105 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #105 (line in Coconut source)
                if not _coconut_match_kwargs:  #105 (line in Coconut source)
                    _coconut_match_check_1 = True  #105 (line in Coconut source)
            if _coconut_match_check_1:  #105 (line in Coconut source)
                _coconut_match_check_1 = False  #105 (line in Coconut source)
                if not _coconut_match_check_1:  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, MetricAtomic):  #105 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is MetricAtomic and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, MetricAtomic, 'MetricAtomic', 1)  #105 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #105 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_17[0]  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)
                    if _coconut_match_check_1:  #105 (line in Coconut source)
                        a = _coconut_match_set_name_a  #105 (line in Coconut source)

                if not _coconut_match_check_1:  #105 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_16  #105 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Atomic):  #105 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Atomic and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Atomic, 'Atomic', 1)  #105 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #105 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_19[0]  #105 (line in Coconut source)
                            _coconut_match_check_1 = True  #105 (line in Coconut source)
                    if _coconut_match_check_1:  #105 (line in Coconut source)
                        a = _coconut_match_set_name_a  #105 (line in Coconut source)


            if _coconut_match_check_1:  #105 (line in Coconut source)

                return _coconut_tail_call_of(Just)(a)  #105 (line in Coconut source)

        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)

                return nothing  #106 (line in Coconut source)



        if _coconut_match_check_1 is False:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asAtomic:', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)




if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def reduce_(name: UnitName) -> UnitName:  #109 (line in Coconut source)
        """
    reduce :: UnitName m -> UnitName m
    -- without the parts that say nothing, such as * 1 and ^ 1
    """  #109 (line in Coconut source)

        if _coconut.isinstance(name, Product):  #115 (line in Coconut source)
            _coconut_case_x_4 = name.first  #115 (line in Coconut source)
            _coconut_case_y_2 = name.second  #115 (line in Coconut source)
            return _reduced(reduce_(_coconut_case_x_4) * reduce_(_coconut_case_y_2))  #115 (line in Coconut source)
        if _coconut.isinstance(name, Quotient):  #116 (line in Coconut source)
            _coconut_case_x_5 = name.first  #116 (line in Coconut source)
            _coconut_case_y_3 = name.second  #116 (line in Coconut source)
            return _reduced(reduce_(_coconut_case_x_5) / reduce_(_coconut_case_y_3))  #116 (line in Coconut source)
        if _coconut.isinstance(name, Power):  #117 (line in Coconut source)
            _coconut_case_x_6 = name.name  #117 (line in Coconut source)
            n = name.power  #117 (line in Coconut source)
            return _reduced(reduce_(_coconut_case_x_6)**n)  #117 (line in Coconut source)
        if _coconut.isinstance(name, Grouped):  #118 (line in Coconut source)
            _coconut_case_x_7 = name.name  #118 (line in Coconut source)
            return reduce_(_coconut_case_x_7)  #118 (line in Coconut source)
        _coconut_case_x_8 = name  #119 (line in Coconut source)
        return _coconut_case_x_8  #119 (line in Coconut source)


else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'UnitName'})  #113 (line in Coconut source)
    def reduce_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    reduce :: UnitName m -> UnitName m
    -- without the parts that say nothing, such as * 1 and ^ 1
    """  #109 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #109 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #109 (line in Coconut source)
        while True:  #109 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #109 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
            if not _coconut_match_check_2:  #115 (line in Coconut source)
                if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #115 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Product):  #115 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Product and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, Product, 'Product', 2)  #115 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #115 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_21[0]  #115 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_21[1]  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_2 = True  #115 (line in Coconut source)
                if _coconut_match_check_2:  #115 (line in Coconut source)
                    x = _coconut_match_set_name_x  #115 (line in Coconut source)
                    y = _coconut_match_set_name_y  #115 (line in Coconut source)

                    return _coconut_tail_call_of(_reduced)(reduce_(x) * reduce_(y))  #115 (line in Coconut source)

            if not _coconut_match_check_2:  #116 (line in Coconut source)
                if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Quotient):  #116 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Quotient and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, Quotient, 'Quotient', 2)  #116 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #116 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_23[0]  #116 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_23[1]  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_2 = True  #116 (line in Coconut source)
                if _coconut_match_check_2:  #116 (line in Coconut source)
                    x = _coconut_match_set_name_x  #116 (line in Coconut source)
                    y = _coconut_match_set_name_y  #116 (line in Coconut source)

                    return _coconut_tail_call_of(_reduced)(reduce_(x) / reduce_(y))  #116 (line in Coconut source)

            if not _coconut_match_check_2:  #117 (line in Coconut source)
                if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Power):  #117 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Power and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, Power, 'Power', 2)  #117 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_25[0]  #117 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_25[1]  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                _coconut_match_check_2 = True  #117 (line in Coconut source)
                if _coconut_match_check_2:  #117 (line in Coconut source)
                    x = _coconut_match_set_name_x  #117 (line in Coconut source)
                    n = _coconut_match_set_name_n  #117 (line in Coconut source)

                    return _coconut_tail_call_of(_reduced)(reduce_(x)**n)  #117 (line in Coconut source)

            if not _coconut_match_check_2:  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #118 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Grouped):  #118 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Grouped and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Grouped, 'Grouped', 1)  #118 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #118 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_27[0]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_2 = True  #118 (line in Coconut source)
                if _coconut_match_check_2:  #118 (line in Coconut source)
                    x = _coconut_match_set_name_x  #118 (line in Coconut source)

                    try:  #118 (line in Coconut source)
                        _coconut_tre_check_0 = reduce_ is _coconut_recursive_func_0  #118 (line in Coconut source)
                    except _coconut.NameError:  #118 (line in Coconut source)
                        _coconut_tre_check_0 = False  #118 (line in Coconut source)
                    if _coconut_tre_check_0:  #118 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #118 (line in Coconut source)
                        continue  #118 (line in Coconut source)
                    else:  #118 (line in Coconut source)
                        return _coconut_tail_call_of(reduce_)(x)  #118 (line in Coconut source)


            if not _coconut_match_check_2:  #119 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_2 = True  #119 (line in Coconut source)
                if _coconut_match_check_2:  #119 (line in Coconut source)
                    x = _coconut_match_set_name_x  #119 (line in Coconut source)

                    return x  #119 (line in Coconut source)



            if _coconut_match_check_2 is False:  #109 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def reduce_:', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
            return None  #109 (line in Coconut source)

    _coconut_recursive_func_0 = reduce_  #109 (line in Coconut source)



if TYPE_CHECKING:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def _reduced(name: UnitName) -> UnitName:  #122 (line in Coconut source)
        """reduce_, when the parts have been."""  #122 (line in Coconut source)

        if (_coconut.isinstance(name, Product) and _coconut.isinstance(name.first, One) or _coconut.isinstance(name, Product) and _coconut.isinstance(name.second, One) or _coconut.isinstance(name, Quotient) and _coconut.isinstance(name.second, One)) and _coconut.bool():  #125 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #125 (line in Coconut source)
            return _coconut_case_x_9  #125 (line in Coconut source)
        if _coconut.isinstance(name, Power) and (_coconut.isinstance(name.name, Power) or _coconut.isinstance(name.name, Grouped) and _coconut.isinstance(name.name.name, Power)) and _coconut.bool():  #126 (line in Coconut source)
            _coconut_case_x_10 = m = _coconut_sentinel  #126 (line in Coconut source)
            n = name.power  #126 (line in Coconut source)
            return _reduced(_coconut_case_x_10**(m * n))  #126 (line in Coconut source)
        if _coconut.isinstance(name, Power) and name.power == 0:  #127 (line in Coconut source)
            return One()  #127 (line in Coconut source)
        if _coconut.isinstance(name, Power) and name.power == 1:  #128 (line in Coconut source)
            _coconut_case_x_11 = name.name  #128 (line in Coconut source)
            return _reduced(_coconut_case_x_11)  #128 (line in Coconut source)
        if _coconut.isinstance(name, Grouped):  #129 (line in Coconut source)
            _coconut_case_x_12 = name.name  #129 (line in Coconut source)
            return _coconut_case_x_12  #129 (line in Coconut source)
        _coconut_case_x_13 = _coconut_sentinel  #130 (line in Coconut source)
        return _coconut_case_x_13  #130 (line in Coconut source)


else:  #122 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'UnitName'})  #123 (line in Coconut source)
    def _reduced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #122 (line in Coconut source)
        """reduce_, when the parts have been."""  #122 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #122 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #122 (line in Coconut source)
        while True:  #122 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #122 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #122 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #122 (line in Coconut source)
            if not _coconut_match_check_3:  #125 (line in Coconut source)
                if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_3 = True  #125 (line in Coconut source)
                if _coconut_match_check_3:  #125 (line in Coconut source)
                    _coconut_match_check_3 = False  #125 (line in Coconut source)
                    if not _coconut_match_check_3:  #125 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_29, Product):  #125 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Product and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Product, 'Product', 2)  #125 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #125 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_temp_30[0]  #125 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_30[1]  #125 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_31, One):  #125 (line in Coconut source)
                                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is One and _coconut.len(_coconut_match_temp_31) == 0 else _coconut_match_data_fields(_coconut_match_temp_31, One, 'One', 0)  #125 (line in Coconut source)
                                    if _coconut_match_temp_32 is not None:  #125 (line in Coconut source)
                                        _coconut_match_check_3 = True  #125 (line in Coconut source)
                        if _coconut_match_check_3:  #125 (line in Coconut source)
                            x = _coconut_match_set_name_x  #125 (line in Coconut source)

                    if not _coconut_match_check_3:  #125 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_29  #125 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_33, Product):  #125 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Product and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, Product, 'Product', 2)  #125 (line in Coconut source)
                            if _coconut_match_temp_34 is not None:  #125 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_34[0]  #125 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_match_temp_34[1]  #125 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_35, One):  #125 (line in Coconut source)
                                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is One and _coconut.len(_coconut_match_temp_35) == 0 else _coconut_match_data_fields(_coconut_match_temp_35, One, 'One', 0)  #125 (line in Coconut source)
                                    if _coconut_match_temp_36 is not None:  #125 (line in Coconut source)
                                        _coconut_match_check_3 = True  #125 (line in Coconut source)
                        if _coconut_match_check_3:  #125 (line in Coconut source)
                            x = _coconut_match_set_name_x  #125 (line in Coconut source)

                    if not _coconut_match_check_3:  #125 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_29  #125 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_37, Quotient):  #125 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Quotient and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, Quotient, 'Quotient', 2)  #125 (line in Coconut source)
                            if _coconut_match_temp_38 is not None:  #125 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_38[0]  #125 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_temp_38[1]  #125 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_39, One):  #125 (line in Coconut source)
                                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is One and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, One, 'One', 0)  #125 (line in Coconut source)
                                    if _coconut_match_temp_40 is not None:  #125 (line in Coconut source)
                                        _coconut_match_check_3 = True  #125 (line in Coconut source)
                        if _coconut_match_check_3:  #125 (line in Coconut source)
                            x = _coconut_match_set_name_x  #125 (line in Coconut source)


                if _coconut_match_check_3:  #125 (line in Coconut source)

                    return x  #125 (line in Coconut source)

            if not _coconut_match_check_3:  #126 (line in Coconut source)
                if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #126 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Power):  #126 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Power and _coconut.len(_coconut_match_temp_41) == 2 else _coconut_match_data_fields(_coconut_match_temp_41, Power, 'Power', 2)  #126 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #126 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_42[0]  #126 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_42[1]  #126 (line in Coconut source)
                            if not _coconut_match_kwargs:  #126 (line in Coconut source)
                                _coconut_match_check_3 = True  #126 (line in Coconut source)
                if _coconut_match_check_3:  #126 (line in Coconut source)
                    _coconut_match_check_3 = False  #126 (line in Coconut source)
                    if not _coconut_match_check_3:  #126 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_43, Power):  #126 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Power and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, Power, 'Power', 2)  #126 (line in Coconut source)
                            if _coconut_match_temp_44 is not None:  #126 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_44[0]  #126 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_44[1]  #126 (line in Coconut source)
                                _coconut_match_check_3 = True  #126 (line in Coconut source)
                        if _coconut_match_check_3:  #126 (line in Coconut source)
                            x = _coconut_match_set_name_x  #126 (line in Coconut source)
                            m = _coconut_match_set_name_m  #126 (line in Coconut source)

                    if not _coconut_match_check_3:  #126 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_43  #126 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_45, Grouped):  #126 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Grouped and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, Grouped, 'Grouped', 1)  #126 (line in Coconut source)
                            if _coconut_match_temp_46 is not None:  #126 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_temp_46[0]  #126 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_47, Power):  #126 (line in Coconut source)
                                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Power and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, Power, 'Power', 2)  #126 (line in Coconut source)
                                    if _coconut_match_temp_48 is not None:  #126 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_48[0]  #126 (line in Coconut source)
                                        _coconut_match_set_name_m = _coconut_match_temp_48[1]  #126 (line in Coconut source)
                                        _coconut_match_check_3 = True  #126 (line in Coconut source)
                        if _coconut_match_check_3:  #126 (line in Coconut source)
                            x = _coconut_match_set_name_x  #126 (line in Coconut source)
                            m = _coconut_match_set_name_m  #126 (line in Coconut source)


                if _coconut_match_check_3:  #126 (line in Coconut source)
                    n = _coconut_match_set_name_n  #126 (line in Coconut source)

                    try:  #126 (line in Coconut source)
                        _coconut_tre_check_0 = _reduced is _coconut_recursive_func_1  #126 (line in Coconut source)
                    except _coconut.NameError:  #126 (line in Coconut source)
                        _coconut_tre_check_0 = False  #126 (line in Coconut source)
                    if _coconut_tre_check_0:  #126 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x**(m * n))  #126 (line in Coconut source)
                        continue  #126 (line in Coconut source)
                    else:  #126 (line in Coconut source)
                        return _coconut_tail_call_of(_reduced)(x**(m * n))  #126 (line in Coconut source)


            if not _coconut_match_check_3:  #127 (line in Coconut source)
                if not TYPE_CHECKING:  #127 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Power)) if _coconut_match_args_len == 1 else False  #127 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #127 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[0]  #127 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, Power):  #127 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Power and _coconut.len(_coconut_match_temp_49) == 2 else _coconut_match_data_fields(_coconut_match_temp_49, Power, 'Power', 2)  #127 (line in Coconut source)
                            if (_coconut_match_temp_50 is not None) and (_coconut_match_temp_50[1] == 0):  #127 (line in Coconut source)
                                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                                    _coconut_match_check_3 = True  #127 (line in Coconut source)
                    if _coconut_match_check_3:  #127 (line in Coconut source)

                        return One()  #127 (line in Coconut source)

            if not _coconut_match_check_3:  #128 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #128 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_args[0]  #128 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_51, Power):  #128 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Power and _coconut.len(_coconut_match_temp_51) == 2 else _coconut_match_data_fields(_coconut_match_temp_51, Power, 'Power', 2)  #128 (line in Coconut source)
                            if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_52[1] == 1):  #128 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_52[0]  #128 (line in Coconut source)
                                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                                    _coconut_match_check_3 = True  #128 (line in Coconut source)
                    if _coconut_match_check_3:  #128 (line in Coconut source)
                        x = _coconut_match_set_name_x  #128 (line in Coconut source)

                        try:  #128 (line in Coconut source)
                            _coconut_tre_check_0 = _reduced is _coconut_recursive_func_1  #128 (line in Coconut source)
                        except _coconut.NameError:  #128 (line in Coconut source)
                            _coconut_tre_check_0 = False  #128 (line in Coconut source)
                        if _coconut_tre_check_0:  #128 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x)  #128 (line in Coconut source)
                            continue  #128 (line in Coconut source)
                        else:  #128 (line in Coconut source)
                            return _coconut_tail_call_of(_reduced)(x)  #128 (line in Coconut source)


            if not _coconut_match_check_3:  #129 (line in Coconut source)
                if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0]  #129 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, Grouped):  #129 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Grouped and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, Grouped, 'Grouped', 1)  #129 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #129 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_54[0]  #129 (line in Coconut source)
                            if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                _coconut_match_check_3 = True  #129 (line in Coconut source)
                if _coconut_match_check_3:  #129 (line in Coconut source)
                    x = _coconut_match_set_name_x  #129 (line in Coconut source)

                    return x  #129 (line in Coconut source)

            if not _coconut_match_check_3:  #130 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_55  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_3 = True  #130 (line in Coconut source)
                if _coconut_match_check_3:  #130 (line in Coconut source)
                    x = _coconut_match_set_name_x  #130 (line in Coconut source)

                    return x  #130 (line in Coconut source)



            if _coconut_match_check_3 is False:  #122 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _reduced:', _coconut_match_args, _coconut_match_kwargs)  #122 (line in Coconut source)
            return None  #122 (line in Coconut source)

    _coconut_recursive_func_1 = _reduced  #122 (line in Coconut source)



if TYPE_CHECKING:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def strengthen(name: UnitName) -> Maybe[UnitName]:  #133 (line in Coconut source)
        """
    strengthen :: UnitName m -> Maybe (UnitName Metric)
    -- the name, if it can have a prefix
    """  #133 (line in Coconut source)

        if _coconut.isinstance(name, MetricAtomic):  #139 (line in Coconut source)
            _coconut_case_name_0 = name  #139 (line in Coconut source)
            return Just(_coconut_case_name_0)  #139 (line in Coconut source)
        return nothing  #140 (line in Coconut source)


else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'UnitName', "return": 'Maybe[UnitName]'})  #137 (line in Coconut source)
    def strengthen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)
        """
    strengthen :: UnitName m -> Maybe (UnitName Metric)
    -- the name, if it can have a prefix
    """  #133 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #133 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #133 (line in Coconut source)
        if not _coconut_match_check_4:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, MetricAtomic):  #139 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_56  #139 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is MetricAtomic and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, MetricAtomic, 'MetricAtomic', 1)  #139 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_4 = True  #139 (line in Coconut source)
            if _coconut_match_check_4:  #139 (line in Coconut source)
                name = _coconut_match_set_name_name  #139 (line in Coconut source)

                return _coconut_tail_call_of(Just)(name)  #139 (line in Coconut source)

        if not _coconut_match_check_4:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_4 = True  #140 (line in Coconut source)
            if _coconut_match_check_4:  #140 (line in Coconut source)

                return nothing  #140 (line in Coconut source)



        if _coconut_match_check_4 is False:  #133 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def strengthen:', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)




if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def interchangeName(x: T.Any) -> InterchangeName:  #143 (line in Coconut source)
        """
    interchangeName :: HasInterchangeName a => a -> InterchangeName
    """  #143 (line in Coconut source)

        if _coconut.isinstance(x, InterchangeName):  #148 (line in Coconut source)
            _coconut_case_x_14 = x  #148 (line in Coconut source)
            return _coconut_case_x_14  #148 (line in Coconut source)
        if _coconut.isinstance(x, NameAtom):  #149 (line in Coconut source)
            _coconut_case_x_15 = x  #149 (line in Coconut source)
            return _coconut_case_x_15.interchangeName  #149 (line in Coconut source)
        if _coconut.isinstance(x, Prefix):  #150 (line in Coconut source)
            _coconut_case_x_16 = x  #150 (line in Coconut source)
            return interchangeName(_coconut_case_x_16.prefixName)  #150 (line in Coconut source)
        if _coconut.isinstance(x, One):  #151 (line in Coconut source)
            return InterchangeName("1", UCUM(), True)  #151 (line in Coconut source)
        if (_coconut.isinstance(x, MetricAtomic) or _coconut.isinstance(x, Atomic)):  #152 (line in Coconut source)
            a = _coconut_sentinel  #152 (line in Coconut source)
            return a.interchangeName  #152 (line in Coconut source)
        if _coconut.isinstance(x, Prefixed):  #153 (line in Coconut source)
            p = x.prefix  #153 (line in Coconut source)
            _coconut_case_n_2 = x.name  #153 (line in Coconut source)
            return _joined("", p, _coconut_case_n_2)  #153 (line in Coconut source)
        if _coconut.isinstance(x, Product):  #154 (line in Coconut source)
            _coconut_case_x_17 = x.first  #154 (line in Coconut source)
            _coconut_case_y_4 = x.second  #154 (line in Coconut source)
            return _joined(".", _coconut_case_x_17, _coconut_case_y_4)  #154 (line in Coconut source)
        if _coconut.isinstance(x, Quotient):  #155 (line in Coconut source)
            _coconut_case_x_18 = x.first  #155 (line in Coconut source)
            _coconut_case_y_5 = x.second  #155 (line in Coconut source)
            return _joined("/", _coconut_case_x_18, _coconut_case_y_5)  #155 (line in Coconut source)
        if _coconut.isinstance(x, Power):  #156 (line in Coconut source)
            _coconut_case_x_19 = x.name  #156 (line in Coconut source)
            _coconut_case_n_3 = x.power  #156 (line in Coconut source)
            _coconut_case_inner_0 = interchangeName(_coconut_case_x_19)  #157 (line in Coconut source)
            return InterchangeName(f"{_coconut_case_inner_0.name}{_coconut_case_n_3}", _coconut_case_inner_0.authority, False)  #158 (line in Coconut source)
        if _coconut.isinstance(x, Grouped):  #159 (line in Coconut source)
            _coconut_case_x_20 = x.name  #159 (line in Coconut source)
            _coconut_case_inner_1 = interchangeName(_coconut_case_x_20)  #160 (line in Coconut source)
            return InterchangeName(f"({_coconut_case_inner_1.name})", _coconut_case_inner_1.authority, False)  #161 (line in Coconut source)
        unit = x  #162 (line in Coconut source)
        return interchangeName(unit.name)  #162 (line in Coconut source)


else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'InterchangeName'})  #146 (line in Coconut source)
    def interchangeName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
        """
    interchangeName :: HasInterchangeName a => a -> InterchangeName
    """  #143 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #143 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #143 (line in Coconut source)
        while True:  #143 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #143 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #143 (line in Coconut source)
            if not _coconut_match_check_5:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #148 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, InterchangeName):  #148 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_58  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_5 = True  #148 (line in Coconut source)
                if _coconut_match_check_5:  #148 (line in Coconut source)
                    x = _coconut_match_set_name_x  #148 (line in Coconut source)

                    return x  #148 (line in Coconut source)

            if not _coconut_match_check_5:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, NameAtom):  #149 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_59  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_5 = True  #149 (line in Coconut source)
                if _coconut_match_check_5:  #149 (line in Coconut source)
                    x = _coconut_match_set_name_x  #149 (line in Coconut source)

                    return x.interchangeName  #149 (line in Coconut source)

            if not _coconut_match_check_5:  #150 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, Prefix):  #150 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_60  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_5 = True  #150 (line in Coconut source)
                if _coconut_match_check_5:  #150 (line in Coconut source)
                    x = _coconut_match_set_name_x  #150 (line in Coconut source)

                    try:  #150 (line in Coconut source)
                        _coconut_tre_check_0 = interchangeName is _coconut_recursive_func_2  #150 (line in Coconut source)
                    except _coconut.NameError:  #150 (line in Coconut source)
                        _coconut_tre_check_0 = False  #150 (line in Coconut source)
                    if _coconut_tre_check_0:  #150 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(x.prefixName)  #150 (line in Coconut source)
                        continue  #150 (line in Coconut source)
                    else:  #150 (line in Coconut source)
                        return _coconut_tail_call_of(interchangeName)(x.prefixName)  #150 (line in Coconut source)


            if not _coconut_match_check_5:  #151 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
                if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #151 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, One):  #151 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is One and _coconut.len(_coconut_match_temp_61) == 0 else _coconut_match_data_fields(_coconut_match_temp_61, One, 'One', 0)  #151 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #151 (line in Coconut source)
                            if not _coconut_match_kwargs:  #151 (line in Coconut source)
                                _coconut_match_check_5 = True  #151 (line in Coconut source)
                if _coconut_match_check_5:  #151 (line in Coconut source)

                    return InterchangeName("1", UCUM(), True)  #151 (line in Coconut source)

            if not _coconut_match_check_5:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
                if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_5 = True  #152 (line in Coconut source)
                if _coconut_match_check_5:  #152 (line in Coconut source)
                    _coconut_match_check_5 = False  #152 (line in Coconut source)
                    if not _coconut_match_check_5:  #152 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_63, MetricAtomic):  #152 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is MetricAtomic and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, MetricAtomic, 'MetricAtomic', 1)  #152 (line in Coconut source)
                            if _coconut_match_temp_64 is not None:  #152 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_64[0]  #152 (line in Coconut source)
                                _coconut_match_check_5 = True  #152 (line in Coconut source)
                        if _coconut_match_check_5:  #152 (line in Coconut source)
                            a = _coconut_match_set_name_a  #152 (line in Coconut source)

                    if not _coconut_match_check_5:  #152 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_63  #152 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_65, Atomic):  #152 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is Atomic and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, Atomic, 'Atomic', 1)  #152 (line in Coconut source)
                            if _coconut_match_temp_66 is not None:  #152 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_66[0]  #152 (line in Coconut source)
                                _coconut_match_check_5 = True  #152 (line in Coconut source)
                        if _coconut_match_check_5:  #152 (line in Coconut source)
                            a = _coconut_match_set_name_a  #152 (line in Coconut source)


                if _coconut_match_check_5:  #152 (line in Coconut source)

                    return a.interchangeName  #152 (line in Coconut source)

            if not _coconut_match_check_5:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
                if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #153 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, Prefixed):  #153 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is Prefixed and _coconut.len(_coconut_match_temp_67) == 2 else _coconut_match_data_fields(_coconut_match_temp_67, Prefixed, 'Prefixed', 2)  #153 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #153 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_68[0]  #153 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_68[1]  #153 (line in Coconut source)
                            if not _coconut_match_kwargs:  #153 (line in Coconut source)
                                _coconut_match_check_5 = True  #153 (line in Coconut source)
                if _coconut_match_check_5:  #153 (line in Coconut source)
                    p = _coconut_match_set_name_p  #153 (line in Coconut source)
                    n = _coconut_match_set_name_n  #153 (line in Coconut source)

                    return _coconut_tail_call_of(_joined)("", p, n)  #153 (line in Coconut source)

            if not _coconut_match_check_5:  #154 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
                if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #154 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, Product):  #154 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_temp_69 if _coconut_type(_coconut_match_temp_69) is Product and _coconut.len(_coconut_match_temp_69) == 2 else _coconut_match_data_fields(_coconut_match_temp_69, Product, 'Product', 2)  #154 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #154 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_70[0]  #154 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_70[1]  #154 (line in Coconut source)
                            if not _coconut_match_kwargs:  #154 (line in Coconut source)
                                _coconut_match_check_5 = True  #154 (line in Coconut source)
                if _coconut_match_check_5:  #154 (line in Coconut source)
                    x = _coconut_match_set_name_x  #154 (line in Coconut source)
                    y = _coconut_match_set_name_y  #154 (line in Coconut source)

                    return _coconut_tail_call_of(_joined)(".", x, y)  #154 (line in Coconut source)

            if not _coconut_match_check_5:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
                if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[0]  #155 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Quotient):  #155 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Quotient and _coconut.len(_coconut_match_temp_71) == 2 else _coconut_match_data_fields(_coconut_match_temp_71, Quotient, 'Quotient', 2)  #155 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #155 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_72[0]  #155 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_72[1]  #155 (line in Coconut source)
                            if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                _coconut_match_check_5 = True  #155 (line in Coconut source)
                if _coconut_match_check_5:  #155 (line in Coconut source)
                    x = _coconut_match_set_name_x  #155 (line in Coconut source)
                    y = _coconut_match_set_name_y  #155 (line in Coconut source)

                    return _coconut_tail_call_of(_joined)("/", x, y)  #155 (line in Coconut source)

            if not _coconut_match_check_5:  #156 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
                if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[0]  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Power):  #156 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Power and _coconut.len(_coconut_match_temp_73) == 2 else _coconut_match_data_fields(_coconut_match_temp_73, Power, 'Power', 2)  #156 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #156 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_74[0]  #156 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_74[1]  #156 (line in Coconut source)
                            if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                _coconut_match_check_5 = True  #156 (line in Coconut source)
                if _coconut_match_check_5:  #156 (line in Coconut source)
                    x = _coconut_match_set_name_x  #156 (line in Coconut source)
                    n = _coconut_match_set_name_n  #156 (line in Coconut source)

                    inner = interchangeName(x)  #157 (line in Coconut source)
                    return InterchangeName(f"{inner.name}{n}", inner.authority, False)  #158 (line in Coconut source)

            if not _coconut_match_check_5:  #159 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #159 (line in Coconut source)
                if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[0]  #159 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_75, Grouped):  #159 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is Grouped and _coconut.len(_coconut_match_temp_75) == 1 else _coconut_match_data_fields(_coconut_match_temp_75, Grouped, 'Grouped', 1)  #159 (line in Coconut source)
                        if _coconut_match_temp_76 is not None:  #159 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_76[0]  #159 (line in Coconut source)
                            if not _coconut_match_kwargs:  #159 (line in Coconut source)
                                _coconut_match_check_5 = True  #159 (line in Coconut source)
                if _coconut_match_check_5:  #159 (line in Coconut source)
                    x = _coconut_match_set_name_x  #159 (line in Coconut source)

                    inner = interchangeName(x)  #160 (line in Coconut source)
                    return InterchangeName(f"({inner.name})", inner.authority, False)  #161 (line in Coconut source)

            if not _coconut_match_check_5:  #162 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #162 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("unit" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("unit")  #162 (line in Coconut source)
                    _coconut_match_set_name_unit = _coconut_match_temp_77  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_5 = True  #162 (line in Coconut source)
                if _coconut_match_check_5:  #162 (line in Coconut source)
                    unit = _coconut_match_set_name_unit  #162 (line in Coconut source)

                    try:  #162 (line in Coconut source)
                        _coconut_tre_check_0 = interchangeName is _coconut_recursive_func_2  #162 (line in Coconut source)
                    except _coconut.NameError:  #162 (line in Coconut source)
                        _coconut_tre_check_0 = False  #162 (line in Coconut source)
                    if _coconut_tre_check_0:  #162 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(unit.name)  #162 (line in Coconut source)
                        continue  #162 (line in Coconut source)
                    else:  #162 (line in Coconut source)
                        return _coconut_tail_call_of(interchangeName)(unit.name)  #162 (line in Coconut source)




            if _coconut_match_check_5 is False:  #143 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def interchangeName:', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)
            return None  #143 (line in Coconut source)

    _coconut_recursive_func_2 = interchangeName  #143 (line in Coconut source)



def _joined(between: str, x: T.Any, y: T.Any) -> InterchangeName:  #165 (line in Coconut source)
    first, second = interchangeName(x), interchangeName(y)  #166 (line in Coconut source)
    authority = max(first.authority, second.authority)  # type: ignore[type-var]  #167 (line in Coconut source)
    return InterchangeName(first.name + between + second.name, authority, False)  #168 (line in Coconut source)


# Making names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #165 (line in Coconut source)


def ucumMetric(i: str, abbreviation: str, name: str) -> UnitName:  #174 (line in Coconut source)
    """
    ucumMetric :: String -> String -> String -> UnitName Metric
    -- the name of a unit that can have prefixes, from its name in the UCUM
    """  #178 (line in Coconut source)
    return MetricAtomic(NameAtom(InterchangeName(i, UCUM(), True), abbreviation, name))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ucumMetric)  #174 (line in Coconut source)


def ucum(i: str, abbreviation: str, name: str) -> UnitName:  #182 (line in Coconut source)
    """
    ucum :: String -> String -> String -> UnitName NonMetric
    """  #185 (line in Coconut source)
    return Atomic(NameAtom(InterchangeName(i, UCUM(), True), abbreviation, name))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ucum)  #182 (line in Coconut source)


def dimensionalAtom(i: str, abbreviation: str, name: str) -> UnitName:  #189 (line in Coconut source)
    """
    dimensionalAtom :: String -> String -> String -> UnitName NonMetric
    """  #192 (line in Coconut source)
    return Atomic(NameAtom(InterchangeName(i, DimensionalLibrary(), True), abbreviation, name))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimensionalAtom)  #189 (line in Coconut source)


def atom(i: str, abbreviation: str, name: str) -> UnitName:  #196 (line in Coconut source)
    """
    atom :: String -> String -> String -> UnitName NonMetric
    -- the name of a unit of your own: for other programs, abbreviated, and in full
    """  #200 (line in Coconut source)
    return Atomic(NameAtom(InterchangeName(i, Custom(), True), abbreviation, name))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atom)  #196 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def prefix(i: str, abbreviation: str, name: str, factor: T.Any) -> Prefix:  #204 (line in Coconut source)
    """
    prefix :: String -> String -> String -> Rational -> Prefix
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(Prefix)(  #208 (line in Coconut source)
        NameAtom(InterchangeName(i, UCUM(), True), abbreviation, name),  #209 (line in Coconut source)
        fromJust(toExactRational(asExactPi(factor))))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefix)  #204 (line in Coconut source)


def applyPrefix(p: Prefix, name: UnitName) -> UnitName:  #214 (line in Coconut source)
    """
    applyPrefix :: Prefix -> UnitName Metric -> UnitName NonMetric
    """  #217 (line in Coconut source)
    if not (isinstance)(name, MetricAtomic):  #218 (line in Coconut source)
        raise TypeError(  #219 (line in Coconut source)
            f"{_shown(name)} can't have a prefix, such as {p.prefixName.name_en}")  #220 (line in Coconut source)
    return Prefixed(p.prefixName, name)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyPrefix)  #214 (line in Coconut source)


def product(names: _coconut.typing.Iterable[UnitName]) -> UnitName:  #225 (line in Coconut source)
    """
    product :: Foldable f => f (UnitName NonMetric) -> UnitName NonMetric
    """  #228 (line in Coconut source)
    _coconut_case_match_to_0 = [*names,]  #229 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #230 (line in Coconut source)
    if TYPE_CHECKING:  #230 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #230 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #230 (line in Coconut source)
        _coconut_case_match_check_0 = True  #230 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #230 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = One()\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #230 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #230 (line in Coconut source)
        return One()  #230 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #231 (line in Coconut source)
        if TYPE_CHECKING:  #231 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #231 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_sentinel  #231 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_sentinel  #231 (line in Coconut source)
            last = _coconut_sentinel  #231 (line in Coconut source)
            before = _coconut_sentinel  #231 (line in Coconut source)
        if (not TYPE_CHECKING and (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable)):  #231 (line in Coconut source)
            _coconut_match_temp_78 = _coconut.list(_coconut_case_match_to_0)  #231 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_78) >= 1:  #231 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_match_temp_78[-1]  #231 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_temp_78[:-1]  #231 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_79  #231 (line in Coconut source)
                _coconut_case_match_check_0 = True  #231 (line in Coconut source)
        if _coconut_case_match_check_0:  #231 (line in Coconut source)
            last = _coconut_match_set_name_last  #231 (line in Coconut source)
            before = _coconut_match_set_name_before  #231 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #231 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [*before, last] = reduce((y, x) => x * y, reversed(before), last)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #231 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #231 (line in Coconut source)
            return reduce(lambda y, x: x * y, reversed(before), last)  #231 (line in Coconut source)


    raise _coconut_MatchError('match [*names]:', _coconut_case_match_to_0)  #229 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #225 (line in Coconut source)


nOne: UnitName = One()  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #234 (line in Coconut source)
nMeter: UnitName = ucumMetric("m", "m", "metre")  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)
nGram: UnitName = ucumMetric("g", "g", "gram")  #236 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #236 (line in Coconut source)
nSecond: UnitName = ucumMetric("s", "s", "second")  #237 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #237 (line in Coconut source)
nAmpere: UnitName = ucumMetric("A", "A", "Ampere")  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)
nKelvin: UnitName = ucumMetric("K", "K", "Kelvin")  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)
nMole: UnitName = ucumMetric("mol", "mol", "mole")  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)
nCandela: UnitName = ucumMetric("cd", "cd", "candela")  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)

# SI prefixes, from the smallest:
siPrefixes: _coconut.typing.Sequence[Prefix] = [  #244 (line in Coconut source)
    prefix("q", "q", "quecto", 1e-30),  #245 (line in Coconut source)
    prefix("r", "r", "ronto", 1e-27),  #246 (line in Coconut source)
    prefix("y", "y", "yocto", 1e-24),  #247 (line in Coconut source)
    prefix("z", "z", "zepto", 1e-21),  #248 (line in Coconut source)
    prefix("a", "a", "atto", 1e-18),  #249 (line in Coconut source)
    prefix("f", "f", "femto", 1e-15),  #250 (line in Coconut source)
    prefix("p", "p", "pico", 1e-12),  #251 (line in Coconut source)
    prefix("n", "n", "nano", 1e-9),  #252 (line in Coconut source)
    prefix("u", "μ", "micro", 1e-6),  #253 (line in Coconut source)
    prefix("m", "m", "milli", 1e-3),  #254 (line in Coconut source)
    prefix("c", "c", "centi", 1e-2),  #255 (line in Coconut source)
    prefix("d", "d", "deci", 1e-1),  #256 (line in Coconut source)
    prefix("da", "da", "deca", 1e1),  #257 (line in Coconut source)
    prefix("h", "h", "hecto", 1e2),  #258 (line in Coconut source)
    prefix("k", "k", "kilo", 1e3),  #259 (line in Coconut source)
    prefix("M", "M", "mega", 1e6),  #260 (line in Coconut source)
    prefix("G", "G", "giga", 1e9),  #261 (line in Coconut source)
    prefix("T", "T", "tera", 1e12),  #262 (line in Coconut source)
    prefix("P", "P", "peta", 1e15),  #263 (line in Coconut source)
    prefix("E", "E", "exa", 1e18),  #264 (line in Coconut source)
    prefix("Z", "Z", "zetta", 1e21),  #265 (line in Coconut source)
    prefix("Y", "Y", "yotta", 1e24),  #266 (line in Coconut source)
    prefix("R", "R", "ronna", 1e27),  #267 (line in Coconut source)
    prefix("Q", "Q", "quetta", 1e30)]  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #244 (line in Coconut source)

nKilogram: UnitName = applyPrefix(prefix("k", "k", "kilo", 1000), nGram)  #271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #271 (line in Coconut source)
baseUnitNames: _coconut.typing.Sequence[UnitName] = [  #272 (line in Coconut source)
    nMeter, nKilogram, nSecond, nAmpere, nKelvin, nMole, nCandela]  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #272 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def baseUnitName(dim: Dim) -> UnitName:  #277 (line in Coconut source)
    """
    baseUnitName :: Dimension' -> UnitName NonMetric
    -- of the SI's unit for this dimension
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(reduce_)(product(map((_coconut.operator.pow), baseUnitNames, dim)))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(baseUnitName)  #277 (line in Coconut source)


__all__ = [  #285 (line in Coconut source)
    "InterchangeNameAuthority",  #286 (line in Coconut source)
    "UCUM",  #287 (line in Coconut source)
    "DimensionalLibrary",  #288 (line in Coconut source)
    "Custom",  #289 (line in Coconut source)
    "InterchangeName",  #290 (line in Coconut source)
    "NameAtom",  #291 (line in Coconut source)
    "Prefix",  #292 (line in Coconut source)
    "UnitName",  #293 (line in Coconut source)
    "One",  #294 (line in Coconut source)
    "MetricAtomic",  #295 (line in Coconut source)
    "Atomic",  #296 (line in Coconut source)
    "Prefixed",  #297 (line in Coconut source)
    "Product",  #298 (line in Coconut source)
    "Quotient",  #299 (line in Coconut source)
    "Power",  #300 (line in Coconut source)
    "Grouped",  #301 (line in Coconut source)
    "isAtomic",  #302 (line in Coconut source)
    "asAtomic",  #303 (line in Coconut source)
    "reduce_",  #304 (line in Coconut source)
    "strengthen",  #305 (line in Coconut source)
    "interchangeName",  #306 (line in Coconut source)
    "ucumMetric",  #307 (line in Coconut source)
    "ucum",  #308 (line in Coconut source)
    "dimensionalAtom",  #309 (line in Coconut source)
    "atom",  #310 (line in Coconut source)
    "prefix",  #311 (line in Coconut source)
    "applyPrefix",  #312 (line in Coconut source)
    "product",  #313 (line in Coconut source)
    "nOne",  #314 (line in Coconut source)
    "nMeter",  #315 (line in Coconut source)
    "nGram",  #316 (line in Coconut source)
    "nSecond",  #317 (line in Coconut source)
    "nAmpere",  #318 (line in Coconut source)
    "nKelvin",  #319 (line in Coconut source)
    "nMole",  #320 (line in Coconut source)
    "nCandela",  #321 (line in Coconut source)
    "siPrefixes",  #322 (line in Coconut source)
    "nKilogram",  #323 (line in Coconut source)
    "baseUnitNames",  #324 (line in Coconut source)
    "baseUnitName"]  #325 (line in Coconut source)
