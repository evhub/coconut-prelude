#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x976d1d64

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)



if TYPE_CHECKING:  #18 (line in Coconut source)
    InterchangeNameAuthority: _coconut.typing.TypeAlias = UCUM | DimensionalLibrary | Custom  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_InterchangeNameAuthority.__union_variants__ = (UCUM, DimensionalLibrary, Custom)  #18 (line in Coconut source)
    _coconut_union_InterchangeNameAuthority.__union__ = _coconut_union_InterchangeNameAuthority  #18 (line in Coconut source)
    InterchangeNameAuthority = _coconut_union_InterchangeNameAuthority  #18 (line in Coconut source)

class InterchangeName(_coconut.NamedTuple("InterchangeName", [("name", 'str'), ("authority", 'InterchangeNameAuthority'), ("isAtomic", 'bool')])):  #28 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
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

    def __show__(self) -> str:  #33 (line in Coconut source)
        return (f"{self.name} (Issued by {type(self.authority).__name__})")  #34 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'authority', 'isAtomic'))  #33 (line in Coconut source)

class NameAtom(_coconut.NamedTuple("NameAtom", [("interchangeName", 'InterchangeName'), ("abbreviation_en", 'str'), ("name_en", 'str')])):  #38 (line in Coconut source)
    """
    data NameAtom (m :: NameAtomType)
    -- a unit's names: for other programs, abbreviated, and in full
    """  #42 (line in Coconut source)


    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('interchangeName', 'abbreviation_en', 'name_en')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        interchangeName: InterchangeName  #38 (line in Coconut source)
        abbreviation_en: str  #38 (line in Coconut source)
        name_en: str  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interchangeName, abbreviation_en, name_en,) = _coconut.data_field_getters(3)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interchangeName', 'abbreviation_en', 'name_en'))  #38 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    class _coconut_data_fields_Prefix(_coconut.data_own.lt, _coconut.NamedTuple("Prefix", [("prefixName", 'NameAtom'), ("scaleFactor", 'Rational')])):  #46 (line in Coconut source)
        pass  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_data_fields_Prefix = _coconut.NamedTuple("Prefix", [("prefixName", 'NameAtom'), ("scaleFactor", 'Rational')])  #46 (line in Coconut source)
@derive_data_methods  #45 (line in Coconut source)
class Prefix(_coconut_data_fields_Prefix):  #46 (line in Coconut source)
    """
    data Prefix = Prefix { prefixName :: PrefixName, scaleFactor :: Rational }
    """  #49 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('prefixName', 'scaleFactor')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        prefixName: NameAtom  #46 (line in Coconut source)
        scaleFactor: Rational  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefixName, scaleFactor,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

    def __lt__(self, other) -> bool:  #50 (line in Coconut source)
        return self.scaleFactor < other.scaleFactor  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefixName', 'scaleFactor'))  #50 (line in Coconut source)

class _coconut_union_UnitName(_coconut.union_base):  #53 (line in Coconut source)
    """
    data UnitName (m :: Metricality)
    -- only a MetricAtomic can have a prefix. They're combined with *, /, and **
    """  #57 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    if TYPE_CHECKING:  #53 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[One], _coconut.typing.Type[MetricAtomic], _coconut.typing.Type[Atomic], _coconut.typing.Type[Prefixed], _coconut.typing.Type[Product], _coconut.typing.Type[Quotient], _coconut.typing.Type[Power], _coconut.typing.Type[Grouped]], ...]]'  #53 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UnitName]]'  #53 (line in Coconut source)
    else:  #53 (line in Coconut source)
        _coconut_union_variants = ('One', 'MetricAtomic', 'Atomic', 'Prefixed', 'Product', 'Quotient', 'Power', 'Grouped')  #53 (line in Coconut source)

    @_coconut_tco  #68 (line in Coconut source)
    def __show__(self: UnitName) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #68 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(self)  #68 (line in Coconut source)


    def __mul__(self: UnitName, other: UnitName) -> UnitName:  # type: ignore[override]  # pyright: ignore[reportGeneralTypeIssues]  #70 (line in Coconut source)
        return Product(self, other)  # type: ignore[override]  #70 (line in Coconut source)


    def __truediv__(self: UnitName, other: UnitName) -> UnitName:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
        return Quotient(  #73 (line in Coconut source)
            self if isAtomic(self) or (_coconut.isinstance)(self, Product) else Grouped(self),  #74 (line in Coconut source)
            other)  #75 (line in Coconut source)


    def __pow__(self: UnitName, n: int) -> UnitName:  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
        return Power(  #78 (line in Coconut source)
            self if isAtomic(self) else Grouped(self), n)  #79 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_UnitName = _coconut.class_named(_coconut_py_str('UnitName'))(_coconut_union_UnitName)  #53 (line in Coconut source)
class One(_coconut_union_UnitName, _coconut.collections.namedtuple("One", ()), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ()  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

class MetricAtomic(_coconut_union_UnitName, _coconut.NamedTuple("MetricAtomic", [("atom", 'NameAtom')]), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('atom',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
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
class Atomic(_coconut_union_UnitName, _coconut.NamedTuple("Atomic", [("atom", 'NameAtom')]), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('atom',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        atom: NameAtom  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (atom,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('atom',))  #60 (line in Coconut source)
class Prefixed(_coconut_union_UnitName, _coconut.NamedTuple("Prefixed", [("prefix", 'NameAtom'), ("name", 'UnitName')]), _coconut.union_variant):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('prefix', 'name')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        prefix: NameAtom  #61 (line in Coconut source)
        name: UnitName  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (prefix, name,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('prefix', 'name'))  #61 (line in Coconut source)
class Product(_coconut_union_UnitName, _coconut.NamedTuple("Product", [("first", 'UnitName'), ("second", 'UnitName')]), _coconut.union_variant):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('first', 'second')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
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
class Quotient(_coconut_union_UnitName, _coconut.NamedTuple("Quotient", [("first", 'UnitName'), ("second", 'UnitName')]), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('first', 'second')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        first: UnitName  #63 (line in Coconut source)
        second: UnitName  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #63 (line in Coconut source)
class Power(_coconut_union_UnitName, _coconut.NamedTuple("Power", [("name", 'UnitName'), ("power", 'int')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('name', 'power')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        name: UnitName  #64 (line in Coconut source)
        power: int  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, power,) = _coconut.data_field_getters(2)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'power'))  #64 (line in Coconut source)
class Grouped(_coconut_union_UnitName, _coconut.NamedTuple("Grouped", [("name", 'UnitName')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('name',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        name: UnitName  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #65 (line in Coconut source)

if TYPE_CHECKING:  #53 (line in Coconut source)
    UnitName: _coconut.typing.TypeAlias = One | MetricAtomic | Atomic | Prefixed | Product | Quotient | Power | Grouped  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    _coconut_union_UnitName.__union_variants__ = (One, MetricAtomic, Atomic, Prefixed, Product, Quotient, Power, Grouped)  #53 (line in Coconut source)
    _coconut_union_UnitName.__union__ = _coconut_union_UnitName  #53 (line in Coconut source)
    UnitName = _coconut_union_UnitName  #53 (line in Coconut source)

if TYPE_CHECKING:  #83 (line in Coconut source)
    def _shown(name: UnitName) -> str:  #83 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #83 (line in Coconut source)
            if _coconut.isinstance(name, One) or _coconut.isinstance(name, MetricAtomic) or _coconut.isinstance(name, Atomic) or _coconut.isinstance(name, Prefixed) or _coconut.isinstance(name, Product) or _coconut.isinstance(name, Quotient) or _coconut.isinstance(name, Power) or _coconut.isinstance(name, Grouped):  #83 (line in Coconut source)
                pass  #83 (line in Coconut source)
            else:  #83 (line in Coconut source)
                _coconut.match_must_be_total(name)  #83 (line in Coconut source)
        if _coconut.isinstance(name, One):  #85 (line in Coconut source)
            return "1"  #85 (line in Coconut source)
        if (_coconut.isinstance(name, MetricAtomic) or _coconut.isinstance(name, Atomic)):  #86 (line in Coconut source)
            a = _coconut_sentinel  #86 (line in Coconut source)
            return a.abbreviation_en  #86 (line in Coconut source)
        if _coconut.isinstance(name, Prefixed):  #87 (line in Coconut source)
            p = name.prefix  #87 (line in Coconut source)
            _coconut_case_n_0 = name.name  #87 (line in Coconut source)
            return p.abbreviation_en + _shown(_coconut_case_n_0)  #87 (line in Coconut source)
        if _coconut.isinstance(name, Product):  #88 (line in Coconut source)
            _coconut_case_x_0 = name.first  #88 (line in Coconut source)
            _coconut_case_y_0 = name.second  #88 (line in Coconut source)
            return f"{_shown(_coconut_case_x_0)}\xa0{_shown(_coconut_case_y_0)}"  #88 (line in Coconut source)
        if _coconut.isinstance(name, Quotient):  #89 (line in Coconut source)
            _coconut_case_x_1 = name.first  #89 (line in Coconut source)
            _coconut_case_y_1 = name.second  #89 (line in Coconut source)
            return f"{_shown(_coconut_case_x_1)}\xa0/\xa0{_shown(_coconut_case_y_1)}"  #89 (line in Coconut source)
        if _coconut.isinstance(name, Power):  #90 (line in Coconut source)
            _coconut_case_x_2 = name.name  #90 (line in Coconut source)
            _coconut_case_n_1 = name.power  #90 (line in Coconut source)
            return f"{_shown(_coconut_case_x_2)}^{_coconut_case_n_1}"  #90 (line in Coconut source)
        if _coconut.isinstance(name, Grouped):  #91 (line in Coconut source)
            _coconut_case_x_3 = name.name  #91 (line in Coconut source)
            return f"({_shown(_coconut_case_x_3)})"  #91 (line in Coconut source)


        raise _coconut.NotImplementedError  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'str'})  #83 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, One):  #85 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is One and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, One, 'One', 0)  #85 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)

                return "1"  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                _coconut_match_check_0 = False  #86 (line in Coconut source)
                if not _coconut_match_check_0:  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, MetricAtomic):  #86 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is MetricAtomic and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, MetricAtomic, 'MetricAtomic', 1)  #86 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #86 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_3[0]  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                    if _coconut_match_check_0:  #86 (line in Coconut source)
                        a = _coconut_match_set_name_a  #86 (line in Coconut source)

                if not _coconut_match_check_0:  #86 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_2  #86 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Atomic):  #86 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Atomic and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, Atomic, 'Atomic', 1)  #86 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #86 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_5[0]  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                    if _coconut_match_check_0:  #86 (line in Coconut source)
                        a = _coconut_match_set_name_a  #86 (line in Coconut source)

            if _coconut_match_check_0:  #86 (line in Coconut source)

                return a.abbreviation_en  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Prefixed):  #87 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Prefixed and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Prefixed, 'Prefixed', 2)  #87 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_7[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_7[1]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                p = _coconut_match_set_name_p  #87 (line in Coconut source)
                n = _coconut_match_set_name_n  #87 (line in Coconut source)

                return p.abbreviation_en + _shown(n)  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Product):  #88 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Product and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, Product, 'Product', 2)  #88 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[1]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                y = _coconut_match_set_name_y  #88 (line in Coconut source)

                return f"{_shown(x)}\xa0{_shown(y)}"  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Quotient):  #89 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Quotient and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Quotient, 'Quotient', 2)  #89 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #89 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #89 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_11[1]  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_match_check_0:  #89 (line in Coconut source)
                x = _coconut_match_set_name_x  #89 (line in Coconut source)
                y = _coconut_match_set_name_y  #89 (line in Coconut source)

                return f"{_shown(x)}\xa0/\xa0{_shown(y)}"  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Power):  #90 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Power and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, Power, 'Power', 2)  #90 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #90 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #90 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_13[1]  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)
                n = _coconut_match_set_name_n  #90 (line in Coconut source)

                return f"{_shown(x)}^{n}"  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Grouped):  #91 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Grouped and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Grouped, 'Grouped', 1)  #91 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #91 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)

                return f"({_shown(x)})"  #91 (line in Coconut source)



        if _coconut_match_check_0 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




def isAtomic(name: UnitName) -> bool:  #94 (line in Coconut source)
    """
    isAtomic :: UnitName m -> Bool
    """  #97 (line in Coconut source)
    return not (_coconut.isinstance)(name, (Product, Quotient, Power))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAtomic)  #94 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    def asAtomic(name: UnitName) -> Maybe[NameAtom]:  #101 (line in Coconut source)
        """
    asAtomic :: UnitName m -> Maybe (NameAtom (UnitAtom m))
    """  #101 (line in Coconut source)

        if (_coconut.isinstance(name, MetricAtomic) or _coconut.isinstance(name, Atomic)):  #106 (line in Coconut source)
            a = _coconut_sentinel  #106 (line in Coconut source)
            return Just(a)  #106 (line in Coconut source)
        return nothing  #107 (line in Coconut source)


else:  #101 (line in Coconut source)
    @_coconut_tco  #101 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'Maybe[NameAtom]'})  #101 (line in Coconut source)
    def asAtomic(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #101 (line in Coconut source)
        """
    asAtomic :: UnitName m -> Maybe (NameAtom (UnitAtom m))
    """  #101 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #101 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #101 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #101 (line in Coconut source)
        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #106 (line in Coconut source)
                if not _coconut_match_kwargs:  #106 (line in Coconut source)
                    _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                _coconut_match_check_1 = False  #106 (line in Coconut source)
                if not _coconut_match_check_1:  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, MetricAtomic):  #106 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is MetricAtomic and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, MetricAtomic, 'MetricAtomic', 1)  #106 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #106 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_17[0]  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
                    if _coconut_match_check_1:  #106 (line in Coconut source)
                        a = _coconut_match_set_name_a  #106 (line in Coconut source)

                if not _coconut_match_check_1:  #106 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_16  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, Atomic):  #106 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Atomic and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Atomic, 'Atomic', 1)  #106 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #106 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_19[0]  #106 (line in Coconut source)
                            _coconut_match_check_1 = True  #106 (line in Coconut source)
                    if _coconut_match_check_1:  #106 (line in Coconut source)
                        a = _coconut_match_set_name_a  #106 (line in Coconut source)

            if _coconut_match_check_1:  #106 (line in Coconut source)

                return _coconut_tail_call_of(Just)(a)  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)

                return nothing  #107 (line in Coconut source)



        if _coconut_match_check_1 is False:  #101 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asAtomic', _coconut_match_args, _coconut_match_kwargs)  #101 (line in Coconut source)




if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def reduce_(name: UnitName) -> UnitName:  #110 (line in Coconut source)
        """
    reduce :: UnitName m -> UnitName m
    -- without the parts that say nothing, such as * 1 and ^ 1
    """  #110 (line in Coconut source)

        if _coconut.isinstance(name, Product):  #116 (line in Coconut source)
            _coconut_case_x_4 = name.first  #116 (line in Coconut source)
            _coconut_case_y_2 = name.second  #116 (line in Coconut source)
            return _reduced(reduce_(_coconut_case_x_4) * reduce_(_coconut_case_y_2))  #116 (line in Coconut source)
        if _coconut.isinstance(name, Quotient):  #117 (line in Coconut source)
            _coconut_case_x_5 = name.first  #117 (line in Coconut source)
            _coconut_case_y_3 = name.second  #117 (line in Coconut source)
            return _reduced(reduce_(_coconut_case_x_5) / reduce_(_coconut_case_y_3))  #117 (line in Coconut source)
        if _coconut.isinstance(name, Power):  #118 (line in Coconut source)
            _coconut_case_x_6 = name.name  #118 (line in Coconut source)
            n = name.power  #118 (line in Coconut source)
            return _reduced(reduce_(_coconut_case_x_6)**n)  #118 (line in Coconut source)
        if _coconut.isinstance(name, Grouped):  #119 (line in Coconut source)
            _coconut_case_x_7 = name.name  #119 (line in Coconut source)
            return reduce_(_coconut_case_x_7)  #119 (line in Coconut source)
        _coconut_case_x_8 = name  #120 (line in Coconut source)
        return _coconut_case_x_8  #120 (line in Coconut source)


else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'UnitName'})  #110 (line in Coconut source)
    def reduce_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)
        """
    reduce :: UnitName m -> UnitName m
    -- without the parts that say nothing, such as * 1 and ^ 1
    """  #110 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #110 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #110 (line in Coconut source)
        while True:  #110 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #110 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
            if not _coconut_match_check_2:  #116 (line in Coconut source)
                if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #116 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Product):  #116 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Product and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, Product, 'Product', 2)  #116 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #116 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_21[0]  #116 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_21[1]  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_2 = True  #116 (line in Coconut source)
                if _coconut_match_check_2:  #116 (line in Coconut source)
                    x = _coconut_match_set_name_x  #116 (line in Coconut source)
                    y = _coconut_match_set_name_y  #116 (line in Coconut source)

                    return _coconut_tail_call_of(_reduced)(reduce_(x) * reduce_(y))  #116 (line in Coconut source)

            if not _coconut_match_check_2:  #117 (line in Coconut source)
                if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Quotient):  #117 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Quotient and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, Quotient, 'Quotient', 2)  #117 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_23[0]  #117 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_23[1]  #117 (line in Coconut source)
                            if not _coconut_match_kwargs:  #117 (line in Coconut source)
                                _coconut_match_check_2 = True  #117 (line in Coconut source)
                if _coconut_match_check_2:  #117 (line in Coconut source)
                    x = _coconut_match_set_name_x  #117 (line in Coconut source)
                    y = _coconut_match_set_name_y  #117 (line in Coconut source)

                    return _coconut_tail_call_of(_reduced)(reduce_(x) / reduce_(y))  #117 (line in Coconut source)

            if not _coconut_match_check_2:  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #118 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Power):  #118 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Power and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, Power, 'Power', 2)  #118 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #118 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_25[0]  #118 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_25[1]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_2 = True  #118 (line in Coconut source)
                if _coconut_match_check_2:  #118 (line in Coconut source)
                    x = _coconut_match_set_name_x  #118 (line in Coconut source)
                    n = _coconut_match_set_name_n  #118 (line in Coconut source)

                    return _coconut_tail_call_of(_reduced)(reduce_(x)**n)  #118 (line in Coconut source)

            if not _coconut_match_check_2:  #119 (line in Coconut source)
                if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #119 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Grouped):  #119 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Grouped and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Grouped, 'Grouped', 1)  #119 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #119 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_27[0]  #119 (line in Coconut source)
                            if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                _coconut_match_check_2 = True  #119 (line in Coconut source)
                if _coconut_match_check_2:  #119 (line in Coconut source)
                    x = _coconut_match_set_name_x  #119 (line in Coconut source)

                    try:  #119 (line in Coconut source)
                        _coconut_tre_check_0 = reduce_ is _coconut_recursive_func_0  #119 (line in Coconut source)
                    except _coconut.NameError:  #119 (line in Coconut source)
                        _coconut_tre_check_0 = False  #119 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #119 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #119 (line in Coconut source)
                        continue  #119 (line in Coconut source)
                    else:  #119 (line in Coconut source)
                        return _coconut_tail_call_of(reduce_)(x)  #119 (line in Coconut source)


            if not _coconut_match_check_2:  #120 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #120 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_28  #120 (line in Coconut source)
                    if not _coconut_match_kwargs:  #120 (line in Coconut source)
                        _coconut_match_check_2 = True  #120 (line in Coconut source)
                if _coconut_match_check_2:  #120 (line in Coconut source)
                    x = _coconut_match_set_name_x  #120 (line in Coconut source)

                    return x  #120 (line in Coconut source)



            if _coconut_match_check_2 is False:  #110 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def reduce_', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)
            return None  #110 (line in Coconut source)

    _coconut_recursive_func_0 = reduce_  #110 (line in Coconut source)



if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def _reduced(name: UnitName) -> UnitName:  #123 (line in Coconut source)
        """reduce_, when the parts have been."""  #123 (line in Coconut source)

        if (_coconut.isinstance(name, Product) and _coconut.isinstance(name.first, One) or _coconut.isinstance(name, Product) and _coconut.isinstance(name.second, One) or _coconut.isinstance(name, Quotient) and _coconut.isinstance(name.second, One)) and _coconut.bool():  #126 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #126 (line in Coconut source)
            return _coconut_case_x_9  #126 (line in Coconut source)
        if _coconut.isinstance(name, Power) and (_coconut.isinstance(name.name, Power) or _coconut.isinstance(name.name, Grouped) and _coconut.isinstance(name.name.name, Power)) and _coconut.bool():  #127 (line in Coconut source)
            _coconut_case_x_10 = m = _coconut_sentinel  #127 (line in Coconut source)
            n = name.power  #127 (line in Coconut source)
            return _reduced(_coconut_case_x_10**(m * n))  #127 (line in Coconut source)
        if _coconut.isinstance(name, Power) and name.power == 0:  #128 (line in Coconut source)
            return One()  #128 (line in Coconut source)
        if _coconut.isinstance(name, Power) and name.power == 1:  #129 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #129 (line in Coconut source)
            return _reduced(_coconut_case_x_11)  #129 (line in Coconut source)
        if _coconut.isinstance(name, Grouped):  #130 (line in Coconut source)
            _coconut_case_x_12 = name.name  #130 (line in Coconut source)
            return _coconut_case_x_12  #130 (line in Coconut source)
        _coconut_case_x_13 = name  #131 (line in Coconut source)
        return _coconut_case_x_13  #131 (line in Coconut source)


else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'UnitName', "return": 'UnitName'})  #123 (line in Coconut source)
    def _reduced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """reduce_, when the parts have been."""  #123 (line in Coconut source)
        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #123 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #123 (line in Coconut source)
        while True:  #123 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #123 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
            if not _coconut_match_check_3:  #126 (line in Coconut source)
                if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_3 = True  #126 (line in Coconut source)
                if _coconut_match_check_3:  #126 (line in Coconut source)
                    _coconut_match_check_3 = False  #126 (line in Coconut source)
                    if not _coconut_match_check_3:  #126 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_29, Product):  #126 (line in Coconut source)
                            _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is Product and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, Product, 'Product', 2)  #126 (line in Coconut source)
                            if _coconut_match_temp_30 is not None:  #126 (line in Coconut source)
                                _coconut_match_temp_31 = _coconut_match_temp_30[0]  #126 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_30[1]  #126 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_31, One):  #126 (line in Coconut source)
                                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is One and _coconut.len(_coconut_match_temp_31) == 0 else _coconut_match_data_fields(_coconut_match_temp_31, One, 'One', 0)  #126 (line in Coconut source)
                                    if _coconut_match_temp_32 is not None:  #126 (line in Coconut source)
                                        _coconut_match_check_3 = True  #126 (line in Coconut source)
                        if _coconut_match_check_3:  #126 (line in Coconut source)
                            x = _coconut_match_set_name_x  #126 (line in Coconut source)

                    if not _coconut_match_check_3:  #126 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_temp_29  #126 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_33, Product):  #126 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_33 if _coconut_type(_coconut_match_temp_33) is Product and _coconut.len(_coconut_match_temp_33) == 2 else _coconut_match_data_fields(_coconut_match_temp_33, Product, 'Product', 2)  #126 (line in Coconut source)
                            if _coconut_match_temp_34 is not None:  #126 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_34[0]  #126 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_match_temp_34[1]  #126 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_35, One):  #126 (line in Coconut source)
                                    _coconut_match_temp_36 = _coconut_match_temp_35 if _coconut_type(_coconut_match_temp_35) is One and _coconut.len(_coconut_match_temp_35) == 0 else _coconut_match_data_fields(_coconut_match_temp_35, One, 'One', 0)  #126 (line in Coconut source)
                                    if _coconut_match_temp_36 is not None:  #126 (line in Coconut source)
                                        _coconut_match_check_3 = True  #126 (line in Coconut source)
                        if _coconut_match_check_3:  #126 (line in Coconut source)
                            x = _coconut_match_set_name_x  #126 (line in Coconut source)

                    if not _coconut_match_check_3:  #126 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_temp_29  #126 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_37, Quotient):  #126 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Quotient and _coconut.len(_coconut_match_temp_37) == 2 else _coconut_match_data_fields(_coconut_match_temp_37, Quotient, 'Quotient', 2)  #126 (line in Coconut source)
                            if _coconut_match_temp_38 is not None:  #126 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_38[0]  #126 (line in Coconut source)
                                _coconut_match_temp_39 = _coconut_match_temp_38[1]  #126 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_39, One):  #126 (line in Coconut source)
                                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is One and _coconut.len(_coconut_match_temp_39) == 0 else _coconut_match_data_fields(_coconut_match_temp_39, One, 'One', 0)  #126 (line in Coconut source)
                                    if _coconut_match_temp_40 is not None:  #126 (line in Coconut source)
                                        _coconut_match_check_3 = True  #126 (line in Coconut source)
                        if _coconut_match_check_3:  #126 (line in Coconut source)
                            x = _coconut_match_set_name_x  #126 (line in Coconut source)

                if _coconut_match_check_3:  #126 (line in Coconut source)

                    return x  #126 (line in Coconut source)

            if not _coconut_match_check_3:  #127 (line in Coconut source)
                if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #127 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Power):  #127 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is Power and _coconut.len(_coconut_match_temp_41) == 2 else _coconut_match_data_fields(_coconut_match_temp_41, Power, 'Power', 2)  #127 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #127 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_match_temp_42[0]  #127 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_42[1]  #127 (line in Coconut source)
                            if not _coconut_match_kwargs:  #127 (line in Coconut source)
                                _coconut_match_check_3 = True  #127 (line in Coconut source)
                if _coconut_match_check_3:  #127 (line in Coconut source)
                    _coconut_match_check_3 = False  #127 (line in Coconut source)
                    if not _coconut_match_check_3:  #127 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_43, Power):  #127 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is Power and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, Power, 'Power', 2)  #127 (line in Coconut source)
                            if _coconut_match_temp_44 is not None:  #127 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_44[0]  #127 (line in Coconut source)
                                _coconut_match_set_name_m = _coconut_match_temp_44[1]  #127 (line in Coconut source)
                                _coconut_match_check_3 = True  #127 (line in Coconut source)
                        if _coconut_match_check_3:  #127 (line in Coconut source)
                            x = _coconut_match_set_name_x  #127 (line in Coconut source)
                            m = _coconut_match_set_name_m  #127 (line in Coconut source)

                    if not _coconut_match_check_3:  #127 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_43  #127 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_45, Grouped):  #127 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is Grouped and _coconut.len(_coconut_match_temp_45) == 1 else _coconut_match_data_fields(_coconut_match_temp_45, Grouped, 'Grouped', 1)  #127 (line in Coconut source)
                            if _coconut_match_temp_46 is not None:  #127 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_temp_46[0]  #127 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_47, Power):  #127 (line in Coconut source)
                                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is Power and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, Power, 'Power', 2)  #127 (line in Coconut source)
                                    if _coconut_match_temp_48 is not None:  #127 (line in Coconut source)
                                        _coconut_match_set_name_x = _coconut_match_temp_48[0]  #127 (line in Coconut source)
                                        _coconut_match_set_name_m = _coconut_match_temp_48[1]  #127 (line in Coconut source)
                                        _coconut_match_check_3 = True  #127 (line in Coconut source)
                        if _coconut_match_check_3:  #127 (line in Coconut source)
                            x = _coconut_match_set_name_x  #127 (line in Coconut source)
                            m = _coconut_match_set_name_m  #127 (line in Coconut source)

                if _coconut_match_check_3:  #127 (line in Coconut source)
                    n = _coconut_match_set_name_n  #127 (line in Coconut source)

                    try:  #127 (line in Coconut source)
                        _coconut_tre_check_0 = _reduced is _coconut_recursive_func_1  #127 (line in Coconut source)
                    except _coconut.NameError:  #127 (line in Coconut source)
                        _coconut_tre_check_0 = False  #127 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #127 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x**(m * n))  #127 (line in Coconut source)
                        continue  #127 (line in Coconut source)
                    else:  #127 (line in Coconut source)
                        return _coconut_tail_call_of(_reduced)(x**(m * n))  #127 (line in Coconut source)


            if not _coconut_match_check_3:  #128 (line in Coconut source)
                if not TYPE_CHECKING:  #128 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Power)) if _coconut_match_args_len == 1 else False  #128 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #128 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_args[0]  #128 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_49, Power):  #128 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is Power and _coconut.len(_coconut_match_temp_49) == 2 else _coconut_match_data_fields(_coconut_match_temp_49, Power, 'Power', 2)  #128 (line in Coconut source)
                            if (_coconut_match_temp_50 is not None) and (_coconut_match_temp_50[1] == 0):  #128 (line in Coconut source)
                                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                                    _coconut_match_check_3 = True  #128 (line in Coconut source)
                    if _coconut_match_check_3:  #128 (line in Coconut source)

                        return One()  #128 (line in Coconut source)

            if not _coconut_match_check_3:  #129 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #129 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_args[0]  #129 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_51, Power):  #129 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is Power and _coconut.len(_coconut_match_temp_51) == 2 else _coconut_match_data_fields(_coconut_match_temp_51, Power, 'Power', 2)  #129 (line in Coconut source)
                            if (_coconut_match_temp_52 is not None) and (_coconut_match_temp_52[1] == 1):  #129 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_52[0]  #129 (line in Coconut source)
                                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                                    _coconut_match_check_3 = True  #129 (line in Coconut source)
                    if _coconut_match_check_3:  #129 (line in Coconut source)
                        x = _coconut_match_set_name_x  #129 (line in Coconut source)

                        try:  #129 (line in Coconut source)
                            _coconut_tre_check_0 = _reduced is _coconut_recursive_func_1  #129 (line in Coconut source)
                        except _coconut.NameError:  #129 (line in Coconut source)
                            _coconut_tre_check_0 = False  #129 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #129 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(x)  #129 (line in Coconut source)
                            continue  #129 (line in Coconut source)
                        else:  #129 (line in Coconut source)
                            return _coconut_tail_call_of(_reduced)(x)  #129 (line in Coconut source)


            if not _coconut_match_check_3:  #130 (line in Coconut source)
                if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0]  #130 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, Grouped):  #130 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is Grouped and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, Grouped, 'Grouped', 1)  #130 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #130 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_54[0]  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_3 = True  #130 (line in Coconut source)
                if _coconut_match_check_3:  #130 (line in Coconut source)
                    x = _coconut_match_set_name_x  #130 (line in Coconut source)

                    return x  #130 (line in Coconut source)

            if not _coconut_match_check_3:  #131 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_55  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_3 = True  #131 (line in Coconut source)
                if _coconut_match_check_3:  #131 (line in Coconut source)
                    x = _coconut_match_set_name_x  #131 (line in Coconut source)

                    return x  #131 (line in Coconut source)



            if _coconut_match_check_3 is False:  #123 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _reduced', _coconut_match_args, _coconut_match_kwargs)  #123 (line in Coconut source)
            return None  #123 (line in Coconut source)

    _coconut_recursive_func_1 = _reduced  #123 (line in Coconut source)



if TYPE_CHECKING:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def strengthen(name: UnitName) -> Maybe[UnitName]:  #134 (line in Coconut source)
        """
    strengthen :: UnitName m -> Maybe (UnitName Metric)
    -- the name, if it can have a prefix
    """  #134 (line in Coconut source)

        if _coconut.isinstance(name, MetricAtomic):  #140 (line in Coconut source)
            _coconut_case_name_0 = name  #140 (line in Coconut source)
            return Just(_coconut_case_name_0)  #140 (line in Coconut source)
        return nothing  #141 (line in Coconut source)


else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'UnitName', "return": 'Maybe[UnitName]'})  #134 (line in Coconut source)
    def strengthen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """
    strengthen :: UnitName m -> Maybe (UnitName Metric)
    -- the name, if it can have a prefix
    """  #134 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
        if not _coconut_match_check_4:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, MetricAtomic):  #140 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_56  #140 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is MetricAtomic and _coconut.len(_coconut_match_temp_56) == 1 else _coconut_match_data_fields(_coconut_match_temp_56, MetricAtomic, 'MetricAtomic', 1)  #140 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_4 = True  #140 (line in Coconut source)
            if _coconut_match_check_4:  #140 (line in Coconut source)
                name = _coconut_match_set_name_name  #140 (line in Coconut source)

                return _coconut_tail_call_of(Just)(name)  #140 (line in Coconut source)

        if not _coconut_match_check_4:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_4 = True  #141 (line in Coconut source)
            if _coconut_match_check_4:  #141 (line in Coconut source)

                return nothing  #141 (line in Coconut source)



        if _coconut_match_check_4 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def strengthen', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




if TYPE_CHECKING:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    def interchangeName(x: T.Any) -> InterchangeName:  #144 (line in Coconut source)
        """
    interchangeName :: HasInterchangeName a => a -> InterchangeName
    """  #144 (line in Coconut source)

        if _coconut.isinstance(x, InterchangeName):  #149 (line in Coconut source)
            _coconut_case_x_14 = x  #149 (line in Coconut source)
            return _coconut_case_x_14  #149 (line in Coconut source)
        if _coconut.isinstance(x, NameAtom):  #150 (line in Coconut source)
            _coconut_case_x_15 = x  #150 (line in Coconut source)
            return _coconut_case_x_15.interchangeName  #150 (line in Coconut source)
        if _coconut.isinstance(x, Prefix):  #151 (line in Coconut source)
            _coconut_case_x_16 = x  #151 (line in Coconut source)
            return interchangeName(_coconut_case_x_16.prefixName)  #151 (line in Coconut source)
        if _coconut.isinstance(x, One):  #152 (line in Coconut source)
            return InterchangeName("1", UCUM(), True)  #152 (line in Coconut source)
        if (_coconut.isinstance(x, MetricAtomic) or _coconut.isinstance(x, Atomic)):  #153 (line in Coconut source)
            a = _coconut_sentinel  #153 (line in Coconut source)
            return a.interchangeName  #153 (line in Coconut source)
        if _coconut.isinstance(x, Prefixed):  #154 (line in Coconut source)
            p = x.prefix  #154 (line in Coconut source)
            _coconut_case_n_2 = x.name  #154 (line in Coconut source)
            return _joined("", p, _coconut_case_n_2)  #154 (line in Coconut source)
        if _coconut.isinstance(x, Product):  #155 (line in Coconut source)
            _coconut_case_x_17 = x.first  #155 (line in Coconut source)
            _coconut_case_y_4 = x.second  #155 (line in Coconut source)
            return _joined(".", _coconut_case_x_17, _coconut_case_y_4)  #155 (line in Coconut source)
        if _coconut.isinstance(x, Quotient):  #156 (line in Coconut source)
            _coconut_case_x_18 = x.first  #156 (line in Coconut source)
            _coconut_case_y_5 = x.second  #156 (line in Coconut source)
            return _joined("/", _coconut_case_x_18, _coconut_case_y_5)  #156 (line in Coconut source)
        if _coconut.isinstance(x, Power):  #157 (line in Coconut source)
            _coconut_case_x_19 = x.name  #157 (line in Coconut source)
            _coconut_case_n_3 = x.power  #157 (line in Coconut source)
            _coconut_case_inner_0 = interchangeName(_coconut_case_x_19)  #158 (line in Coconut source)
            return InterchangeName(f"{_coconut_case_inner_0.name}{_coconut_case_n_3}", _coconut_case_inner_0.authority, False)  #159 (line in Coconut source)
        if _coconut.isinstance(x, Grouped):  #160 (line in Coconut source)
            _coconut_case_x_20 = x.name  #160 (line in Coconut source)
            _coconut_case_inner_1 = interchangeName(_coconut_case_x_20)  #161 (line in Coconut source)
            return InterchangeName(f"({_coconut_case_inner_1.name})", _coconut_case_inner_1.authority, False)  #162 (line in Coconut source)
        unit = x  #163 (line in Coconut source)
        return interchangeName(unit.name)  #163 (line in Coconut source)


else:  #144 (line in Coconut source)
    @_coconut_tco  #144 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'InterchangeName'})  #144 (line in Coconut source)
    def interchangeName(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
        """
    interchangeName :: HasInterchangeName a => a -> InterchangeName
    """  #144 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #144 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #144 (line in Coconut source)
        while True:  #144 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #144 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #144 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #144 (line in Coconut source)
            if not _coconut_match_check_5:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, InterchangeName):  #149 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_58  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_5 = True  #149 (line in Coconut source)
                if _coconut_match_check_5:  #149 (line in Coconut source)
                    x = _coconut_match_set_name_x  #149 (line in Coconut source)

                    return x  #149 (line in Coconut source)

            if not _coconut_match_check_5:  #150 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, NameAtom):  #150 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_59  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_5 = True  #150 (line in Coconut source)
                if _coconut_match_check_5:  #150 (line in Coconut source)
                    x = _coconut_match_set_name_x  #150 (line in Coconut source)

                    return x.interchangeName  #150 (line in Coconut source)

            if not _coconut_match_check_5:  #151 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #151 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, Prefix if TYPE_CHECKING or _coconut_type(Prefix) is _coconut_type else _coconut_checkable(Prefix)):  #151 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_60  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_5 = True  #151 (line in Coconut source)
                if _coconut_match_check_5:  #151 (line in Coconut source)
                    x = _coconut_match_set_name_x  #151 (line in Coconut source)

                    try:  #151 (line in Coconut source)
                        _coconut_tre_check_0 = interchangeName is _coconut_recursive_func_2  #151 (line in Coconut source)
                    except _coconut.NameError:  #151 (line in Coconut source)
                        _coconut_tre_check_0 = False  #151 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #151 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(x.prefixName)  #151 (line in Coconut source)
                        continue  #151 (line in Coconut source)
                    else:  #151 (line in Coconut source)
                        return _coconut_tail_call_of(interchangeName)(x.prefixName)  #151 (line in Coconut source)


            if not _coconut_match_check_5:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
                if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[0]  #152 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, One):  #152 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_61 if _coconut_type(_coconut_match_temp_61) is One and _coconut.len(_coconut_match_temp_61) == 0 else _coconut_match_data_fields(_coconut_match_temp_61, One, 'One', 0)  #152 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #152 (line in Coconut source)
                            if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                _coconut_match_check_5 = True  #152 (line in Coconut source)
                if _coconut_match_check_5:  #152 (line in Coconut source)

                    return InterchangeName("1", UCUM(), True)  #152 (line in Coconut source)

            if not _coconut_match_check_5:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
                if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #153 (line in Coconut source)
                    if not _coconut_match_kwargs:  #153 (line in Coconut source)
                        _coconut_match_check_5 = True  #153 (line in Coconut source)
                if _coconut_match_check_5:  #153 (line in Coconut source)
                    _coconut_match_check_5 = False  #153 (line in Coconut source)
                    if not _coconut_match_check_5:  #153 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_63, MetricAtomic):  #153 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut_match_temp_63 if _coconut_type(_coconut_match_temp_63) is MetricAtomic and _coconut.len(_coconut_match_temp_63) == 1 else _coconut_match_data_fields(_coconut_match_temp_63, MetricAtomic, 'MetricAtomic', 1)  #153 (line in Coconut source)
                            if _coconut_match_temp_64 is not None:  #153 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_64[0]  #153 (line in Coconut source)
                                _coconut_match_check_5 = True  #153 (line in Coconut source)
                        if _coconut_match_check_5:  #153 (line in Coconut source)
                            a = _coconut_match_set_name_a  #153 (line in Coconut source)

                    if not _coconut_match_check_5:  #153 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_63  #153 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_65, Atomic):  #153 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut_match_temp_65 if _coconut_type(_coconut_match_temp_65) is Atomic and _coconut.len(_coconut_match_temp_65) == 1 else _coconut_match_data_fields(_coconut_match_temp_65, Atomic, 'Atomic', 1)  #153 (line in Coconut source)
                            if _coconut_match_temp_66 is not None:  #153 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_66[0]  #153 (line in Coconut source)
                                _coconut_match_check_5 = True  #153 (line in Coconut source)
                        if _coconut_match_check_5:  #153 (line in Coconut source)
                            a = _coconut_match_set_name_a  #153 (line in Coconut source)

                if _coconut_match_check_5:  #153 (line in Coconut source)

                    return a.interchangeName  #153 (line in Coconut source)

            if not _coconut_match_check_5:  #154 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
                if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #154 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, Prefixed):  #154 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_temp_67 if _coconut_type(_coconut_match_temp_67) is Prefixed and _coconut.len(_coconut_match_temp_67) == 2 else _coconut_match_data_fields(_coconut_match_temp_67, Prefixed, 'Prefixed', 2)  #154 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #154 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_68[0]  #154 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_68[1]  #154 (line in Coconut source)
                            if not _coconut_match_kwargs:  #154 (line in Coconut source)
                                _coconut_match_check_5 = True  #154 (line in Coconut source)
                if _coconut_match_check_5:  #154 (line in Coconut source)
                    p = _coconut_match_set_name_p  #154 (line in Coconut source)
                    n = _coconut_match_set_name_n  #154 (line in Coconut source)

                    return _coconut_tail_call_of(_joined)("", p, n)  #154 (line in Coconut source)

            if not _coconut_match_check_5:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
                if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[0]  #155 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_69, Product):  #155 (line in Coconut source)
                        _coconut_match_temp_70 = _coconut_match_temp_69 if _coconut_type(_coconut_match_temp_69) is Product and _coconut.len(_coconut_match_temp_69) == 2 else _coconut_match_data_fields(_coconut_match_temp_69, Product, 'Product', 2)  #155 (line in Coconut source)
                        if _coconut_match_temp_70 is not None:  #155 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_70[0]  #155 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_70[1]  #155 (line in Coconut source)
                            if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                _coconut_match_check_5 = True  #155 (line in Coconut source)
                if _coconut_match_check_5:  #155 (line in Coconut source)
                    x = _coconut_match_set_name_x  #155 (line in Coconut source)
                    y = _coconut_match_set_name_y  #155 (line in Coconut source)

                    return _coconut_tail_call_of(_joined)(".", x, y)  #155 (line in Coconut source)

            if not _coconut_match_check_5:  #156 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
                if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_args[0]  #156 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_71, Quotient):  #156 (line in Coconut source)
                        _coconut_match_temp_72 = _coconut_match_temp_71 if _coconut_type(_coconut_match_temp_71) is Quotient and _coconut.len(_coconut_match_temp_71) == 2 else _coconut_match_data_fields(_coconut_match_temp_71, Quotient, 'Quotient', 2)  #156 (line in Coconut source)
                        if _coconut_match_temp_72 is not None:  #156 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_72[0]  #156 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_72[1]  #156 (line in Coconut source)
                            if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                _coconut_match_check_5 = True  #156 (line in Coconut source)
                if _coconut_match_check_5:  #156 (line in Coconut source)
                    x = _coconut_match_set_name_x  #156 (line in Coconut source)
                    y = _coconut_match_set_name_y  #156 (line in Coconut source)

                    return _coconut_tail_call_of(_joined)("/", x, y)  #156 (line in Coconut source)

            if not _coconut_match_check_5:  #157 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
                if _coconut_match_args_len == 1:  #157 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[0]  #157 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_73, Power):  #157 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_temp_73 if _coconut_type(_coconut_match_temp_73) is Power and _coconut.len(_coconut_match_temp_73) == 2 else _coconut_match_data_fields(_coconut_match_temp_73, Power, 'Power', 2)  #157 (line in Coconut source)
                        if _coconut_match_temp_74 is not None:  #157 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_74[0]  #157 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_74[1]  #157 (line in Coconut source)
                            if not _coconut_match_kwargs:  #157 (line in Coconut source)
                                _coconut_match_check_5 = True  #157 (line in Coconut source)
                if _coconut_match_check_5:  #157 (line in Coconut source)
                    x = _coconut_match_set_name_x  #157 (line in Coconut source)
                    n = _coconut_match_set_name_n  #157 (line in Coconut source)

                    inner = interchangeName(x)  #158 (line in Coconut source)
                    return InterchangeName(f"{inner.name}{n}", inner.authority, False)  #159 (line in Coconut source)

            if not _coconut_match_check_5:  #160 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #160 (line in Coconut source)
                if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[0]  #160 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_75, Grouped):  #160 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_temp_75 if _coconut_type(_coconut_match_temp_75) is Grouped and _coconut.len(_coconut_match_temp_75) == 1 else _coconut_match_data_fields(_coconut_match_temp_75, Grouped, 'Grouped', 1)  #160 (line in Coconut source)
                        if _coconut_match_temp_76 is not None:  #160 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_76[0]  #160 (line in Coconut source)
                            if not _coconut_match_kwargs:  #160 (line in Coconut source)
                                _coconut_match_check_5 = True  #160 (line in Coconut source)
                if _coconut_match_check_5:  #160 (line in Coconut source)
                    x = _coconut_match_set_name_x  #160 (line in Coconut source)

                    inner = interchangeName(x)  #161 (line in Coconut source)
                    return InterchangeName(f"({inner.name})", inner.authority, False)  #162 (line in Coconut source)

            if not _coconut_match_check_5:  #163 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("unit" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("unit")  #163 (line in Coconut source)
                    _coconut_match_set_name_unit = _coconut_match_temp_77  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_5 = True  #163 (line in Coconut source)
                if _coconut_match_check_5:  #163 (line in Coconut source)
                    unit = _coconut_match_set_name_unit  #163 (line in Coconut source)

                    try:  #163 (line in Coconut source)
                        _coconut_tre_check_0 = interchangeName is _coconut_recursive_func_2  #163 (line in Coconut source)
                    except _coconut.NameError:  #163 (line in Coconut source)
                        _coconut_tre_check_0 = False  #163 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #163 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(unit.name)  #163 (line in Coconut source)
                        continue  #163 (line in Coconut source)
                    else:  #163 (line in Coconut source)
                        return _coconut_tail_call_of(interchangeName)(unit.name)  #163 (line in Coconut source)




            if _coconut_match_check_5 is False:  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def interchangeName', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            return None  #144 (line in Coconut source)

    _coconut_recursive_func_2 = interchangeName  #144 (line in Coconut source)



def _joined(between: str, x: T.Any, y: T.Any) -> InterchangeName:  #166 (line in Coconut source)
    first, second = interchangeName(x), interchangeName(y)  #167 (line in Coconut source)
    authority = max(first.authority, second.authority)  # type: ignore[type-var]  #168 (line in Coconut source)
    return InterchangeName(first.name + between + second.name, authority, False)  #169 (line in Coconut source)


# Making names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #166 (line in Coconut source)


def ucumMetric(i: str, abbreviation: str, name: str) -> UnitName:  #175 (line in Coconut source)
    """
    ucumMetric :: String -> String -> String -> UnitName Metric
    -- the name of a unit that can have prefixes, from its name in the UCUM
    """  #179 (line in Coconut source)
    return MetricAtomic(NameAtom(InterchangeName(i, UCUM(), True), abbreviation, name))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ucumMetric)  #175 (line in Coconut source)


def ucum(i: str, abbreviation: str, name: str) -> UnitName:  #183 (line in Coconut source)
    """
    ucum :: String -> String -> String -> UnitName NonMetric
    """  #186 (line in Coconut source)
    return Atomic(NameAtom(InterchangeName(i, UCUM(), True), abbreviation, name))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ucum)  #183 (line in Coconut source)


def dimensionalAtom(i: str, abbreviation: str, name: str) -> UnitName:  #190 (line in Coconut source)
    """
    dimensionalAtom :: String -> String -> String -> UnitName NonMetric
    """  #193 (line in Coconut source)
    return Atomic(NameAtom(InterchangeName(i, DimensionalLibrary(), True), abbreviation, name))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimensionalAtom)  #190 (line in Coconut source)


def atom(i: str, abbreviation: str, name: str) -> UnitName:  #197 (line in Coconut source)
    """
    atom :: String -> String -> String -> UnitName NonMetric
    -- the name of a unit of your own: for other programs, abbreviated, and in full
    """  #201 (line in Coconut source)
    return Atomic(NameAtom(InterchangeName(i, Custom(), True), abbreviation, name))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atom)  #197 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def prefix(i: str, abbreviation: str, name: str, factor: T.Any) -> Prefix:  #205 (line in Coconut source)
    """
    prefix :: String -> String -> String -> Rational -> Prefix
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(Prefix)(  #209 (line in Coconut source)
        NameAtom(InterchangeName(i, UCUM(), True), abbreviation, name),  #210 (line in Coconut source)
        fromJust(toExactRational(asExactPi(factor))))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefix)  #205 (line in Coconut source)


def applyPrefix(p: Prefix, name: UnitName) -> UnitName:  #215 (line in Coconut source)
    """
    applyPrefix :: Prefix -> UnitName Metric -> UnitName NonMetric
    """  #218 (line in Coconut source)
    if not (_coconut.isinstance)(name, MetricAtomic):  #219 (line in Coconut source)
        raise TypeError(  #220 (line in Coconut source)
            f"{_shown(name)} can't have a prefix, such as {p.prefixName.name_en}")  #221 (line in Coconut source)
    return Prefixed(p.prefixName, name)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyPrefix)  #215 (line in Coconut source)


def product(names: _coconut.typing.Iterable[UnitName]) -> UnitName:  #226 (line in Coconut source)
    """
    product :: Foldable f => f (UnitName NonMetric) -> UnitName NonMetric
    """  #229 (line in Coconut source)
    _coconut_case_match_to_0 = [*names,]  #230 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #231 (line in Coconut source)
    if TYPE_CHECKING:  #231 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #231 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #231 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #231 (line in Coconut source)
        _coconut_case_match_check_0 = True  #231 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #231 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #231 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #231 (line in Coconut source)
        return One()  #231 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #232 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #232 (line in Coconut source)
            _coconut_match_set_name_last = _coconut_sentinel  #232 (line in Coconut source)
            _coconut_match_set_name_before = _coconut_sentinel  #232 (line in Coconut source)
            last = _coconut_sentinel  #232 (line in Coconut source)
            before = _coconut_sentinel  #232 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_type(_coconut_case_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)):  #232 (line in Coconut source)
            _coconut_match_temp_78 = _coconut.list(_coconut_case_match_to_0)  #232 (line in Coconut source)
            if _coconut.len(_coconut_match_temp_78) >= 1:  #232 (line in Coconut source)
                _coconut_match_set_name_last = _coconut_match_temp_78[-1]  #232 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_temp_78[:-1]  #232 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_79  #232 (line in Coconut source)
                _coconut_case_match_check_0 = True  #232 (line in Coconut source)
        if _coconut_case_match_check_0:  #232 (line in Coconut source)
            last = _coconut_match_set_name_last  #232 (line in Coconut source)
            before = _coconut_match_set_name_before  #232 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and (not _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types))):  #232 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [*before, last]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #232 (line in Coconut source)
            return reduce(lambda y, x: x * y, reversed(before), last)  #232 (line in Coconut source)


    raise _coconut_MatchError('match [*names]:', _coconut_case_match_to_0)  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #226 (line in Coconut source)


nOne: UnitName = One()  #235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #235 (line in Coconut source)
nMeter: UnitName = ucumMetric("m", "m", "metre")  #236 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #236 (line in Coconut source)
nGram: UnitName = ucumMetric("g", "g", "gram")  #237 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #237 (line in Coconut source)
nSecond: UnitName = ucumMetric("s", "s", "second")  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)
nAmpere: UnitName = ucumMetric("A", "A", "Ampere")  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)
nKelvin: UnitName = ucumMetric("K", "K", "Kelvin")  #240 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #240 (line in Coconut source)
nMole: UnitName = ucumMetric("mol", "mol", "mole")  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)
nCandela: UnitName = ucumMetric("cd", "cd", "candela")  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #242 (line in Coconut source)

# SI prefixes, from the smallest:
siPrefixes: _coconut.typing.Sequence[Prefix] = [  #245 (line in Coconut source)
    prefix("q", "q", "quecto", 1e-30),  #246 (line in Coconut source)
    prefix("r", "r", "ronto", 1e-27),  #247 (line in Coconut source)
    prefix("y", "y", "yocto", 1e-24),  #248 (line in Coconut source)
    prefix("z", "z", "zepto", 1e-21),  #249 (line in Coconut source)
    prefix("a", "a", "atto", 1e-18),  #250 (line in Coconut source)
    prefix("f", "f", "femto", 1e-15),  #251 (line in Coconut source)
    prefix("p", "p", "pico", 1e-12),  #252 (line in Coconut source)
    prefix("n", "n", "nano", 1e-9),  #253 (line in Coconut source)
    prefix("u", "μ", "micro", 1e-6),  #254 (line in Coconut source)
    prefix("m", "m", "milli", 1e-3),  #255 (line in Coconut source)
    prefix("c", "c", "centi", 1e-2),  #256 (line in Coconut source)
    prefix("d", "d", "deci", 1e-1),  #257 (line in Coconut source)
    prefix("da", "da", "deca", 1e1),  #258 (line in Coconut source)
    prefix("h", "h", "hecto", 1e2),  #259 (line in Coconut source)
    prefix("k", "k", "kilo", 1e3),  #260 (line in Coconut source)
    prefix("M", "M", "mega", 1e6),  #261 (line in Coconut source)
    prefix("G", "G", "giga", 1e9),  #262 (line in Coconut source)
    prefix("T", "T", "tera", 1e12),  #263 (line in Coconut source)
    prefix("P", "P", "peta", 1e15),  #264 (line in Coconut source)
    prefix("E", "E", "exa", 1e18),  #265 (line in Coconut source)
    prefix("Z", "Z", "zetta", 1e21),  #266 (line in Coconut source)
    prefix("Y", "Y", "yotta", 1e24),  #267 (line in Coconut source)
    prefix("R", "R", "ronna", 1e27),  #268 (line in Coconut source)
    prefix("Q", "Q", "quetta", 1e30)]  #269 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #245 (line in Coconut source)

nKilogram: UnitName = applyPrefix(prefix("k", "k", "kilo", 1000), nGram)  #272 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #272 (line in Coconut source)
baseUnitNames: _coconut.typing.Sequence[UnitName] = [  #273 (line in Coconut source)
    nMeter, nKilogram, nSecond, nAmpere, nKelvin, nMole, nCandela]  #274 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #273 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def baseUnitName(dim: Dim) -> UnitName:  #278 (line in Coconut source)
    """
    baseUnitName :: Dimension' -> UnitName NonMetric
    -- of the SI's unit for this dimension
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(reduce_)(product(map((_coconut.operator.pow), baseUnitNames, dim)))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(baseUnitName)  #278 (line in Coconut source)


__all__ = [  #286 (line in Coconut source)
    "InterchangeNameAuthority",  #287 (line in Coconut source)
    "UCUM",  #288 (line in Coconut source)
    "DimensionalLibrary",  #289 (line in Coconut source)
    "Custom",  #290 (line in Coconut source)
    "InterchangeName",  #291 (line in Coconut source)
    "NameAtom",  #292 (line in Coconut source)
    "Prefix",  #293 (line in Coconut source)
    "UnitName",  #294 (line in Coconut source)
    "One",  #295 (line in Coconut source)
    "MetricAtomic",  #296 (line in Coconut source)
    "Atomic",  #297 (line in Coconut source)
    "Prefixed",  #298 (line in Coconut source)
    "Product",  #299 (line in Coconut source)
    "Quotient",  #300 (line in Coconut source)
    "Power",  #301 (line in Coconut source)
    "Grouped",  #302 (line in Coconut source)
    "isAtomic",  #303 (line in Coconut source)
    "asAtomic",  #304 (line in Coconut source)
    "reduce_",  #305 (line in Coconut source)
    "strengthen",  #306 (line in Coconut source)
    "interchangeName",  #307 (line in Coconut source)
    "ucumMetric",  #308 (line in Coconut source)
    "ucum",  #309 (line in Coconut source)
    "dimensionalAtom",  #310 (line in Coconut source)
    "atom",  #311 (line in Coconut source)
    "prefix",  #312 (line in Coconut source)
    "applyPrefix",  #313 (line in Coconut source)
    "product",  #314 (line in Coconut source)
    "nOne",  #315 (line in Coconut source)
    "nMeter",  #316 (line in Coconut source)
    "nGram",  #317 (line in Coconut source)
    "nSecond",  #318 (line in Coconut source)
    "nAmpere",  #319 (line in Coconut source)
    "nKelvin",  #320 (line in Coconut source)
    "nMole",  #321 (line in Coconut source)
    "nCandela",  #322 (line in Coconut source)
    "siPrefixes",  #323 (line in Coconut source)
    "nKilogram",  #324 (line in Coconut source)
    "baseUnitNames",  #325 (line in Coconut source)
    "baseUnitName"]  #326 (line in Coconut source)
