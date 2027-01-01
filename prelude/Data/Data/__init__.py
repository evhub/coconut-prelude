#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8d727045

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Data/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Data: "Scrap your boilerplate" generic programming, with access to
the constructors and children of any value.

A value's immediate children are the fields of a data type, the elements of
a tuple, a list, or a Set, and the values of a Map; numbers, strings, and
everything else have none. (Haskell's lists are made of (:)s, so a list has
two children there, its head and its tail; here a list's children are its
elements, which is what traversals are after.) A type that isn't a data
type can say what its children are by defining __gmapT__(self, func),
__gmapQ__(self, func), and (for a constructor that isn't its type's name)
__toConstr__(self).

See Data.Generics for traversals of whole structures made from these.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #18 (line in Coconut source)
from collections.abc import Set as _Set  #18 (line in Coconut source)
from fractions import Fraction as _Fraction  #19 (line in Coconut source)

from prelude.base.instances import defines  #21 (line in Coconut source)
from prelude.base.instances import method  #21 (line in Coconut source)
from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.classes import alt  #22 (line in Coconut source)
from prelude.base.classes import empty  #22 (line in Coconut source)
from prelude.base.types import Maybe  #23 (line in Coconut source)
from prelude.base.types import Just  #23 (line in Coconut source)
from prelude.base.types import nothing  #23 (line in Coconut source)
from prelude.base.types import error  #23 (line in Coconut source)
from prelude.base.foldable import traverse  #24 (line in Coconut source)
from prelude.base.foldable import foldlM  #24 (line in Coconut source)
from prelude.base.show import show  #25 (line in Coconut source)
from prelude.base.show import _is_data  #25 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #26 (line in Coconut source)
from prelude.Data.Typeable import typeOf  #26 (line in Coconut source)
from prelude.Data.Typeable import typeRep  #26 (line in Coconut source)
from prelude.Data.Typeable import cast  #26 (line in Coconut source)
from prelude.Data.Typeable import eqT  #26 (line in Coconut source)
from prelude.Data.Typeable import _canonical  #26 (line in Coconut source)
from prelude.util import _union_variants  #27 (line in Coconut source)


class _coconut_union_Fixity(_coconut.union_base):  #30 (line in Coconut source)
    """
    data Fixity = Prefix | Infix
    """  #33 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Prefix], _coconut.typing.Type[Infix]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Fixity]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('Prefix', 'Infix')  #30 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Fixity = _coconut.class_named(_coconut_py_str('Fixity'))(_coconut_union_Fixity)  #30 (line in Coconut source)
class Prefix(_coconut_union_Fixity, _coconut.collections.namedtuple("Prefix", ()), _coconut.union_variant):  #34 (line in Coconut source)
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
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class Infix(_coconut_union_Fixity, _coconut.collections.namedtuple("Infix", ()), _coconut.union_variant):  #35 (line in Coconut source)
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
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)



if TYPE_CHECKING:  #30 (line in Coconut source)
    Fixity: _coconut.typing.TypeAlias = Prefix | Infix  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_Fixity.__union_variants__ = (Prefix, Infix)  #30 (line in Coconut source)
    _coconut_union_Fixity.__union__ = _coconut_union_Fixity  #30 (line in Coconut source)
    Fixity = _coconut_union_Fixity  #30 (line in Coconut source)

class Constr(_coconut.NamedTuple("Constr", [("conString", 'str'), ("conType", 'T.Any'), ("conFields", 'T.Tuple[str, ...]'), ("value", 'T.Any')])):  #38 (line in Coconut source)
    """
    data Constr
    -- a constructor: its name, the type it belongs to, the names of its
    --  fields, and, for a number or a string (which are their own
    --  constructors), the value
    """  #49 (line in Coconut source)

    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('conString', 'conType', 'conFields', 'value')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        conString: str  #38 (line in Coconut source)
        conType: T.Any  #38 (line in Coconut source)
        conFields: T.Tuple[str, ...]  #38 (line in Coconut source)
        value: T.Any  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (conString, conType, conFields, value,) = _coconut.data_field_getters(4)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    def __new__(cls,  #38 (line in Coconut source)
        conString: str,  #39 (line in Coconut source)
        conType: T.Any,  #40 (line in Coconut source)
        conFields: T.Tuple[str, ...]=(),  #41 (line in Coconut source)
        value: T.Any=None):  #42 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (conString, conType, conFields, value))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #38 (line in Coconut source)
        _field_defaults = {"conFields": __new__.__defaults__[0], "value": __new__.__defaults__[1]}  #38 (line in Coconut source)

    def __show__(self) -> str:  #51 (line in Coconut source)
        return self.conString  #51 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #53 (line in Coconut source)
        return (_coconut.isinstance)(other, Constr) and (self.conType, self.conString) == (  #54 (line in Coconut source)
            other.conType, other.conString)  #55 (line in Coconut source)


    def __hash__(self) -> int:  #58 (line in Coconut source)
        return hash((self.conType, self.conString))  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conString', 'conType', 'conFields', 'value'))  #58 (line in Coconut source)

class DataType(_coconut.NamedTuple("DataType", [("dataTypeName", 'str'), ("tycon", 'T.Any')])):  #61 (line in Coconut source)
    """
    data DataType
    -- a type, with its constructors (see dataTypeConstrs)
    """  #65 (line in Coconut source)


    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('dataTypeName', 'tycon')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        dataTypeName: str  #61 (line in Coconut source)
        tycon: T.Any  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dataTypeName, tycon,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dataTypeName', 'tycon'))  #61 (line in Coconut source)

def _is_list(x: T.Any) -> bool:  #68 (line in Coconut source)
    return (_coconut.isinstance)(x, list)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_list)  #68 (line in Coconut source)


if TYPE_CHECKING:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def toConstr(x: T.Any) -> Constr:  #71 (line in Coconut source)
        """
    toConstr :: Data a => a -> Constr
    -- the constructor that x was made with
    """  #71 (line in Coconut source)

        _coconut_case_x_0 = x  #77 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toConstr__"):  #77 (line in Coconut source)
            return method(_coconut_case_x_0, "__toConstr__")()  #77 (line in Coconut source)
        _coconut_case_item_0 = x  #78 (line in Coconut source)
        if _coconut.bool():  #78 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #78 (line in Coconut source)
            return _data_constr(type(_coconut_case_x_1))  #78 (line in Coconut source)
        _coconut_case_item_1 = x  #79 (line in Coconut source)
        if _coconut.bool():  #79 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #79 (line in Coconut source)
            return Constr("(" + "," * max(len(_coconut_case_x_2) - 1, 0) + ")", tuple)  #79 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #80 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #80 (line in Coconut source)
            return Constr(str(_coconut_case_x_3), bool)  #80 (line in Coconut source)
        if x is None:  #81 (line in Coconut source)
            return Constr("()", type(None))  #81 (line in Coconut source)
        _coconut_case_item_2 = x  #82 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #82 (line in Coconut source)
            return Constr(show(_coconut_case_x_4), type(_coconut_case_x_4), (), _coconut_case_x_4)  #84 (line in Coconut source)
        _coconut_case_item_3 = x  #85 (line in Coconut source)
        if _coconut.bool():  #85 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #85 (line in Coconut source)
            return Constr("[]" if not _coconut_case_x_5 else "(:)", list)  #85 (line in Coconut source)
        _coconut_case_item_4 = x  #86 (line in Coconut source)
        if _coconut.bool():  #86 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #86 (line in Coconut source)
            return Constr("fromList", _canonical(type(_coconut_case_x_6)))  #86 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #87 (line in Coconut source)
        return Constr(type(_coconut_case_x_7).__name__, _canonical(type(_coconut_case_x_7)))  #87 (line in Coconut source)


else:  #71 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Constr'})  #71 (line in Coconut source)
    def toConstr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #71 (line in Coconut source)
        """
    toConstr :: Data a => a -> Constr
    -- the constructor that x was made with
    """  #71 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #71 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #71 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #71 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #71 (line in Coconut source)
        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)
                if (defines)(x, "__toConstr__"):  #77 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toConstr__"))()  #77 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_0 = False  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #78 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_1):  #78 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                x = _coconut_match_set_name_x  #78 (line in Coconut source)

                return _coconut_tail_call_of(_data_constr)(type(x))  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_2):  #79 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)

                return Constr("(" + "," * max(len(x) - 1, 0) + ")", tuple)  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #80 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, bool):  #80 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)

                return Constr(str(x), bool)  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                if _coconut_match_args[0] is None:  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)

                return Constr("()", type(None))  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #82 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #82 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #82 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, (int, float, complex, _Fraction, str, bytes)):  #82 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_0 = True  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)
                x = _coconut_match_set_name_x  #82 (line in Coconut source)

                return Constr(show(x), type(x), (), x)  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                if (_is_list)(_coconut_match_temp_5):  #85 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)

                return Constr("[]" if not x else "(:)", list)  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, (_Mapping, _Set)):  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #86 (line in Coconut source)
                    if not _coconut_match_kwargs:  #86 (line in Coconut source)
                        _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)

                return Constr("fromList", _canonical(type(x)))  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #87 (line in Coconut source)
                if not _coconut_match_kwargs:  #87 (line in Coconut source)
                    _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)

                return Constr(type(x).__name__, _canonical(type(x)))  #87 (line in Coconut source)



        if _coconut_match_check_0 is False:  #71 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toConstr', _coconut_match_args, _coconut_match_kwargs)  #71 (line in Coconut source)




def _data_constr(cls: T.Any) -> Constr:  #90 (line in Coconut source)
    """The constructor of a data type, or one variant of a union."""  #91 (line in Coconut source)
    return Constr(cls.__name__, _canonical(cls), tuple(cls._fields))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_constr)  #90 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def dataTypeOf(x: T.Any) -> DataType:  #95 (line in Coconut source)
    """
    dataTypeOf :: Data a => a -> DataType
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of((constrType))(toConstr(x))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataTypeOf)  #95 (line in Coconut source)


def constrType(con: Constr) -> DataType:  #102 (line in Coconut source)
    """
    constrType :: Constr -> DataType
    """  #105 (line in Coconut source)
    return DataType(getattr(con.conType, "__name__", repr(con.conType)), con.conType)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrType)  #102 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def dataTypeConstrs(tp: DataType) -> T.List[Constr]:  #109 (line in Coconut source)
        """
    dataTypeConstrs :: DataType -> [Constr]
    -- the constructors of a data type or a union, in order
    """  #109 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #109 (line in Coconut source)
            if _coconut.isinstance(tp, DataType):  #109 (line in Coconut source)
                pass  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                _coconut.match_must_be_total(tp)  #109 (line in Coconut source)
        if _coconut.isinstance(tp, DataType):  #115 (line in Coconut source)
            _coconut_case_tycon_0 = tp.tycon  #115 (line in Coconut source)
            if _coconut_case_tycon_0 is bool:  #115 (line in Coconut source)
                return [Constr("False", bool), Constr("True", bool)]  #116 (line in Coconut source)
        if _coconut.isinstance(tp, DataType):  #118 (line in Coconut source)
            _coconut_case_tycon_1 = _coconut_sentinel  #118 (line in Coconut source)
            if _coconut_case_tycon_1 is list:  #118 (line in Coconut source)
                return [Constr("[]", list), Constr("(:)", list)]  #118 (line in Coconut source)
        if _coconut.isinstance(tp, DataType):  #119 (line in Coconut source)
            _coconut_case_tycon_2 = _coconut_sentinel  #119 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_tycon_2, type) and _union_variants(_coconut_case_tycon_2):  #119 (line in Coconut source)
                return [_data_constr(cls) for cls in _union_variants(_coconut_case_tycon_2)]  #120 (line in Coconut source)
        if _coconut.isinstance(tp, DataType):  #121 (line in Coconut source)
            _coconut_case_tycon_3 = _coconut_sentinel  #121 (line in Coconut source)
            if hasattr(_coconut_case_tycon_3, "_fields"):  #121 (line in Coconut source)
                return [_data_constr(_coconut_case_tycon_3),]  #121 (line in Coconut source)
        if _coconut.isinstance(tp, DataType):  #122 (line in Coconut source)
            name = tp.dataTypeName  #122 (line in Coconut source)
            return error(  #122 (line in Coconut source)
                f"Data.Data.dataTypeConstrs is not supported for {name}, as it is not an algebraic data type.")  #123 (line in Coconut source)


        raise _coconut.NotImplementedError  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('1 tp', {"tp": 'DataType', "return": 'T.List[Constr]'})  #109 (line in Coconut source)
    def dataTypeConstrs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """
    dataTypeConstrs :: DataType -> [Constr]
    -- the constructors of a data type or a union, in order
    """  #109 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_1:  #115 (line in Coconut source)
            if not TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], DataType)) if _coconut_match_args_len == 1 else False  #115 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #115 (line in Coconut source)
                if _coconut_match_args_len == 1:  #115 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #115 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, DataType)):  #115 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is DataType and _coconut.len(_coconut_match_temp_8) == 2 else _coconut_match_data_fields(_coconut_match_temp_8, DataType, 'DataType', 2)  #115 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #115 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_9[1]  #115 (line in Coconut source)
                            if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                _coconut_match_check_1 = True  #115 (line in Coconut source)
                if _coconut_match_check_1:  #115 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #115 (line in Coconut source)
                    if tycon is bool:  #115 (line in Coconut source)

                        return [Constr("False", bool), Constr("True", bool)]  #116 (line in Coconut source)
                    else:  #115 (line in Coconut source)
                        _coconut_match_check_1 = False  #115 (line in Coconut source)
                        if not TYPE_CHECKING:  #115 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], DataType)) if _coconut_match_args_len == 1 else False  #115 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #118 (line in Coconut source)
                if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #118 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, DataType)):  #118 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is DataType and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, DataType, 'DataType', 2)  #118 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #118 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_11[1]  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_1 = True  #118 (line in Coconut source)
                if _coconut_match_check_1:  #118 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #118 (line in Coconut source)
                    if tycon is list:  #118 (line in Coconut source)

                        return [Constr("[]", list), Constr("(:)", list)]  #118 (line in Coconut source)
                    else:  #118 (line in Coconut source)
                        _coconut_match_check_1 = False  #118 (line in Coconut source)
                        if not TYPE_CHECKING:  #118 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], DataType)) if _coconut_match_args_len == 1 else False  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #119 (line in Coconut source)
                if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #119 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, DataType)):  #119 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is DataType and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, DataType, 'DataType', 2)  #119 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #119 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_13[1]  #119 (line in Coconut source)
                            if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                _coconut_match_check_1 = True  #119 (line in Coconut source)
                if _coconut_match_check_1:  #119 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #119 (line in Coconut source)
                    if (_coconut.isinstance)(tycon, type) and _union_variants(tycon):  #119 (line in Coconut source)

                        return [_data_constr(cls) for cls in _union_variants(tycon)]  #120 (line in Coconut source)
                    else:  #119 (line in Coconut source)
                        _coconut_match_check_1 = False  #119 (line in Coconut source)
                        if not TYPE_CHECKING:  #119 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], DataType)) if _coconut_match_args_len == 1 else False  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #121 (line in Coconut source)
                if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #121 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, DataType)):  #121 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is DataType and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, DataType, 'DataType', 2)  #121 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #121 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_15[1]  #121 (line in Coconut source)
                            if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                _coconut_match_check_1 = True  #121 (line in Coconut source)
                if _coconut_match_check_1:  #121 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #121 (line in Coconut source)
                    if hasattr(tycon, "_fields"):  #121 (line in Coconut source)

                        return [_data_constr(tycon),]  #121 (line in Coconut source)
                    else:  #121 (line in Coconut source)
                        _coconut_match_check_1 = False  #121 (line in Coconut source)
                        if not TYPE_CHECKING:  #121 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], DataType)) if _coconut_match_args_len == 1 else False  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #122 (line in Coconut source)
                if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #122 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, DataType)):  #122 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is DataType and _coconut.len(_coconut_match_temp_16) == 2 else _coconut_match_data_fields(_coconut_match_temp_16, DataType, 'DataType', 2)  #122 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #122 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_17[0]  #122 (line in Coconut source)
                            if not _coconut_match_kwargs:  #122 (line in Coconut source)
                                _coconut_match_check_1 = True  #122 (line in Coconut source)
                if _coconut_match_check_1:  #122 (line in Coconut source)
                    name = _coconut_match_set_name_name  #122 (line in Coconut source)

                    return _coconut_tail_call_of(error)(  #122 (line in Coconut source)
                        f"Data.Data.dataTypeConstrs is not supported for {name}, as it is not an algebraic data type.")  #123 (line in Coconut source)



        if _coconut_match_check_1 is False:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def dataTypeConstrs', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)




def showConstr(con: Constr) -> str:  #127 (line in Coconut source)
    """
    showConstr :: Constr -> String
    """  #130 (line in Coconut source)
    return con.conString  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showConstr)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def readConstr(tp: DataType, name: str) -> Maybe[Constr]:  #134 (line in Coconut source)
    """
    readConstr :: DataType -> String -> Maybe Constr
    -- the constructor of tp called name
    """  #138 (line in Coconut source)
    if (found := next(  #140 (line in Coconut source)
            (con for con in dataTypeConstrs(tp) if con.conString == name), None)  #141 (line in Coconut source)
        ) is not None:  #143 (line in Coconut source)
        return _coconut_tail_call_of(Just)(found)  #139 (line in Coconut source)
    return nothing  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readConstr)  #134 (line in Coconut source)


def constrFields(con: Constr) -> T.List[str]:  #146 (line in Coconut source)
    """
    constrFields :: Constr -> [String]
    """  #149 (line in Coconut source)
    return list(con.conFields)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrFields)  #146 (line in Coconut source)


def constrFixity(con: Constr) -> Fixity:  #153 (line in Coconut source)
    """
    constrFixity :: Constr -> Fixity
    """  #156 (line in Coconut source)
    return Infix() if con.conString == "(:)" else Prefix()  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrFixity)  #153 (line in Coconut source)


def constrIndex(con: Constr) -> int:  #160 (line in Coconut source)
    """
    constrIndex :: Constr -> ConIndex
    -- the position of a constructor in its type, from 1
    """  #164 (line in Coconut source)
    return dataTypeConstrs(constrType(con)).index(con) + 1  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrIndex)  #160 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def indexConstr(tp: DataType, n: int) -> Constr:  #168 (line in Coconut source)
    """
    indexConstr :: DataType -> ConIndex -> Constr
    """  #171 (line in Coconut source)
    if 1 <= n <= maxConstrIndex(tp):  #172 (line in Coconut source)
        return dataTypeConstrs(tp)[n - 1]  #172 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #172 (line in Coconut source)
        f"Data.Data.indexConstr: datatype {tp.dataTypeName} has no constructor {n}.")  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexConstr)  #168 (line in Coconut source)


def maxConstrIndex(tp: DataType) -> int:  #177 (line in Coconut source)
    """
    maxConstrIndex :: DataType -> ConIndex
    """  #180 (line in Coconut source)
    return len(dataTypeConstrs(tp))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxConstrIndex)  #177 (line in Coconut source)


def isAlgType(tp: DataType) -> bool:  #184 (line in Coconut source)
    """
    isAlgType :: DataType -> Bool
    -- whether tp has constructors to list
    """  #188 (line in Coconut source)
    return safe_call(dataTypeConstrs, tp).error is None  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAlgType)  #184 (line in Coconut source)


if TYPE_CHECKING:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    def fromConstrB(make: _coconut.typing.Callable[[], T.Any], con: Constr) -> T.Any:  #192 (line in Coconut source)
        """
    fromConstrB :: Data a => (forall d. Data d => d) -> Constr -> a
    -- a value made with con, calling make (with no arguments) for each field
    """  #192 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #192 (line in Coconut source)
            if _coconut.isinstance(con, Constr):  #192 (line in Coconut source)
                pass  #192 (line in Coconut source)
            else:  #192 (line in Coconut source)
                _coconut.match_must_be_total(con)  #192 (line in Coconut source)
        if _coconut.isinstance(con, Constr) and _coconut.isinstance(con.conFields, _coconut.abc.Sequence) and not _coconut.isinstance(con.conFields, (_coconut.str, _coconut.bytes)) and _coconut.len(con.conFields) == 0 and _coconut.bool():  #198 (line in Coconut source)
            value = con.value  #198 (line in Coconut source)
            if value is not None:  #198 (line in Coconut source)
                return value  #198 (line in Coconut source)
        if _coconut.isinstance(con, Constr):  #199 (line in Coconut source)
            _coconut_case_name_0 = con.conString  #199 (line in Coconut source)
            _coconut_case_tp_0 = con.conType  #199 (line in Coconut source)
            if _coconut_case_tp_0 is bool:  #199 (line in Coconut source)
                return _coconut_case_name_0 == "True"  #199 (line in Coconut source)
        if _coconut.isinstance(con, Constr) and (con.conString == "()" or con.conString == "[]") and _coconut.bool():  #200 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #200 (line in Coconut source)
            return _coconut_case_tp_1() if _coconut_case_tp_1 is not type(None) else None  #200 (line in Coconut source)
        if _coconut.isinstance(con, Constr):  #201 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_sentinel  #201 (line in Coconut source)
            _coconut_case_name_1 = con.conString  #201 (line in Coconut source)
            fields = con.conFields  #201 (line in Coconut source)
            return _class_of(_coconut_case_name_1, _coconut_case_tp_2)(*[make() for _ in fields])  #202 (line in Coconut source)


        raise _coconut.NotImplementedError  #192 (line in Coconut source)
else:  #192 (line in Coconut source)
    @_coconut_tco  #192 (line in Coconut source)
    @_coconut_match_params('2 make, con', {"make": '_coconut.typing.Callable[[], T.Any]', "con": 'Constr', "return": 'T.Any'})  #192 (line in Coconut source)
    def fromConstrB(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)
        """
    fromConstrB :: Data a => (forall d. Data d => d) -> Constr -> a
    -- a value made with con, calling make (with no arguments) for each field
    """  #192 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #192 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
        if not _coconut_match_check_2:  #198 (line in Coconut source)
            if not TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], Constr)) if _coconut_match_args_len == 2 else False  #198 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #198 (line in Coconut source)
                if _coconut_match_args_len == 2:  #198 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #198 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, Constr)):  #198 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Constr and _coconut.len(_coconut_match_temp_18) == 4 else _coconut_match_data_fields(_coconut_match_temp_18, Constr, 'Constr', 4)  #198 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #198 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_19[2]  #198 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_19[3]  #198 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 0):  #198 (line in Coconut source)
                                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                                    _coconut_match_check_2 = True  #198 (line in Coconut source)
                if _coconut_match_check_2:  #198 (line in Coconut source)
                    value = _coconut_match_set_name_value  #198 (line in Coconut source)
                    if value is not None:  #198 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #198 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, Constr(_, _, (), value) if value is not None)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)

                        return value  #198 (line in Coconut source)
                    else:  #198 (line in Coconut source)
                        _coconut_match_check_2 = False  #198 (line in Coconut source)
                        if not TYPE_CHECKING:  #198 (line in Coconut source)
                            _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], Constr)) if _coconut_match_args_len == 2 else False  #198 (line in Coconut source)

        if not _coconut_match_check_2:  #199 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #199 (line in Coconut source)
                if _coconut_match_args_len == 2:  #199 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #199 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, Constr)):  #199 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Constr and _coconut.len(_coconut_match_temp_21) == 4 else _coconut_match_data_fields(_coconut_match_temp_21, Constr, 'Constr', 4)  #199 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #199 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_22[0]  #199 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_22[1]  #199 (line in Coconut source)
                            if not _coconut_match_kwargs:  #199 (line in Coconut source)
                                _coconut_match_check_2 = True  #199 (line in Coconut source)
                if _coconut_match_check_2:  #199 (line in Coconut source)
                    name = _coconut_match_set_name_name  #199 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #199 (line in Coconut source)
                    if tp is bool:  #199 (line in Coconut source)

                        return name == "True"  #199 (line in Coconut source)
                    else:  #199 (line in Coconut source)
                        _coconut_match_check_2 = False  #199 (line in Coconut source)
                        if not TYPE_CHECKING:  #199 (line in Coconut source)
                            _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], Constr)) if _coconut_match_args_len == 2 else False  #199 (line in Coconut source)

        if not _coconut_match_check_2:  #200 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #200 (line in Coconut source)
                if _coconut_match_args_len == 2:  #200 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #200 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_23, Constr)):  #200 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Constr and _coconut.len(_coconut_match_temp_23) == 4 else _coconut_match_data_fields(_coconut_match_temp_23, Constr, 'Constr', 4)  #200 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #200 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_24[0]  #200 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_24[1]  #200 (line in Coconut source)
                            if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                _coconut_match_check_2 = True  #200 (line in Coconut source)
                if _coconut_match_check_2:  #200 (line in Coconut source)
                    _coconut_match_check_2 = False  #200 (line in Coconut source)
                    if not _coconut_match_check_2:  #200 (line in Coconut source)
                        if _coconut_match_temp_25 == "()":  #200 (line in Coconut source)
                            _coconut_match_check_2 = True  #200 (line in Coconut source)

                    if not _coconut_match_check_2:  #200 (line in Coconut source)
                        if _coconut_match_temp_25 == "[]":  #200 (line in Coconut source)
                            _coconut_match_check_2 = True  #200 (line in Coconut source)

                if _coconut_match_check_2:  #200 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #200 (line in Coconut source)

                    if tp is not type(None):  #200 (line in Coconut source)
                        return _coconut_tail_call_of(tp)()  #200 (line in Coconut source)
                    return None  #200 (line in Coconut source)

        if not _coconut_match_check_2:  #201 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #201 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("make" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                    _coconut_match_set_name_make = _coconut_match_args[0]  #201 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #201 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, Constr)):  #201 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Constr and _coconut.len(_coconut_match_temp_26) == 4 else _coconut_match_data_fields(_coconut_match_temp_26, Constr, 'Constr', 4)  #201 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #201 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_27[0]  #201 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_27[1]  #201 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_27[2]  #201 (line in Coconut source)
                            if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                _coconut_match_check_2 = True  #201 (line in Coconut source)
                if _coconut_match_check_2:  #201 (line in Coconut source)
                    make = _coconut_match_set_name_make  #201 (line in Coconut source)
                    name = _coconut_match_set_name_name  #201 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #201 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #201 (line in Coconut source)

                    return _coconut_tail_call_of(_class_of(name, tp))(*[make() for _ in fields])  #202 (line in Coconut source)



        if _coconut_match_check_2 is False:  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromConstrB', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)




def _class_of(name: str, tycon: T.Any) -> T.Any:  #205 (line in Coconut source)
    return next((cls for cls in _union_variants(tycon) if cls.__name__ == name), tycon)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_class_of)  #205 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def fromConstr(con: Constr) -> T.Any:  #209 (line in Coconut source)
    """
    fromConstr :: Data a => Constr -> a
    -- the value made with a constructor that has no fields
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(fromConstrB)(lambda: error("Data.Data.fromConstr"), con)  #214 (line in Coconut source)


# Children:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromConstr)  #209 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #220 (line in Coconut source)

@_coconut_tco  #224 (line in Coconut source)
def gmapQ(func: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_0], x: T.Any) -> T.List[_coconut_typevar_R_0]:  #220 (line in Coconut source)
    """
    gmapQ :: Data a => (forall d. Data d => d -> u) -> a -> [u]
    -- func of each immediate child of x
    """  #224 (line in Coconut source)
    if (defines)(x, "__gmapQ__"):  #227 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__gmapQ__"))(func)  #226 (line in Coconut source)
    return [func(child) for child in _children(x)]  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapQ)  #220 (line in Coconut source)


if TYPE_CHECKING:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def _children(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #232 (line in Coconut source)

        _coconut_case_x_8 = x  #234 (line in Coconut source)
        if _is_data(_coconut_case_x_8) or _is_plain_tuple(_coconut_case_x_8):  #234 (line in Coconut source)
            return tuple.__iter__(_coconut_case_x_8)  #234 (line in Coconut source)
        _coconut_case_item_5 = x  #235 (line in Coconut source)
        if _coconut.bool():  #235 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #235 (line in Coconut source)
            return _coconut_case_x_9  #235 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #236 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #236 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #236 (line in Coconut source)
            return _coconut_case_x_10.values()  #236 (line in Coconut source)
        return ()  #237 (line in Coconut source)


else:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #232 (line in Coconut source)
    def _children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #232 (line in Coconut source)
        if not _coconut_match_check_3:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #234 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #234 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #234 (line in Coconut source)
                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                    _coconut_match_check_3 = True  #234 (line in Coconut source)
            if _coconut_match_check_3:  #234 (line in Coconut source)
                x = _coconut_match_set_name_x  #234 (line in Coconut source)
                if _is_data(x) or _is_plain_tuple(x):  #234 (line in Coconut source)

                    return _coconut_tail_call_of(tuple.__iter__)(x)  #234 (line in Coconut source)
                else:  #234 (line in Coconut source)
                    _coconut_match_check_3 = False  #234 (line in Coconut source)

        if not _coconut_match_check_3:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #235 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, (list, _Set)):  #235 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #235 (line in Coconut source)
                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                        _coconut_match_check_3 = True  #235 (line in Coconut source)
            if _coconut_match_check_3:  #235 (line in Coconut source)
                x = _coconut_match_set_name_x  #235 (line in Coconut source)

                return x  #235 (line in Coconut source)

        if not _coconut_match_check_3:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #236 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, _Mapping):  #236 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #236 (line in Coconut source)
                    if not _coconut_match_kwargs:  #236 (line in Coconut source)
                        _coconut_match_check_3 = True  #236 (line in Coconut source)
            if _coconut_match_check_3:  #236 (line in Coconut source)
                x = _coconut_match_set_name_x  #236 (line in Coconut source)

                return _coconut_tail_call_of(x.values)()  #236 (line in Coconut source)

        if not _coconut_match_check_3:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #237 (line in Coconut source)
            if _coconut_match_args_len == 1:  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_3 = True  #237 (line in Coconut source)
            if _coconut_match_check_3:  #237 (line in Coconut source)

                return ()  #237 (line in Coconut source)



        if _coconut_match_check_3 is False:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _children', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)




if TYPE_CHECKING:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    def gmapT(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #240 (line in Coconut source)
        """
    gmapT :: Data a => (forall b. Data b => b -> b) -> a -> a
    -- x with func applied to each of its immediate children
    """  #240 (line in Coconut source)

        _coconut_case_x_11 = x  #246 (line in Coconut source)
        if (defines)(_coconut_case_x_11, "__gmapT__"):  #246 (line in Coconut source)
            return method(_coconut_case_x_11, "__gmapT__")(func)  #246 (line in Coconut source)
        _coconut_case_x_12 = _coconut_sentinel  #247 (line in Coconut source)
        return _with_children(_coconut_case_x_12, [func(child) for child in _children(_coconut_case_x_12)])  #247 (line in Coconut source)


else:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #240 (line in Coconut source)
    def gmapT(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)
        """
    gmapT :: Data a => (forall b. Data b => b -> b) -> a -> a
    -- x with func applied to each of its immediate children
    """  #240 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #240 (line in Coconut source)
        if not _coconut_match_check_4:  #246 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #246 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #246 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #246 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #246 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_31  #246 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #246 (line in Coconut source)
                if not _coconut_match_kwargs:  #246 (line in Coconut source)
                    _coconut_match_check_4 = True  #246 (line in Coconut source)
            if _coconut_match_check_4:  #246 (line in Coconut source)
                func = _coconut_match_set_name_func  #246 (line in Coconut source)
                x = _coconut_match_set_name_x  #246 (line in Coconut source)
                if (defines)(x, "__gmapT__"):  #246 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__gmapT__"))(func)  #246 (line in Coconut source)
                else:  #246 (line in Coconut source)
                    _coconut_match_check_4 = False  #246 (line in Coconut source)

        if not _coconut_match_check_4:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #247 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #247 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_33  #247 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_34  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_4 = True  #247 (line in Coconut source)
            if _coconut_match_check_4:  #247 (line in Coconut source)
                func = _coconut_match_set_name_func  #247 (line in Coconut source)
                x = _coconut_match_set_name_x  #247 (line in Coconut source)

                return _coconut_tail_call_of(_with_children)(x, [func(child) for child in _children(x)])  #247 (line in Coconut source)



        if _coconut_match_check_4 is False:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gmapT', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)




if TYPE_CHECKING:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    def _with_children(x: T.Any, children: _coconut.typing.Sequence[T.Any]) -> T.Any:  #250 (line in Coconut source)
        """x with its children replaced (x itself if they're the same, so that traversals share what they don't change)."""  #250 (line in Coconut source)

        _coconut_case_x_13 = x  #253 (line in Coconut source)
        if all((new is old for new, old in zip(children, _children(_coconut_case_x_13)))):  #253 (line in Coconut source)
            return _coconut_case_x_13  #253 (line in Coconut source)
        _coconut_case_x_14 = x  #254 (line in Coconut source)
        if _is_data(_coconut_case_x_14):  #254 (line in Coconut source)
            return makedata(type(_coconut_case_x_14), *children)  #254 (line in Coconut source)
        _coconut_case_item_6 = x  #255 (line in Coconut source)
        if _coconut.bool():  #255 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #255 (line in Coconut source)
            return tuple(children)  #255 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #256 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #256 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #256 (line in Coconut source)
            return type(_coconut_case_x_16)(zip(_coconut_case_x_16, children))  #256 (line in Coconut source)
        _coconut_case_x_17 = _coconut_sentinel  #257 (line in Coconut source)
        return type(_coconut_case_x_17)(children)  #257 (line in Coconut source)


else:  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    @_coconut_match_params('0 x, children', {"x": 'T.Any', "children": '_coconut.typing.Sequence[T.Any]', "return": 'T.Any'})  #250 (line in Coconut source)
    def _with_children(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
        """x with its children replaced (x itself if they're the same, so that traversals share what they don't change)."""  #250 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #250 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #250 (line in Coconut source)
        if not _coconut_match_check_5:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("children" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #253 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("children")  #253 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  #253 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_36  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_5 = True  #253 (line in Coconut source)
            if _coconut_match_check_5:  #253 (line in Coconut source)
                x = _coconut_match_set_name_x  #253 (line in Coconut source)
                children = _coconut_match_set_name_children  #253 (line in Coconut source)
                if all((new is old for new, old in zip(children, _children(x)))):  #253 (line in Coconut source)

                    return x  #253 (line in Coconut source)
                else:  #253 (line in Coconut source)
                    _coconut_match_check_5 = False  #253 (line in Coconut source)

        if not _coconut_match_check_5:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("children" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #254 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("children")  #254 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  #254 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_38  #254 (line in Coconut source)
                if not _coconut_match_kwargs:  #254 (line in Coconut source)
                    _coconut_match_check_5 = True  #254 (line in Coconut source)
            if _coconut_match_check_5:  #254 (line in Coconut source)
                x = _coconut_match_set_name_x  #254 (line in Coconut source)
                children = _coconut_match_set_name_children  #254 (line in Coconut source)
                if _is_data(x):  #254 (line in Coconut source)

                    return makedata(type(x), *children)  #254 (line in Coconut source)
                else:  #254 (line in Coconut source)
                    _coconut_match_check_5 = False  #254 (line in Coconut source)

        if not _coconut_match_check_5:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #255 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("children" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #255 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("children")  #255 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_39):  #255 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  #255 (line in Coconut source)
                    _coconut_match_set_name_children = _coconut_match_temp_40  #255 (line in Coconut source)
                    if not _coconut_match_kwargs:  #255 (line in Coconut source)
                        _coconut_match_check_5 = True  #255 (line in Coconut source)
            if _coconut_match_check_5:  #255 (line in Coconut source)
                x = _coconut_match_set_name_x  #255 (line in Coconut source)
                children = _coconut_match_set_name_children  #255 (line in Coconut source)

                return tuple(children)  #255 (line in Coconut source)

        if not _coconut_match_check_5:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("children" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #256 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("children")  #256 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_41, _Mapping):  #256 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_41  #256 (line in Coconut source)
                    _coconut_match_set_name_children = _coconut_match_temp_42  #256 (line in Coconut source)
                    if not _coconut_match_kwargs:  #256 (line in Coconut source)
                        _coconut_match_check_5 = True  #256 (line in Coconut source)
            if _coconut_match_check_5:  #256 (line in Coconut source)
                x = _coconut_match_set_name_x  #256 (line in Coconut source)
                children = _coconut_match_set_name_children  #256 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(zip(x, children))  #256 (line in Coconut source)

        if not _coconut_match_check_5:  #257 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #257 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("children" in _coconut_match_kwargs)):  #257 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #257 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("children")  #257 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_43  #257 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_44  #257 (line in Coconut source)
                if not _coconut_match_kwargs:  #257 (line in Coconut source)
                    _coconut_match_check_5 = True  #257 (line in Coconut source)
            if _coconut_match_check_5:  #257 (line in Coconut source)
                x = _coconut_match_set_name_x  #257 (line in Coconut source)
                children = _coconut_match_set_name_children  #257 (line in Coconut source)

                return _coconut_tail_call_of(type(x))(children)  #257 (line in Coconut source)



        if _coconut_match_check_5 is False:  #250 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_children', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)




@_coconut_tco  #260 (line in Coconut source)
def gmapM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #260 (line in Coconut source)
    """
    gmapM :: (Data a, Monad m) => (forall d. Data d => d -> m d) -> a -> m a
    -- gmapT with effects, from left to right
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(_with_children, x), traverse(func, list(_children(x))))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapM)  #260 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #268 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #268 (line in Coconut source)

def gmapQl(op: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_R_1], _coconut_typevar_A_0], init: _coconut_typevar_A_0, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_1], x: T.Any) -> _coconut_typevar_A_0:  #268 (line in Coconut source)
    """
    gmapQl :: Data a => (r -> r' -> r) -> r -> (forall d. Data d => d -> r') -> a -> r
    """  #271 (line in Coconut source)
    return reduce(op, gmapQ(func, x), init)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapQl)  #268 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #275 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #275 (line in Coconut source)

def gmapQr(op: _coconut.typing.Callable[[_coconut_typevar_R_2, _coconut_typevar_A_1], _coconut_typevar_A_1], init: _coconut_typevar_A_1, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_2], x: T.Any) -> _coconut_typevar_A_1:  #275 (line in Coconut source)
    """
    gmapQr :: Data a => (r' -> r -> r) -> r -> (forall d. Data d => d -> r') -> a -> r
    """  #278 (line in Coconut source)
    return reduce(lambda acc, r: op(r, acc), reversed(gmapQ(func, x)), init)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapQr)  #275 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #286 (line in Coconut source)
def gmapQi(i: int, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_3], x: T.Any) -> _coconut_typevar_R_3:  #282 (line in Coconut source)
    """
    gmapQi :: Data a => Int -> (forall d. Data d => d -> u) -> a -> u
    -- func of x's child number i, from 0
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(func)(gmapQ(ident, x)[i])  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapQi)  #282 (line in Coconut source)


def glength(x: T.Any) -> int:  #290 (line in Coconut source)
    """
    glength :: Data a => a -> Int
    -- the number of immediate children of x
    """  #294 (line in Coconut source)
    return len(gmapQ(ident, x))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(glength)  #290 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def gmapMp(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #298 (line in Coconut source)
    """
    gmapMp :: (Data a, MonadPlus m) => (forall d. Data d => d -> m d) -> a -> m a
    -- gmapM that keeps the children that func fails for, but fails if it
    --  does for all of them
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(_gmap_some)(False, func, x)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapMp)  #298 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def gmapMo(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #307 (line in Coconut source)
    """
    gmapMo :: (Data a, MonadPlus m) => (forall d. Data d => d -> m d) -> a -> m a
    -- transforms only the first child that func doesn't fail for
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(_gmap_some)(True, func, x)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapMo)  #307 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def _gmap_some(only_one: bool, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #315 (line in Coconut source)
    @_coconut_tco  #316 (line in Coconut source)
    def _coconut_where_step_0(acc: (_coconut.typing.Tuple[T.List[T.Any], bool]), child: T.Any) -> T.Any:  #319 (line in Coconut source)
        done, found = acc  #320 (line in Coconut source)
        kept = pure((done + [child,], found))  #321 (line in Coconut source)
        if only_one and found:  #324 (line in Coconut source)
            return kept  #324 (line in Coconut source)
        return _coconut_tail_call_of((alt))(((fmap)(lambda new: (done + [new,], True), func(child))), kept)  #325 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "bool": lambda: bool})  #319 (line in Coconut source)


    @_coconut_tco  #316 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #316 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #316 (line in Coconut source)
        if TYPE_CHECKING:  #316 (line in Coconut source)
            _coconut_match_set_name_children = _coconut.unmatched  #316 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #316 (line in Coconut source)
            children = _coconut.unmatched  #317 (line in Coconut source)
            found = _coconut.unmatched  #317 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #316 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((children, found))', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)
        _coconut_match_temp_45 = _coconut_match_args[0]  #316 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_45, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_45) == 2)):  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((children, found))', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)
        _coconut_match_set_name_children = _coconut_match_temp_45[0]  #316 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_match_temp_45[1]  #316 (line in Coconut source)
        if _coconut_match_kwargs:  #316 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((children, found))', _coconut_match_args, _coconut_match_kwargs)  #316 (line in Coconut source)
        children = _coconut_match_set_name_children  #316 (line in Coconut source)
        found = _coconut_match_set_name_found  #316 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)):  #316 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((children, found))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #316 (line in Coconut source)
        if found:  #317 (line in Coconut source)
            return _coconut_tail_call_of(pure)(_with_children(x, children))  #317 (line in Coconut source)
        return empty  #317 (line in Coconut source)

    return _coconut_tail_call_of((bind))(foldlM(_coconut_where_step_0, ([], False), _children(x)), (_coconut_lambda_0))  #316 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gmap_some)  #315 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def _collect(n: int, build: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any], args: T.Tuple[T.Any, ...]=()) -> T.Any:  #329 (line in Coconut source)
    """A curried function of n arguments (or if n is 0, a value) that calls build with a list of them."""  #330 (line in Coconut source)
    if len(args) == n:  #331 (line in Coconut source)
        return _coconut_tail_call_of(build)(args)  #331 (line in Coconut source)
    return (lambda arg: _collect(n, build, (*args, arg)))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #329 (line in Coconut source)


def gfoldl(k: _coconut.typing.Callable[[T.Any, T.Any], T.Any], z: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #334 (line in Coconut source)
    """
    gfoldl :: Data a => (forall d b. Data d => c (d -> b) -> d -> c b) -> (forall g. g -> c g) -> a -> c a
    -- folds over x as its (curried) constructor applied to its children,
    --  replacing each application with k and the constructor with z of it
    """  #339 (line in Coconut source)
    _coconut_where_children_0 = list(_children(x))  #341 (line in Coconut source)


    return reduce(k, _coconut_where_children_0, z(_collect(len(_coconut_where_children_0), _coconut_partial(_with_children, x))))  #340 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfoldl)  #334 (line in Coconut source)


def gunfold(k: _coconut.typing.Callable[[T.Any], T.Any], z: _coconut.typing.Callable[[T.Any], T.Any], con: Constr) -> T.Any:  #344 (line in Coconut source)
    """
    gunfold :: Data a => (forall b r. Data b => c (b -> r) -> c r) -> (forall r. r -> c r) -> Constr -> c a
    -- builds a value made with con: k gives each argument to the (curried)
    --  constructor that z is called with
    """  #349 (line in Coconut source)
    return reduce(  #350 (line in Coconut source)
        lambda acc, _: k(acc),  #351 (line in Coconut source)
        con.conFields,  #352 (line in Coconut source)
        z(_collect(len(con.conFields), lambda args: _build(con, args))))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gunfold)  #344 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def _build(con: Constr, args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #357 (line in Coconut source)
    return _coconut_tail_call_of(fromConstrB)(iter(args).__next__, con)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build)  #357 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def fromConstrM(make: T.Any, con: Constr) -> T.Any:  #361 (line in Coconut source)
    """
    fromConstrM :: (Monad m, Data a) => (forall d. Data d => m d) -> Constr -> m a
    -- fromConstrB, running the action make for each field
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(gunfold)(lambda m: (bind)(m, (lambda f: (fmap)(f, make))), pure, con)  #366 (line in Coconut source)


# Representations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromConstrM)  #361 (line in Coconut source)


class _coconut_union_ConstrRep(_coconut.union_base):  #372 (line in Coconut source)
    """
    data ConstrRep = AlgConstr ConIndex | IntConstr Integer | FloatConstr Rational | CharConstr Char
    """  #375 (line in Coconut source)
    __slots__ = ()  #372 (line in Coconut source)
    if TYPE_CHECKING:  #372 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlgConstr], _coconut.typing.Type[IntConstr], _coconut.typing.Type[FloatConstr], _coconut.typing.Type[CharConstr]], ...]]'  #372 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ConstrRep]]'  #372 (line in Coconut source)
    else:  #372 (line in Coconut source)
        _coconut_union_variants = ('AlgConstr', 'IntConstr', 'FloatConstr', 'CharConstr')  #372 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ConstrRep = _coconut.class_named(_coconut_py_str('ConstrRep'))(_coconut_union_ConstrRep)  #372 (line in Coconut source)
class AlgConstr(_coconut_union_ConstrRep, _coconut.NamedTuple("AlgConstr", [("index", 'int')]), _coconut.union_variant):  #376 (line in Coconut source)
    __slots__ = ()  #376 (line in Coconut source)
    _coconut_is_data = True  #376 (line in Coconut source)
    __match_args__ = ('index',)  #376 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #376 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #376 (line in Coconut source)
    def __eq__(self, other):  #376 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #376 (line in Coconut source)
    def __hash__(self):  #376 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #376 (line in Coconut source)
    if not TYPE_CHECKING:  #376 (line in Coconut source)
        index: int  #376 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #376 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #376 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #376 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #376 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #376 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #376 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #376 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #376 (line in Coconut source)
class IntConstr(_coconut_union_ConstrRep, _coconut.NamedTuple("IntConstr", [("int_value", 'int')]), _coconut.union_variant):  #377 (line in Coconut source)
    __slots__ = ()  #377 (line in Coconut source)
    _coconut_is_data = True  #377 (line in Coconut source)
    __match_args__ = ('int_value',)  #377 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #377 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #377 (line in Coconut source)
    def __eq__(self, other):  #377 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #377 (line in Coconut source)
    def __hash__(self):  #377 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #377 (line in Coconut source)
    if not TYPE_CHECKING:  #377 (line in Coconut source)
        int_value: int  #377 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #377 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #377 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #377 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #377 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #377 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (int_value,) = _coconut.data_field_getters(1)  #377 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #377 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('int_value',))  #377 (line in Coconut source)
class FloatConstr(_coconut_union_ConstrRep, _coconut.NamedTuple("FloatConstr", [("float_value", 'T.Any')]), _coconut.union_variant):  #378 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('float_value',)  #378 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        float_value: T.Any  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (float_value,) = _coconut.data_field_getters(1)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('float_value',))  #378 (line in Coconut source)
class CharConstr(_coconut_union_ConstrRep, _coconut.NamedTuple("CharConstr", [("char", 'str')]), _coconut.union_variant):  #379 (line in Coconut source)
    __slots__ = ()  #379 (line in Coconut source)
    _coconut_is_data = True  #379 (line in Coconut source)
    __match_args__ = ('char',)  #379 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #379 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #379 (line in Coconut source)
    def __eq__(self, other):  #379 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #379 (line in Coconut source)
    def __hash__(self):  #379 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #379 (line in Coconut source)
    if not TYPE_CHECKING:  #379 (line in Coconut source)
        char: str  #379 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #379 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #379 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #379 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #379 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #379 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (char,) = _coconut.data_field_getters(1)  #379 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #379 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('char',))  #379 (line in Coconut source)


if TYPE_CHECKING:  #372 (line in Coconut source)
    ConstrRep: _coconut.typing.TypeAlias = AlgConstr | IntConstr | FloatConstr | CharConstr  #372 (line in Coconut source)
else:  #372 (line in Coconut source)
    _coconut_union_ConstrRep.__union_variants__ = (AlgConstr, IntConstr, FloatConstr, CharConstr)  #372 (line in Coconut source)
    _coconut_union_ConstrRep.__union__ = _coconut_union_ConstrRep  #372 (line in Coconut source)
    ConstrRep = _coconut_union_ConstrRep  #372 (line in Coconut source)

if TYPE_CHECKING:  #382 (line in Coconut source)
    def constrRep(con: Constr) -> ConstrRep:  #382 (line in Coconut source)
        """
    constrRep :: Constr -> ConstrRep
    """  #382 (line in Coconut source)

        if _coconut.isinstance(con, Constr):  #387 (line in Coconut source)
            _coconut_case_x_18 = con.value  #387 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_x_18, int):  #387 (line in Coconut source)
                return IntConstr(_coconut_case_x_18)  #387 (line in Coconut source)
        if _coconut.isinstance(con, Constr):  #388 (line in Coconut source)
            _coconut_case_x_19 = _coconut_sentinel  #388 (line in Coconut source)
            if (isinstance)(_coconut_case_x_19, (float, _Fraction)):  #388 (line in Coconut source)
                return FloatConstr(_coconut_case_x_19)  #388 (line in Coconut source)
        if _coconut.isinstance(con, Constr):  #389 (line in Coconut source)
            _coconut_case_x_20 = _coconut_sentinel  #389 (line in Coconut source)
            if (_coconut.isinstance)(_coconut_case_x_20, str):  #389 (line in Coconut source)
                return CharConstr(_coconut_case_x_20)  #389 (line in Coconut source)
        _coconut_case_con_0 = _coconut_sentinel  #390 (line in Coconut source)
        return AlgConstr(constrIndex(_coconut_case_con_0))  #390 (line in Coconut source)


else:  #382 (line in Coconut source)
    @_coconut_match_params('0 con', {"con": 'Constr', "return": 'ConstrRep'})  #382 (line in Coconut source)
    def constrRep(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #382 (line in Coconut source)
        """
    constrRep :: Constr -> ConstrRep
    """  #382 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #382 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #382 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #382 (line in Coconut source)
        if not _coconut_match_check_6:  #387 (line in Coconut source)
            if not TYPE_CHECKING:  #387 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Constr)) if _coconut_match_args_len == 1 else False  #387 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #387 (line in Coconut source)
                if _coconut_match_args_len == 1:  #387 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0]  #387 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_46, Constr)):  #387 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_temp_46 if _coconut_type(_coconut_match_temp_46) is Constr and _coconut.len(_coconut_match_temp_46) == 4 else _coconut_match_data_fields(_coconut_match_temp_46, Constr, 'Constr', 4)  #387 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #387 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_47[3]  #387 (line in Coconut source)
                            if not _coconut_match_kwargs:  #387 (line in Coconut source)
                                _coconut_match_check_6 = True  #387 (line in Coconut source)
                if _coconut_match_check_6:  #387 (line in Coconut source)
                    x = _coconut_match_set_name_x  #387 (line in Coconut source)
                    if (_coconut.isinstance)(x, int):  #387 (line in Coconut source)

                        return IntConstr(x)  #387 (line in Coconut source)
                    else:  #387 (line in Coconut source)
                        _coconut_match_check_6 = False  #387 (line in Coconut source)
                        if not TYPE_CHECKING:  #387 (line in Coconut source)
                            _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Constr)) if _coconut_match_args_len == 1 else False  #387 (line in Coconut source)

        if not _coconut_match_check_6:  #388 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #388 (line in Coconut source)
                if _coconut_match_args_len == 1:  #388 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0]  #388 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_48, Constr)):  #388 (line in Coconut source)
                        _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is Constr and _coconut.len(_coconut_match_temp_48) == 4 else _coconut_match_data_fields(_coconut_match_temp_48, Constr, 'Constr', 4)  #388 (line in Coconut source)
                        if _coconut_match_temp_49 is not None:  #388 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_49[3]  #388 (line in Coconut source)
                            if not _coconut_match_kwargs:  #388 (line in Coconut source)
                                _coconut_match_check_6 = True  #388 (line in Coconut source)
                if _coconut_match_check_6:  #388 (line in Coconut source)
                    x = _coconut_match_set_name_x  #388 (line in Coconut source)
                    if (isinstance)(x, (float, _Fraction)):  #388 (line in Coconut source)

                        return FloatConstr(x)  #388 (line in Coconut source)
                    else:  #388 (line in Coconut source)
                        _coconut_match_check_6 = False  #388 (line in Coconut source)
                        if not TYPE_CHECKING:  #388 (line in Coconut source)
                            _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Constr)) if _coconut_match_args_len == 1 else False  #388 (line in Coconut source)

        if not _coconut_match_check_6:  #389 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #389 (line in Coconut source)
                if _coconut_match_args_len == 1:  #389 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[0]  #389 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_50, Constr)):  #389 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut_match_temp_50 if _coconut_type(_coconut_match_temp_50) is Constr and _coconut.len(_coconut_match_temp_50) == 4 else _coconut_match_data_fields(_coconut_match_temp_50, Constr, 'Constr', 4)  #389 (line in Coconut source)
                        if _coconut_match_temp_51 is not None:  #389 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_51[3]  #389 (line in Coconut source)
                            if not _coconut_match_kwargs:  #389 (line in Coconut source)
                                _coconut_match_check_6 = True  #389 (line in Coconut source)
                if _coconut_match_check_6:  #389 (line in Coconut source)
                    x = _coconut_match_set_name_x  #389 (line in Coconut source)
                    if (_coconut.isinstance)(x, str):  #389 (line in Coconut source)

                        return CharConstr(x)  #389 (line in Coconut source)
                    else:  #389 (line in Coconut source)
                        _coconut_match_check_6 = False  #389 (line in Coconut source)

        if not _coconut_match_check_6:  #390 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)):  #390 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #390 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_52  #390 (line in Coconut source)
                if not _coconut_match_kwargs:  #390 (line in Coconut source)
                    _coconut_match_check_6 = True  #390 (line in Coconut source)
            if _coconut_match_check_6:  #390 (line in Coconut source)
                con = _coconut_match_set_name_con  #390 (line in Coconut source)

                return AlgConstr(constrIndex(con))  #390 (line in Coconut source)



        if _coconut_match_check_6 is False:  #382 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def constrRep', _coconut_match_args, _coconut_match_kwargs)  #382 (line in Coconut source)




if TYPE_CHECKING:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    def repConstr(tp: DataType, rep: ConstrRep) -> Constr:  #393 (line in Coconut source)
        """
    repConstr :: DataType -> ConstrRep -> Constr
    -- the constructor of tp that rep describes
    """  #393 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #393 (line in Coconut source)
            if _coconut.isinstance(rep, AlgConstr) or _coconut.isinstance(rep, IntConstr) or _coconut.isinstance(rep, FloatConstr) or _coconut.isinstance(rep, CharConstr):  #393 (line in Coconut source)
                pass  #393 (line in Coconut source)
            else:  #393 (line in Coconut source)
                _coconut.match_must_be_total(rep)  #393 (line in Coconut source)
        if _coconut.isinstance(rep, AlgConstr):  #399 (line in Coconut source)
            n = rep.index  #399 (line in Coconut source)
            return indexConstr(tp, n)  #399 (line in Coconut source)
        if _coconut.isinstance(rep, IntConstr):  #400 (line in Coconut source)
            _coconut_case_x_21 = rep.int_value  #400 (line in Coconut source)
            return Constr(show(_coconut_case_x_21), tp.tycon, (), _coconut_case_x_21)  #400 (line in Coconut source)
        if _coconut.isinstance(rep, FloatConstr):  #401 (line in Coconut source)
            _coconut_case_x_22 = rep.float_value  #401 (line in Coconut source)
            return Constr(show(_coconut_case_x_22), tp.tycon, (), _coconut_case_x_22)  #401 (line in Coconut source)
        if _coconut.isinstance(rep, CharConstr):  #402 (line in Coconut source)
            _coconut_case_x_23 = rep.char  #402 (line in Coconut source)
            return Constr(show(_coconut_case_x_23), tp.tycon, (), _coconut_case_x_23)  #402 (line in Coconut source)


        raise _coconut.NotImplementedError  #393 (line in Coconut source)
else:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    @_coconut_match_params('2 tp, rep', {"tp": 'DataType', "rep": 'ConstrRep', "return": 'Constr'})  #393 (line in Coconut source)
    def repConstr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #393 (line in Coconut source)
        """
    repConstr :: DataType -> ConstrRep -> Constr
    -- the constructor of tp that rep describes
    """  #393 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #393 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #393 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #393 (line in Coconut source)
        if not _coconut_match_check_7:  #399 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #399 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #399 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1]  #399 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, AlgConstr):  #399 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_temp_53 if _coconut_type(_coconut_match_temp_53) is AlgConstr and _coconut.len(_coconut_match_temp_53) == 1 else _coconut_match_data_fields(_coconut_match_temp_53, AlgConstr, 'AlgConstr', 1)  #399 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #399 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_54[0]  #399 (line in Coconut source)
                        if not _coconut_match_kwargs:  #399 (line in Coconut source)
                            _coconut_match_check_7 = True  #399 (line in Coconut source)
            if _coconut_match_check_7:  #399 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #399 (line in Coconut source)
                n = _coconut_match_set_name_n  #399 (line in Coconut source)

                return _coconut_tail_call_of(indexConstr)(tp, n)  #399 (line in Coconut source)

        if not _coconut_match_check_7:  #400 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #400 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #400 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #400 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, IntConstr):  #400 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is IntConstr and _coconut.len(_coconut_match_temp_55) == 1 else _coconut_match_data_fields(_coconut_match_temp_55, IntConstr, 'IntConstr', 1)  #400 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #400 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_56[0]  #400 (line in Coconut source)
                        if not _coconut_match_kwargs:  #400 (line in Coconut source)
                            _coconut_match_check_7 = True  #400 (line in Coconut source)
            if _coconut_match_check_7:  #400 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #400 (line in Coconut source)
                x = _coconut_match_set_name_x  #400 (line in Coconut source)

                return Constr(show(x), tp.tycon, (), x)  #400 (line in Coconut source)

        if not _coconut_match_check_7:  #401 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #401 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #401 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #401 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, FloatConstr):  #401 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is FloatConstr and _coconut.len(_coconut_match_temp_57) == 1 else _coconut_match_data_fields(_coconut_match_temp_57, FloatConstr, 'FloatConstr', 1)  #401 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #401 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_58[0]  #401 (line in Coconut source)
                        if not _coconut_match_kwargs:  #401 (line in Coconut source)
                            _coconut_match_check_7 = True  #401 (line in Coconut source)
            if _coconut_match_check_7:  #401 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #401 (line in Coconut source)
                x = _coconut_match_set_name_x  #401 (line in Coconut source)

                return Constr(show(x), tp.tycon, (), x)  #401 (line in Coconut source)

        if not _coconut_match_check_7:  #402 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #402 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1]  #402 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, CharConstr):  #402 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is CharConstr and _coconut.len(_coconut_match_temp_59) == 1 else _coconut_match_data_fields(_coconut_match_temp_59, CharConstr, 'CharConstr', 1)  #402 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #402 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_60[0]  #402 (line in Coconut source)
                        if not _coconut_match_kwargs:  #402 (line in Coconut source)
                            _coconut_match_check_7 = True  #402 (line in Coconut source)
            if _coconut_match_check_7:  #402 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #402 (line in Coconut source)
                x = _coconut_match_set_name_x  #402 (line in Coconut source)

                return Constr(show(x), tp.tycon, (), x)  #402 (line in Coconut source)



        if _coconut_match_check_7 is False:  #393 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def repConstr', _coconut_match_args, _coconut_match_kwargs)  #393 (line in Coconut source)




class _coconut_union_DataRep(_coconut.union_base):  #405 (line in Coconut source)
    """
    data DataRep = AlgRep [Constr] | IntRep | FloatRep | CharRep | NoRep
    """  #408 (line in Coconut source)
    __slots__ = ()  #405 (line in Coconut source)
    if TYPE_CHECKING:  #405 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlgRep], _coconut.typing.Type[IntRep], _coconut.typing.Type[FloatRep], _coconut.typing.Type[CharRep], _coconut.typing.Type[NoRep]], ...]]'  #405 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DataRep]]'  #405 (line in Coconut source)
    else:  #405 (line in Coconut source)
        _coconut_union_variants = ('AlgRep', 'IntRep', 'FloatRep', 'CharRep', 'NoRep')  #405 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DataRep = _coconut.class_named(_coconut_py_str('DataRep'))(_coconut_union_DataRep)  #405 (line in Coconut source)
class AlgRep(_coconut_union_DataRep, _coconut.NamedTuple("AlgRep", [("constrs", 'T.List[Constr]')]), _coconut.union_variant):  #409 (line in Coconut source)
    __slots__ = ()  #409 (line in Coconut source)
    _coconut_is_data = True  #409 (line in Coconut source)
    __match_args__ = ('constrs',)  #409 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #409 (line in Coconut source)
    def __eq__(self, other):  #409 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #409 (line in Coconut source)
    def __hash__(self):  #409 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #409 (line in Coconut source)
    if not TYPE_CHECKING:  #409 (line in Coconut source)
        constrs: T.List[Constr]  #409 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #409 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #409 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #409 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #409 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #409 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (constrs,) = _coconut.data_field_getters(1)  #409 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #409 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('constrs',))  #409 (line in Coconut source)
class IntRep(_coconut_union_DataRep, _coconut.collections.namedtuple("IntRep", ()), _coconut.union_variant):  #410 (line in Coconut source)
    __slots__ = ()  #410 (line in Coconut source)
    _coconut_is_data = True  #410 (line in Coconut source)
    __match_args__ = ()  #410 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #410 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #410 (line in Coconut source)
    def __eq__(self, other):  #410 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #410 (line in Coconut source)
    def __hash__(self):  #410 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #410 (line in Coconut source)
    if not TYPE_CHECKING:  #410 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #410 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #410 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #410 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #410 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #410 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #410 (line in Coconut source)

class FloatRep(_coconut_union_DataRep, _coconut.collections.namedtuple("FloatRep", ()), _coconut.union_variant):  #411 (line in Coconut source)
    __slots__ = ()  #411 (line in Coconut source)
    _coconut_is_data = True  #411 (line in Coconut source)
    __match_args__ = ()  #411 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #411 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #411 (line in Coconut source)
    def __eq__(self, other):  #411 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #411 (line in Coconut source)
    def __hash__(self):  #411 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #411 (line in Coconut source)
    if not TYPE_CHECKING:  #411 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #411 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #411 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #411 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #411 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #411 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #411 (line in Coconut source)

class CharRep(_coconut_union_DataRep, _coconut.collections.namedtuple("CharRep", ()), _coconut.union_variant):  #412 (line in Coconut source)
    __slots__ = ()  #412 (line in Coconut source)
    _coconut_is_data = True  #412 (line in Coconut source)
    __match_args__ = ()  #412 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #412 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #412 (line in Coconut source)
    def __eq__(self, other):  #412 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #412 (line in Coconut source)
    def __hash__(self):  #412 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #412 (line in Coconut source)
    if not TYPE_CHECKING:  #412 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #412 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #412 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #412 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #412 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #412 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #412 (line in Coconut source)

class NoRep(_coconut_union_DataRep, _coconut.collections.namedtuple("NoRep", ()), _coconut.union_variant):  #413 (line in Coconut source)
    __slots__ = ()  #413 (line in Coconut source)
    _coconut_is_data = True  #413 (line in Coconut source)
    __match_args__ = ()  #413 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #413 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #413 (line in Coconut source)
    def __eq__(self, other):  #413 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #413 (line in Coconut source)
    def __hash__(self):  #413 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #413 (line in Coconut source)
    if not TYPE_CHECKING:  #413 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #413 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #413 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #413 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #413 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #413 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #413 (line in Coconut source)



if TYPE_CHECKING:  #405 (line in Coconut source)
    DataRep: _coconut.typing.TypeAlias = AlgRep | IntRep | FloatRep | CharRep | NoRep  #405 (line in Coconut source)
else:  #405 (line in Coconut source)
    _coconut_union_DataRep.__union_variants__ = (AlgRep, IntRep, FloatRep, CharRep, NoRep)  #405 (line in Coconut source)
    _coconut_union_DataRep.__union__ = _coconut_union_DataRep  #405 (line in Coconut source)
    DataRep = _coconut_union_DataRep  #405 (line in Coconut source)

if TYPE_CHECKING:  #416 (line in Coconut source)
    def dataTypeRep(tp: DataType) -> DataRep:  #416 (line in Coconut source)
        """
    dataTypeRep :: DataType -> DataRep
    """  #416 (line in Coconut source)

        if isAlgType(tp):  #421 (line in Coconut source)
            return AlgRep(dataTypeConstrs(tp))  #421 (line in Coconut source)
        if _coconut.isinstance(tp, DataType):  #422 (line in Coconut source)
            _coconut_case_tycon_4 = _coconut_sentinel  #422 (line in Coconut source)
            if _coconut_case_tycon_4 is int:  #422 (line in Coconut source)
                return IntRep()  #422 (line in Coconut source)
        if _coconut.isinstance(tp, DataType):  #423 (line in Coconut source)
            _coconut_case_tycon_5 = _coconut_sentinel  #423 (line in Coconut source)
            if _coconut_case_tycon_5 in (float, _Fraction):  #423 (line in Coconut source)
                return FloatRep()  #423 (line in Coconut source)
        if _coconut.isinstance(tp, DataType):  #424 (line in Coconut source)
            _coconut_case_tycon_6 = _coconut_sentinel  #424 (line in Coconut source)
            if _coconut_case_tycon_6 is str:  #424 (line in Coconut source)
                return CharRep()  #424 (line in Coconut source)
        return NoRep()  #425 (line in Coconut source)


else:  #416 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'DataType', "return": 'DataRep'})  #416 (line in Coconut source)
    def dataTypeRep(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #416 (line in Coconut source)
        """
    dataTypeRep :: DataType -> DataRep
    """  #416 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #416 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #416 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #416 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #416 (line in Coconut source)
        if not _coconut_match_check_8:  #421 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #421 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #421 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_61  #421 (line in Coconut source)
                if not _coconut_match_kwargs:  #421 (line in Coconut source)
                    _coconut_match_check_8 = True  #421 (line in Coconut source)
            if _coconut_match_check_8:  #421 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #421 (line in Coconut source)
                if isAlgType(tp):  #421 (line in Coconut source)

                    return AlgRep(dataTypeConstrs(tp))  #421 (line in Coconut source)
                else:  #421 (line in Coconut source)
                    _coconut_match_check_8 = False  #421 (line in Coconut source)

        if not _coconut_match_check_8:  #422 (line in Coconut source)
            if not TYPE_CHECKING:  #422 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[0], DataType)) if _coconut_match_args_len == 1 else False  #422 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #422 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #422 (line in Coconut source)
                if _coconut_match_args_len == 1:  #422 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[0]  #422 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_62, DataType)):  #422 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is DataType and _coconut.len(_coconut_match_temp_62) == 2 else _coconut_match_data_fields(_coconut_match_temp_62, DataType, 'DataType', 2)  #422 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #422 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_63[1]  #422 (line in Coconut source)
                            if not _coconut_match_kwargs:  #422 (line in Coconut source)
                                _coconut_match_check_8 = True  #422 (line in Coconut source)
                if _coconut_match_check_8:  #422 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #422 (line in Coconut source)
                    if tycon is int:  #422 (line in Coconut source)

                        return IntRep()  #422 (line in Coconut source)
                    else:  #422 (line in Coconut source)
                        _coconut_match_check_8 = False  #422 (line in Coconut source)
                        if not TYPE_CHECKING:  #422 (line in Coconut source)
                            _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[0], DataType)) if _coconut_match_args_len == 1 else False  #422 (line in Coconut source)

        if not _coconut_match_check_8:  #423 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #423 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #423 (line in Coconut source)
                if _coconut_match_args_len == 1:  #423 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[0]  #423 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_64, DataType)):  #423 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_temp_64 if _coconut_type(_coconut_match_temp_64) is DataType and _coconut.len(_coconut_match_temp_64) == 2 else _coconut_match_data_fields(_coconut_match_temp_64, DataType, 'DataType', 2)  #423 (line in Coconut source)
                        if _coconut_match_temp_65 is not None:  #423 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_65[1]  #423 (line in Coconut source)
                            if not _coconut_match_kwargs:  #423 (line in Coconut source)
                                _coconut_match_check_8 = True  #423 (line in Coconut source)
                if _coconut_match_check_8:  #423 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #423 (line in Coconut source)
                    if tycon in (float, _Fraction):  #423 (line in Coconut source)

                        return FloatRep()  #423 (line in Coconut source)
                    else:  #423 (line in Coconut source)
                        _coconut_match_check_8 = False  #423 (line in Coconut source)
                        if not TYPE_CHECKING:  #423 (line in Coconut source)
                            _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[0], DataType)) if _coconut_match_args_len == 1 else False  #423 (line in Coconut source)

        if not _coconut_match_check_8:  #424 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3:  #424 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #424 (line in Coconut source)
                if _coconut_match_args_len == 1:  #424 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[0]  #424 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_66, DataType)):  #424 (line in Coconut source)
                        _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is DataType and _coconut.len(_coconut_match_temp_66) == 2 else _coconut_match_data_fields(_coconut_match_temp_66, DataType, 'DataType', 2)  #424 (line in Coconut source)
                        if _coconut_match_temp_67 is not None:  #424 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_67[1]  #424 (line in Coconut source)
                            if not _coconut_match_kwargs:  #424 (line in Coconut source)
                                _coconut_match_check_8 = True  #424 (line in Coconut source)
                if _coconut_match_check_8:  #424 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #424 (line in Coconut source)
                    if tycon is str:  #424 (line in Coconut source)

                        return CharRep()  #424 (line in Coconut source)
                    else:  #424 (line in Coconut source)
                        _coconut_match_check_8 = False  #424 (line in Coconut source)

        if not _coconut_match_check_8:  #425 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #425 (line in Coconut source)
            if _coconut_match_args_len == 1:  #425 (line in Coconut source)
                if not _coconut_match_kwargs:  #425 (line in Coconut source)
                    _coconut_match_check_8 = True  #425 (line in Coconut source)
            if _coconut_match_check_8:  #425 (line in Coconut source)

                return NoRep()  #425 (line in Coconut source)



        if _coconut_match_check_8 is False:  #416 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def dataTypeRep', _coconut_match_args, _coconut_match_kwargs)  #416 (line in Coconut source)




dataTypeName = ((lambda _coconut_obj: _coconut_obj.dataTypeName) if TYPE_CHECKING else _coconut.operator.attrgetter("dataTypeName"))  #428 (line in Coconut source)


def isNorepType(tp: DataType) -> bool:  #431 (line in Coconut source)
    """
    isNorepType :: DataType -> Bool
    """  #434 (line in Coconut source)
    return dataTypeRep(tp) == NoRep()  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNorepType)  #431 (line in Coconut source)


def tyconUQname(name: str) -> str:  #438 (line in Coconut source)
    """
    tyconUQname :: String -> String
    -- a type's name without its module
    """  #442 (line in Coconut source)
    return name.rpartition(".")[2]  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyconUQname)  #438 (line in Coconut source)


def tyconModule(name: str) -> str:  #446 (line in Coconut source)
    """
    tyconModule :: String -> String
    """  #449 (line in Coconut source)
    return name.rpartition(".")[0]  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyconModule)  #446 (line in Coconut source)


__all__ = [  #453 (line in Coconut source)
    "Fixity",  #454 (line in Coconut source)
    "Prefix",  #455 (line in Coconut source)
    "Infix",  #456 (line in Coconut source)
    "Constr",  #457 (line in Coconut source)
    "DataType",  #458 (line in Coconut source)
    "toConstr",  #459 (line in Coconut source)
    "dataTypeOf",  #460 (line in Coconut source)
    "dataTypeConstrs",  #461 (line in Coconut source)
    "constrType",  #462 (line in Coconut source)
    "showConstr",  #463 (line in Coconut source)
    "readConstr",  #464 (line in Coconut source)
    "constrFields",  #465 (line in Coconut source)
    "constrFixity",  #466 (line in Coconut source)
    "constrIndex",  #467 (line in Coconut source)
    "indexConstr",  #468 (line in Coconut source)
    "maxConstrIndex",  #469 (line in Coconut source)
    "isAlgType",  #470 (line in Coconut source)
    "fromConstr",  #471 (line in Coconut source)
    "fromConstrB",  #472 (line in Coconut source)
    "gmapT",  #473 (line in Coconut source)
    "gmapQ",  #474 (line in Coconut source)
    "gmapM",  #475 (line in Coconut source)
    "gmapQl",  #476 (line in Coconut source)
    "gmapQr",  #477 (line in Coconut source)
    "gmapQi",  #478 (line in Coconut source)
    "glength",  #479 (line in Coconut source)
    "TypeRep",  #480 (line in Coconut source)
    "typeOf",  #481 (line in Coconut source)
    "typeRep",  #482 (line in Coconut source)
    "cast",  #483 (line in Coconut source)
    "eqT",  #484 (line in Coconut source)
    "gfoldl",  #485 (line in Coconut source)
    "gunfold",  #486 (line in Coconut source)
    "gmapMp",  #487 (line in Coconut source)
    "gmapMo",  #488 (line in Coconut source)
    "fromConstrM",  #489 (line in Coconut source)
    "ConstrRep",  #490 (line in Coconut source)
    "AlgConstr",  #491 (line in Coconut source)
    "IntConstr",  #492 (line in Coconut source)
    "FloatConstr",  #493 (line in Coconut source)
    "CharConstr",  #494 (line in Coconut source)
    "constrRep",  #495 (line in Coconut source)
    "repConstr",  #496 (line in Coconut source)
    "DataRep",  #497 (line in Coconut source)
    "AlgRep",  #498 (line in Coconut source)
    "IntRep",  #499 (line in Coconut source)
    "FloatRep",  #500 (line in Coconut source)
    "CharRep",  #501 (line in Coconut source)
    "NoRep",  #502 (line in Coconut source)
    "dataTypeRep",  #503 (line in Coconut source)
    "dataTypeName",  #504 (line in Coconut source)
    "isNorepType",  #505 (line in Coconut source)
    "tyconUQname",  #506 (line in Coconut source)
    "tyconModule"]  #507 (line in Coconut source)
