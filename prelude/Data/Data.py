#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc3eae63a

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/Data/Data.coco by the Coconut compiler; edit that file rather than this one.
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #17 (line in Coconut source)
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
_coconut.class_named(_coconut_py_str('Fixity'))(_coconut_union_Fixity)  #30 (line in Coconut source)
class Prefix(_coconut_union_Fixity, _coconut.collections.namedtuple("Prefix", ()), _coconut.union_variant):  #34 (line in Coconut source)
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

class Infix(_coconut_union_Fixity, _coconut.collections.namedtuple("Infix", ()), _coconut.union_variant):  #35 (line in Coconut source)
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



if TYPE_CHECKING:  #30 (line in Coconut source)
    Fixity = Prefix | Infix  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_Fixity.__union_variants__ = (Prefix, Infix)  #30 (line in Coconut source)
    _coconut_union_Fixity.__union__ = _coconut_union_Fixity  #30 (line in Coconut source)
    Fixity = _coconut_union_Fixity  #30 (line in Coconut source)

class Constr(_coconut.typing.NamedTuple("Constr", [("conString", 'str'), ("conType", 'T.Any'), ("conFields", 'T.Tuple[str, ...]'), ("value", 'T.Any')])):  #38 (line in Coconut source)
    """
    data Constr
    -- a constructor: its name, the type it belongs to, the names of its
    --  fields, and, for a number or a string (which are their own
    --  constructors), the value
    """  #44 (line in Coconut source)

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
    def __new__(cls, conString: str, conType: T.Any, conFields: T.Tuple[str, ...]=(), value: T.Any=None):  #38 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (conString, conType, conFields, value))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #38 (line in Coconut source)
        _field_defaults = {"conFields": __new__.__defaults__[0], "value": __new__.__defaults__[1]}  #38 (line in Coconut source)

    def __show__(self) -> str:  #46 (line in Coconut source)
        return self.conString  #46 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #48 (line in Coconut source)
        return (isinstance)(other, Constr) and (self.conType, self.conString) == (other.conType, other.conString)  #49 (line in Coconut source)


    def __hash__(self) -> int:  #51 (line in Coconut source)
        return hash((self.conType, self.conString))  #51 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('conString', 'conType', 'conFields', 'value'))  #51 (line in Coconut source)

class DataType(_coconut.typing.NamedTuple("DataType", [("dataTypeName", 'str'), ("tycon", 'T.Any')])):  #54 (line in Coconut source)
    """
    data DataType
    -- a type, with its constructors (see dataTypeConstrs)
    """  #58 (line in Coconut source)


    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('dataTypeName', 'tycon')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        dataTypeName: str  #54 (line in Coconut source)
        tycon: T.Any  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dataTypeName, tycon,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dataTypeName', 'tycon'))  #54 (line in Coconut source)

def _is_list(x: T.Any) -> bool:  #61 (line in Coconut source)
    return (isinstance)(x, list)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_list)  #61 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def toConstr(x: T.Any) -> Constr:  #64 (line in Coconut source)
        """
    toConstr :: Data a => a -> Constr
    -- the constructor that x was made with
    """  #64 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Constr'})  #68 (line in Coconut source)
    def toConstr(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """
    toConstr :: Data a => a -> Constr
    -- the constructor that x was made with
    """  #64 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #64 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #64 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #64 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not _coconut_match_check_0:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                x = _coconut_sentinel  #70 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #70 (line in Coconut source)
                if not _coconut_match_kwargs:  #70 (line in Coconut source)
                    _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(x, "__toConstr__")):  #70 (line in Coconut source)
                _coconut_match_check_0 = False  #70 (line in Coconut source)

            if _coconut_match_check_0:  #70 (line in Coconut source)

                    if TYPE_CHECKING:  #70 (line in Coconut source)
                        assert (defines)(x, "__toConstr__")  #70 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__toConstr__"))()  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #71 (line in Coconut source)
                x = _coconut_sentinel  #71 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                if (_is_data)(_coconut_match_temp_1):  #71 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #71 (line in Coconut source)
                    if not _coconut_match_kwargs:  #71 (line in Coconut source)
                        _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)

            if _coconut_match_check_0:  #71 (line in Coconut source)

                    return _coconut_tail_call_of(_data_constr)(type(x))  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #72 (line in Coconut source)
                x = _coconut_sentinel  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_2):  #72 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)

            if _coconut_match_check_0:  #72 (line in Coconut source)

                    return Constr("(" + "," * max(len(x) - 1, 0) + ")", tuple)  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                x = _coconut_sentinel  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #73 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, bool):  #73 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #73 (line in Coconut source)
                    x = _coconut_match_set_name_x  #73 (line in Coconut source)

            if _coconut_match_check_0:  #73 (line in Coconut source)

                    return Constr(str(x), bool)  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
            if _coconut_match_args_len == 1:  #74 (line in Coconut source)
                if _coconut_match_args[0] is None:  #74 (line in Coconut source)
                    if not _coconut_match_kwargs:  #74 (line in Coconut source)
                        _coconut_match_check_0 = True  #74 (line in Coconut source)

            if _coconut_match_check_0:  #74 (line in Coconut source)

                    return Constr("()", type(None))  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                x = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #75 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, (int, float, complex, _Fraction, str, bytes)):  #75 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #75 (line in Coconut source)
                    x = _coconut_match_set_name_x  #75 (line in Coconut source)

            if _coconut_match_check_0:  #75 (line in Coconut source)

                    return Constr(show(x), type(x), (), x)  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                x = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #76 (line in Coconut source)
                if (_is_list)(_coconut_match_temp_5):  #76 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #76 (line in Coconut source)
                    x = _coconut_match_set_name_x  #76 (line in Coconut source)

            if _coconut_match_check_0:  #76 (line in Coconut source)

                    return Constr("[]" if not x else "(:)", list)  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                x = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, (_Mapping, _Set)):  #77 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #77 (line in Coconut source)
                    x = _coconut_match_set_name_x  #77 (line in Coconut source)

            if _coconut_match_check_0:  #77 (line in Coconut source)

                    return Constr("fromList", _canonical(type(x)))  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                x = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #78 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #78 (line in Coconut source)
                    x = _coconut_match_set_name_x  #78 (line in Coconut source)

            if _coconut_match_check_0:  #78 (line in Coconut source)

                    return Constr(type(x).__name__, _canonical(type(x)))  #78 (line in Coconut source)



        if _coconut_match_check_0 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toConstr:', _coconut_match_args)  #64 (line in Coconut source)




def _data_constr(cls: T.Any) -> Constr:  #81 (line in Coconut source)
    """The constructor of a data type, or one variant of a union."""  #82 (line in Coconut source)
    return Constr(cls.__name__, _canonical(cls), tuple(cls._fields))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data_constr)  #81 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def dataTypeOf(x: T.Any) -> DataType:  #86 (line in Coconut source)
    """
    dataTypeOf :: Data a => a -> DataType
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of((constrType))(toConstr(x))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dataTypeOf)  #86 (line in Coconut source)


def constrType(con: Constr) -> DataType:  #93 (line in Coconut source)
    """
    constrType :: Constr -> DataType
    """  #96 (line in Coconut source)
    return DataType(getattr(con.conType, "__name__", repr(con.conType)), con.conType)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrType)  #93 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def dataTypeConstrs(tp: DataType) -> T.List[Constr]:  #100 (line in Coconut source)
        """
    dataTypeConstrs :: DataType -> [Constr]
    -- the constructors of a data type or a union, in order
    """  #100 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #100 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(tp: DataType) -> None:  #100 (line in Coconut source)
        if _coconut.isinstance(tp, DataType):  #100 (line in Coconut source)
            pass  #100 (line in Coconut source)
        else:  #100 (line in Coconut source)
            _coconut.match_must_be_total(tp)  #100 (line in Coconut source)

else:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    @_coconut_match_params('1 tp', {"tp": 'DataType', "return": 'T.List[Constr]'})  #104 (line in Coconut source)
    def dataTypeConstrs(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
        """
    dataTypeConstrs :: DataType -> [Constr]
    -- the constructors of a data type or a union, in order
    """  #100 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #100 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #100 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #100 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #100 (line in Coconut source)
        if not _coconut_match_check_1:  #106 (line in Coconut source)
            if not TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut_match_args_len == 1)  #106 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], DataType)):  #106 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #106 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #106 (line in Coconut source)
                if TYPE_CHECKING:  #106 (line in Coconut source)
                    tycon = _coconut_sentinel  #106 (line in Coconut source)
                if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #106 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, DataType):  #106 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, DataType, 'DataType', 2)  #106 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #106 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_9[1]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_1 = True  #106 (line in Coconut source)
                if _coconut_match_check_1:  #106 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #106 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #106 (line in Coconut source)
                if _coconut_match_check_1 and not (tycon is bool):  #106 (line in Coconut source)
                    _coconut_match_check_1 = False  #106 (line in Coconut source)

            if _coconut_match_check_1:  #106 (line in Coconut source)

                    if TYPE_CHECKING:  #106 (line in Coconut source)
                        assert tycon is bool  #106 (line in Coconut source)
                    return [Constr("False", bool), Constr("True", bool)]  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], DataType)):  #107 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #107 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #107 (line in Coconut source)
                if TYPE_CHECKING:  #107 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #107 (line in Coconut source)
                    tycon = _coconut_sentinel  #107 (line in Coconut source)
                if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, DataType):  #107 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, DataType, 'DataType', 2)  #107 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #107 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_11[1]  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_1 = True  #107 (line in Coconut source)
                if _coconut_match_check_1:  #107 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #107 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #107 (line in Coconut source)
                if _coconut_match_check_1 and not (tycon is list):  #107 (line in Coconut source)
                    _coconut_match_check_1 = False  #107 (line in Coconut source)

            if _coconut_match_check_1:  #107 (line in Coconut source)

                    if TYPE_CHECKING:  #107 (line in Coconut source)
                        assert tycon is list  #107 (line in Coconut source)
                    return [Constr("[]", list), Constr("(:)", list)]  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], DataType)):  #108 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #108 (line in Coconut source)
                if TYPE_CHECKING:  #108 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                    tycon = _coconut_sentinel  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, DataType):  #108 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, DataType, 'DataType', 2)  #108 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #108 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_13[1]  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_1 = True  #108 (line in Coconut source)
                if _coconut_match_check_1:  #108 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #108 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #108 (line in Coconut source)
                if _coconut_match_check_1 and not ((isinstance)(tycon, type) and _union_variants(tycon)):  #108 (line in Coconut source)
                    _coconut_match_check_1 = False  #108 (line in Coconut source)

            if _coconut_match_check_1:  #108 (line in Coconut source)

                    if TYPE_CHECKING:  #108 (line in Coconut source)
                        assert (isinstance)(tycon, type) and _union_variants(tycon)  #108 (line in Coconut source)
                    return [_data_constr(cls) for cls in _union_variants(tycon)]  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], DataType)):  #110 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #110 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #110 (line in Coconut source)
                if TYPE_CHECKING:  #110 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                    tycon = _coconut_sentinel  #110 (line in Coconut source)
                if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #110 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, DataType):  #110 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, DataType, 'DataType', 2)  #110 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #110 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_15[1]  #110 (line in Coconut source)
                            if not _coconut_match_kwargs:  #110 (line in Coconut source)
                                _coconut_match_check_1 = True  #110 (line in Coconut source)
                if _coconut_match_check_1:  #110 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #110 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #110 (line in Coconut source)
                if _coconut_match_check_1 and not (hasattr(tycon, "_fields")):  #110 (line in Coconut source)
                    _coconut_match_check_1 = False  #110 (line in Coconut source)

            if _coconut_match_check_1:  #110 (line in Coconut source)

                    if TYPE_CHECKING:  #110 (line in Coconut source)
                        assert hasattr(tycon, "_fields")  #110 (line in Coconut source)
                    return [_data_constr(tycon),]  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #111 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 and (_coconut.isinstance(_coconut_match_args[0], DataType)):  #111 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #111 (line in Coconut source)
                if TYPE_CHECKING:  #111 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                    name = _coconut_sentinel  #111 (line in Coconut source)
                if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, DataType):  #111 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, DataType, 'DataType', 2)  #111 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #111 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_17[0]  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_1 = True  #111 (line in Coconut source)
                if _coconut_match_check_1:  #111 (line in Coconut source)
                    if _coconut_match_set_name_name is not _coconut_sentinel:  #111 (line in Coconut source)
                        name = _coconut_match_set_name_name  #111 (line in Coconut source)

            if _coconut_match_check_1:  #111 (line in Coconut source)

                    return _coconut_tail_call_of(error)("Data.Data.dataTypeConstrs is not supported for {_coconut_format_0}, as it is not an algebraic data type.".format(_coconut_format_0=(name)))  #111 (line in Coconut source)



        if _coconut_match_check_1 is False:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def dataTypeConstrs:', _coconut_match_args)  #100 (line in Coconut source)




def showConstr(con: Constr) -> str:  #116 (line in Coconut source)
    """
    showConstr :: Constr -> String
    """  #119 (line in Coconut source)
    return con.conString  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showConstr)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def readConstr(tp: DataType, name: str) -> Maybe[Constr]:  #123 (line in Coconut source)
    """
    readConstr :: DataType -> String -> Maybe Constr
    -- the constructor of tp called name
    """  #127 (line in Coconut source)
    if (found := next((con for con in dataTypeConstrs(tp) if con.conString == name), None)) is not None:  #128 (line in Coconut source)
        return _coconut_tail_call_of(Just)(found)  #128 (line in Coconut source)
    return nothing  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readConstr)  #123 (line in Coconut source)


def constrFields(con: Constr) -> T.List[str]:  #133 (line in Coconut source)
    """
    constrFields :: Constr -> [String]
    """  #136 (line in Coconut source)
    return list(con.conFields)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrFields)  #133 (line in Coconut source)


def constrFixity(con: Constr) -> Fixity:  #140 (line in Coconut source)
    """
    constrFixity :: Constr -> Fixity
    """  #143 (line in Coconut source)
    return Infix() if con.conString == "(:)" else Prefix()  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrFixity)  #140 (line in Coconut source)


def constrIndex(con: Constr) -> int:  #147 (line in Coconut source)
    """
    constrIndex :: Constr -> ConIndex
    -- the position of a constructor in its type, from 1
    """  #151 (line in Coconut source)
    return dataTypeConstrs(constrType(con)).index(con) + 1  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constrIndex)  #147 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def indexConstr(tp: DataType, n: int) -> Constr:  #155 (line in Coconut source)
    """
    indexConstr :: DataType -> ConIndex -> Constr
    """  #158 (line in Coconut source)
    if 1 <= n <= maxConstrIndex(tp):  #159 (line in Coconut source)
        return dataTypeConstrs(tp)[n - 1]  #159 (line in Coconut source)
    return _coconut_tail_call_of(error)("Data.Data.indexConstr: datatype {_coconut_format_0} has no constructor {_coconut_format_1}.".format(_coconut_format_0=(tp.dataTypeName), _coconut_format_1=(n)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexConstr)  #155 (line in Coconut source)


def maxConstrIndex(tp: DataType) -> int:  #164 (line in Coconut source)
    """
    maxConstrIndex :: DataType -> ConIndex
    """  #167 (line in Coconut source)
    return len(dataTypeConstrs(tp))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxConstrIndex)  #164 (line in Coconut source)


def isAlgType(tp: DataType) -> bool:  #171 (line in Coconut source)
    """
    isAlgType :: DataType -> Bool
    -- whether tp has constructors to list
    """  #175 (line in Coconut source)
    return safe_call(dataTypeConstrs, tp).error is None  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAlgType)  #171 (line in Coconut source)


if TYPE_CHECKING:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    def fromConstrB(make: _coconut.typing.Callable[[], T.Any], con: Constr) -> T.Any:  #179 (line in Coconut source)
        """
    fromConstrB :: Data a => (forall d. Data d => d) -> Constr -> a
    -- a value made with con, calling make (with no arguments) for each field
    """  #179 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #179 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(make: _coconut.typing.Callable[[], T.Any], con: Constr) -> None:  #179 (line in Coconut source)
        if _coconut.isinstance(con, Constr):  #179 (line in Coconut source)
            pass  #179 (line in Coconut source)
        else:  #179 (line in Coconut source)
            _coconut.match_must_be_total(con)  #179 (line in Coconut source)

else:  #179 (line in Coconut source)
    @_coconut_tco  #179 (line in Coconut source)
    @_coconut_match_params('2 make, con', {"make": '_coconut.typing.Callable[[], T.Any]', "con": 'Constr', "return": 'T.Any'})  #183 (line in Coconut source)
    def fromConstrB(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #179 (line in Coconut source)
        """
    fromConstrB :: Data a => (forall d. Data d => d) -> Constr -> a
    -- a value made with con, calling make (with no arguments) for each field
    """  #179 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #179 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #179 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #179 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #179 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #179 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #179 (line in Coconut source)
        if not _coconut_match_check_2:  #185 (line in Coconut source)
            if not TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut_match_args_len == 2)  #185 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[1], Constr)):  #185 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
                _coconut_match_temp_18 = False  #185 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #185 (line in Coconut source)
                if TYPE_CHECKING:  #185 (line in Coconut source)
                    value = _coconut_sentinel  #185 (line in Coconut source)
                if _coconut_match_args_len == 2:  #185 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #185 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Constr):  #185 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, Constr, 'Constr', 4)  #185 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #185 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_20[2]  #185 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_20[3]  #185 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_21, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 0):  #185 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)  #185 (line in Coconut source)
                                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                                    _coconut_match_check_2 = True  #185 (line in Coconut source)
                if _coconut_match_check_2:  #185 (line in Coconut source)
                    if _coconut_match_set_name_value is not _coconut_sentinel:  #185 (line in Coconut source)
                        value = _coconut_match_set_name_value  #185 (line in Coconut source)
                if _coconut_match_check_2 and not (value is not None):  #185 (line in Coconut source)
                    _coconut_match_check_2 = False  #185 (line in Coconut source)
                if _coconut_match_check_2 and (_coconut_match_temp_18):  #185 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def fromConstrB:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #185 (line in Coconut source)

            if _coconut_match_check_2:  #185 (line in Coconut source)

                    if TYPE_CHECKING:  #185 (line in Coconut source)
                        assert value is not None  #185 (line in Coconut source)
                    return value  #185 (line in Coconut source)

        if not _coconut_match_check_2:  #186 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[1], Constr)):  #186 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #186 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #186 (line in Coconut source)
                if TYPE_CHECKING:  #186 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #186 (line in Coconut source)
                    name = _coconut_sentinel  #186 (line in Coconut source)
                    tp = _coconut_sentinel  #186 (line in Coconut source)
                if _coconut_match_args_len == 2:  #186 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #186 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Constr):  #186 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, Constr, 'Constr', 4)  #186 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #186 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_23[0]  #186 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_23[1]  #186 (line in Coconut source)
                            if not _coconut_match_kwargs:  #186 (line in Coconut source)
                                _coconut_match_check_2 = True  #186 (line in Coconut source)
                if _coconut_match_check_2:  #186 (line in Coconut source)
                    if _coconut_match_set_name_name is not _coconut_sentinel:  #186 (line in Coconut source)
                        name = _coconut_match_set_name_name  #186 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #186 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #186 (line in Coconut source)
                if _coconut_match_check_2 and not (tp is bool):  #186 (line in Coconut source)
                    _coconut_match_check_2 = False  #186 (line in Coconut source)

            if _coconut_match_check_2:  #186 (line in Coconut source)

                    if TYPE_CHECKING:  #186 (line in Coconut source)
                        assert tp is bool  #186 (line in Coconut source)
                    return name == "True"  #186 (line in Coconut source)

        if not _coconut_match_check_2:  #187 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[1], Constr)):  #187 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #187 (line in Coconut source)
                if TYPE_CHECKING:  #187 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #187 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_sentinel  #187 (line in Coconut source)
                    tp = _coconut_sentinel  #187 (line in Coconut source)
                if _coconut_match_args_len == 2:  #187 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1]  #187 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, Constr):  #187 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_25, Constr, 'Constr', 4)  #187 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #187 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_24[1]  #187 (line in Coconut source)
                            if not _coconut_match_kwargs:  #187 (line in Coconut source)
                                _coconut_match_check_2 = True  #187 (line in Coconut source)
                if _coconut_match_check_2:  #187 (line in Coconut source)
                    _coconut_match_check_2 = False  #187 (line in Coconut source)
                    if not _coconut_match_check_2:  #187 (line in Coconut source)
                        if _coconut_match_temp_24[0] == "()":  #187 (line in Coconut source)
                            _coconut_match_check_2 = True  #187 (line in Coconut source)

                    if not _coconut_match_check_2:  #187 (line in Coconut source)
                        if _coconut_match_temp_24[0] == "[]":  #187 (line in Coconut source)
                            _coconut_match_check_2 = True  #187 (line in Coconut source)


                if _coconut_match_check_2:  #187 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #187 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #187 (line in Coconut source)

            if _coconut_match_check_2:  #187 (line in Coconut source)

                    if tp is not type(None):  #187 (line in Coconut source)
                        return _coconut_tail_call_of(tp)()  #187 (line in Coconut source)
                    return None  #187 (line in Coconut source)

        if not _coconut_match_check_2:  #188 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 and (_coconut.isinstance(_coconut_match_args[1], Constr)):  #188 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #188 (line in Coconut source)
                _coconut_match_set_name_make = _coconut_sentinel  #188 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #188 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #188 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_sentinel  #188 (line in Coconut source)
                if TYPE_CHECKING:  #188 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #188 (line in Coconut source)
                    make = _coconut_sentinel  #188 (line in Coconut source)
                    name = _coconut_sentinel  #188 (line in Coconut source)
                    tp = _coconut_sentinel  #188 (line in Coconut source)
                    fields = _coconut_sentinel  #188 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("make" not in _coconut_match_kwargs):  #188 (line in Coconut source)
                    _coconut_match_set_name_make = _coconut_match_args[0]  #188 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #188 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Constr):  #188 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, Constr, 'Constr', 4)  #188 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #188 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_27[0]  #188 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_27[1]  #188 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_27[2]  #188 (line in Coconut source)
                            if not _coconut_match_kwargs:  #188 (line in Coconut source)
                                _coconut_match_check_2 = True  #188 (line in Coconut source)
                if _coconut_match_check_2:  #188 (line in Coconut source)
                    if _coconut_match_set_name_make is not _coconut_sentinel:  #188 (line in Coconut source)
                        make = _coconut_match_set_name_make  #188 (line in Coconut source)
                    if _coconut_match_set_name_name is not _coconut_sentinel:  #188 (line in Coconut source)
                        name = _coconut_match_set_name_name  #188 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #188 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #188 (line in Coconut source)
                    if _coconut_match_set_name_fields is not _coconut_sentinel:  #188 (line in Coconut source)
                        fields = _coconut_match_set_name_fields  #188 (line in Coconut source)

            if _coconut_match_check_2:  #188 (line in Coconut source)

                    return _coconut_tail_call_of(_class_of(name, tp))(*[make() for _ in fields])  #189 (line in Coconut source)



        if _coconut_match_check_2 is False:  #179 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromConstrB:', _coconut_match_args)  #179 (line in Coconut source)




def _class_of(name: str, tycon: T.Any) -> T.Any:  #192 (line in Coconut source)
    return next((cls for cls in _union_variants(tycon) if cls.__name__ == name), tycon)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_class_of)  #192 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def fromConstr(con: Constr) -> T.Any:  #196 (line in Coconut source)
    """
    fromConstr :: Data a => Constr -> a
    -- the value made with a constructor that has no fields
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(fromConstrB)(lambda: error("Data.Data.fromConstr"), con)  #201 (line in Coconut source)


# Children:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromConstr)  #196 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #207 (line in Coconut source)
def gmapQ(func: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_0], x: T.Any) -> T.List[_coconut_typevar_R_0]:  #207 (line in Coconut source)
    """
    gmapQ :: Data a => (forall d. Data d => d -> u) -> a -> [u]
    -- func of each immediate child of x
    """  #211 (line in Coconut source)
    if (defines)(x, "__gmapQ__"):  #212 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__gmapQ__"))(func)  #212 (line in Coconut source)
    return [func(child) for child in _children(x)]  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapQ)  #207 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def _children(x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #215 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Iterable[T.Any]'})  #216 (line in Coconut source)
    def _children(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #215 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #215 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #215 (line in Coconut source)
        if TYPE_CHECKING:  #215 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #215 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #215 (line in Coconut source)
        if not _coconut_match_check_3:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                x = _coconut_sentinel  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #217 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_28  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_3 = True  #217 (line in Coconut source)
            if _coconut_match_check_3:  #217 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #217 (line in Coconut source)
                    x = _coconut_match_set_name_x  #217 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_data(x) or _is_plain_tuple(x)):  #217 (line in Coconut source)
                _coconut_match_check_3 = False  #217 (line in Coconut source)

            if _coconut_match_check_3:  #217 (line in Coconut source)

                    if TYPE_CHECKING:  #217 (line in Coconut source)
                        assert _is_data(x) or _is_plain_tuple(x)  #217 (line in Coconut source)
                    return _coconut_tail_call_of(tuple.__iter__)(x)  #217 (line in Coconut source)

        if not _coconut_match_check_3:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #218 (line in Coconut source)
                x = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #218 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, (list, _Set)):  #218 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_3 = True  #218 (line in Coconut source)
            if _coconut_match_check_3:  #218 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #218 (line in Coconut source)
                    x = _coconut_match_set_name_x  #218 (line in Coconut source)

            if _coconut_match_check_3:  #218 (line in Coconut source)

                    return x  #218 (line in Coconut source)

        if not _coconut_match_check_3:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #219 (line in Coconut source)
                x = _coconut_sentinel  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #219 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_30, _Mapping):  #219 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  #219 (line in Coconut source)
                        _coconut_match_check_3 = True  #219 (line in Coconut source)
            if _coconut_match_check_3:  #219 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #219 (line in Coconut source)
                    x = _coconut_match_set_name_x  #219 (line in Coconut source)

            if _coconut_match_check_3:  #219 (line in Coconut source)

                    return _coconut_tail_call_of(x.values)()  #219 (line in Coconut source)

        if not _coconut_match_check_3:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #220 (line in Coconut source)
            if _coconut_match_args_len == 1:  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_3 = True  #220 (line in Coconut source)

            if _coconut_match_check_3:  #220 (line in Coconut source)

                    return ()  #220 (line in Coconut source)



        if _coconut_match_check_3 is False:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _children:', _coconut_match_args)  #215 (line in Coconut source)




if TYPE_CHECKING:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    def gmapT(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #223 (line in Coconut source)
        """
    gmapT :: Data a => (forall b. Data b => b -> b) -> a -> a
    -- x with func applied to each of its immediate children
    """  #223 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #223 (line in Coconut source)
else:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    @_coconut_match_params('0 func, x', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'T.Any', "return": 'T.Any'})  #227 (line in Coconut source)
    def gmapT(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)
        """
    gmapT :: Data a => (forall b. Data b => b -> b) -> a -> a
    -- x with func applied to each of its immediate children
    """  #223 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #223 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #223 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #223 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #223 (line in Coconut source)
        if TYPE_CHECKING:  #223 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #223 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #223 (line in Coconut source)
        if not _coconut_match_check_4:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #229 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                func = _coconut_sentinel  #229 (line in Coconut source)
                x = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #229 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #229 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_31  #229 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_4 = True  #229 (line in Coconut source)
            if _coconut_match_check_4:  #229 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #229 (line in Coconut source)
                    func = _coconut_match_set_name_func  #229 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #229 (line in Coconut source)
                    x = _coconut_match_set_name_x  #229 (line in Coconut source)
            if _coconut_match_check_4 and not ((defines)(x, "__gmapT__")):  #229 (line in Coconut source)
                _coconut_match_check_4 = False  #229 (line in Coconut source)

            if _coconut_match_check_4:  #229 (line in Coconut source)

                    if TYPE_CHECKING:  #229 (line in Coconut source)
                        assert (defines)(x, "__gmapT__")  #229 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__gmapT__"))(func)  #229 (line in Coconut source)

        if not _coconut_match_check_4:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #230 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #230 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                func = _coconut_sentinel  #230 (line in Coconut source)
                x = _coconut_sentinel  #230 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #230 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #230 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_33  #230 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_34  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_4 = True  #230 (line in Coconut source)
            if _coconut_match_check_4:  #230 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #230 (line in Coconut source)
                    func = _coconut_match_set_name_func  #230 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #230 (line in Coconut source)
                    x = _coconut_match_set_name_x  #230 (line in Coconut source)

            if _coconut_match_check_4:  #230 (line in Coconut source)

                    return _coconut_tail_call_of(_with_children)(x, [func(child) for child in _children(x)])  #230 (line in Coconut source)



        if _coconut_match_check_4 is False:  #223 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gmapT:', _coconut_match_args)  #223 (line in Coconut source)




if TYPE_CHECKING:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def _with_children(x: T.Any, children: _coconut.typing.Sequence[T.Any]) -> T.Any:  #233 (line in Coconut source)
        """x with its children replaced (x itself if they're the same, so that traversals share what they don't change)."""  #233 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #233 (line in Coconut source)
else:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    @_coconut_match_params('0 x, children', {"x": 'T.Any', "children": '_coconut.typing.Sequence[T.Any]', "return": 'T.Any'})  #234 (line in Coconut source)
    def _with_children(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)
        """x with its children replaced (x itself if they're the same, so that traversals share what they don't change)."""  #233 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #233 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #233 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #233 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #233 (line in Coconut source)
        if not _coconut_match_check_5:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #236 (line in Coconut source)
            _coconut_match_set_name_children = _coconut_sentinel  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                x = _coconut_sentinel  #236 (line in Coconut source)
                children = _coconut_sentinel  #236 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("children" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #236 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("children")  #236 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  #236 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_36  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_5 = True  #236 (line in Coconut source)
            if _coconut_match_check_5:  #236 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #236 (line in Coconut source)
                    x = _coconut_match_set_name_x  #236 (line in Coconut source)
                if _coconut_match_set_name_children is not _coconut_sentinel:  #236 (line in Coconut source)
                    children = _coconut_match_set_name_children  #236 (line in Coconut source)
            if _coconut_match_check_5 and not (all((new is old for new, old in zip(children, _children(x))))):  #236 (line in Coconut source)
                _coconut_match_check_5 = False  #236 (line in Coconut source)

            if _coconut_match_check_5:  #236 (line in Coconut source)

                    if TYPE_CHECKING:  #236 (line in Coconut source)
                        assert all((new is old for new, old in zip(children, _children(x))))  #236 (line in Coconut source)
                    return x  #236 (line in Coconut source)

        if not _coconut_match_check_5:  #237 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #237 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #237 (line in Coconut source)
            _coconut_match_set_name_children = _coconut_sentinel  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #237 (line in Coconut source)
                x = _coconut_sentinel  #237 (line in Coconut source)
                children = _coconut_sentinel  #237 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("children" in _coconut_match_kwargs)):  #237 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #237 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("children")  #237 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  #237 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_38  #237 (line in Coconut source)
                if not _coconut_match_kwargs:  #237 (line in Coconut source)
                    _coconut_match_check_5 = True  #237 (line in Coconut source)
            if _coconut_match_check_5:  #237 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #237 (line in Coconut source)
                    x = _coconut_match_set_name_x  #237 (line in Coconut source)
                if _coconut_match_set_name_children is not _coconut_sentinel:  #237 (line in Coconut source)
                    children = _coconut_match_set_name_children  #237 (line in Coconut source)
            if _coconut_match_check_5 and not (_is_data(x)):  #237 (line in Coconut source)
                _coconut_match_check_5 = False  #237 (line in Coconut source)

            if _coconut_match_check_5:  #237 (line in Coconut source)

                    if TYPE_CHECKING:  #237 (line in Coconut source)
                        assert _is_data(x)  #237 (line in Coconut source)
                    return makedata(type(x), *children)  #237 (line in Coconut source)

        if not _coconut_match_check_5:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #238 (line in Coconut source)
            _coconut_match_set_name_children = _coconut_sentinel  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #238 (line in Coconut source)
                x = _coconut_sentinel  #238 (line in Coconut source)
                children = _coconut_sentinel  #238 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("children" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #238 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("children")  #238 (line in Coconut source)
                if (_is_plain_tuple)(_coconut_match_temp_39):  #238 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_39  #238 (line in Coconut source)
                    _coconut_match_set_name_children = _coconut_match_temp_40  #238 (line in Coconut source)
                    if not _coconut_match_kwargs:  #238 (line in Coconut source)
                        _coconut_match_check_5 = True  #238 (line in Coconut source)
            if _coconut_match_check_5:  #238 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #238 (line in Coconut source)
                    x = _coconut_match_set_name_x  #238 (line in Coconut source)
                if _coconut_match_set_name_children is not _coconut_sentinel:  #238 (line in Coconut source)
                    children = _coconut_match_set_name_children  #238 (line in Coconut source)

            if _coconut_match_check_5:  #238 (line in Coconut source)

                    return tuple(children)  #238 (line in Coconut source)

        if not _coconut_match_check_5:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #239 (line in Coconut source)
            _coconut_match_set_name_children = _coconut_sentinel  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #239 (line in Coconut source)
                x = _coconut_sentinel  #239 (line in Coconut source)
                children = _coconut_sentinel  #239 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("children" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #239 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("children")  #239 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_41, _Mapping):  #239 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_41  #239 (line in Coconut source)
                    _coconut_match_set_name_children = _coconut_match_temp_42  #239 (line in Coconut source)
                    if not _coconut_match_kwargs:  #239 (line in Coconut source)
                        _coconut_match_check_5 = True  #239 (line in Coconut source)
            if _coconut_match_check_5:  #239 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #239 (line in Coconut source)
                    x = _coconut_match_set_name_x  #239 (line in Coconut source)
                if _coconut_match_set_name_children is not _coconut_sentinel:  #239 (line in Coconut source)
                    children = _coconut_match_set_name_children  #239 (line in Coconut source)

            if _coconut_match_check_5:  #239 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(zip(x, children))  #239 (line in Coconut source)

        if not _coconut_match_check_5:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #240 (line in Coconut source)
            _coconut_match_set_name_children = _coconut_sentinel  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #240 (line in Coconut source)
                x = _coconut_sentinel  #240 (line in Coconut source)
                children = _coconut_sentinel  #240 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("children" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #240 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("children")  #240 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_43  #240 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_44  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_5 = True  #240 (line in Coconut source)
            if _coconut_match_check_5:  #240 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #240 (line in Coconut source)
                    x = _coconut_match_set_name_x  #240 (line in Coconut source)
                if _coconut_match_set_name_children is not _coconut_sentinel:  #240 (line in Coconut source)
                    children = _coconut_match_set_name_children  #240 (line in Coconut source)

            if _coconut_match_check_5:  #240 (line in Coconut source)

                    return _coconut_tail_call_of(type(x))(children)  #240 (line in Coconut source)



        if _coconut_match_check_5 is False:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_children:', _coconut_match_args)  #233 (line in Coconut source)




@_coconut_tco  #243 (line in Coconut source)
def gmapM(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #243 (line in Coconut source)
    """
    gmapM :: (Data a, Monad m) => (forall d. Data d => d -> m d) -> a -> m a
    -- gmapT with effects, from left to right
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut_partial(_with_children, x), traverse(func, list(_children(x))))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapM)  #243 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #251 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #251 (line in Coconut source)

def gmapQl(op: _coconut.typing.Callable[[_coconut_typevar_A_0, _coconut_typevar_R_1], _coconut_typevar_A_0], init: _coconut_typevar_A_0, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_1], x: T.Any) -> _coconut_typevar_A_0:  #251 (line in Coconut source)
    """
    gmapQl :: Data a => (r -> r' -> r) -> r -> (forall d. Data d => d -> r') -> a -> r
    """  #254 (line in Coconut source)
    return reduce(op, gmapQ(func, x), init)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapQl)  #251 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #258 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #258 (line in Coconut source)

def gmapQr(op: _coconut.typing.Callable[[_coconut_typevar_R_2, _coconut_typevar_A_1], _coconut_typevar_A_1], init: _coconut_typevar_A_1, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_2], x: T.Any) -> _coconut_typevar_A_1:  #258 (line in Coconut source)
    """
    gmapQr :: Data a => (r' -> r -> r) -> r -> (forall d. Data d => d -> r') -> a -> r
    """  #261 (line in Coconut source)
    return reduce(lambda acc, r: op(r, acc), reversed(gmapQ(func, x)), init)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapQr)  #258 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #265 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def gmapQi(i: int, func: _coconut.typing.Callable[[T.Any], _coconut_typevar_R_3], x: T.Any) -> _coconut_typevar_R_3:  #265 (line in Coconut source)
    """
    gmapQi :: Data a => Int -> (forall d. Data d => d -> u) -> a -> u
    -- func of x's child number i, from 0
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(func)(gmapQ(ident, x)[i])  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapQi)  #265 (line in Coconut source)


def glength(x: T.Any) -> int:  #273 (line in Coconut source)
    """
    glength :: Data a => a -> Int
    -- the number of immediate children of x
    """  #277 (line in Coconut source)
    return len(gmapQ(ident, x))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(glength)  #273 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def gmapMp(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #281 (line in Coconut source)
    """
    gmapMp :: (Data a, MonadPlus m) => (forall d. Data d => d -> m d) -> a -> m a
    -- gmapM that keeps the children that func fails for, but fails if it
    --  does for all of them
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(_gmap_some)(False, func, x)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapMp)  #281 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def gmapMo(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #290 (line in Coconut source)
    """
    gmapMo :: (Data a, MonadPlus m) => (forall d. Data d => d -> m d) -> a -> m a
    -- transforms only the first child that func doesn't fail for
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(_gmap_some)(True, func, x)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gmapMo)  #290 (line in Coconut source)


def _gmap_some(only_one: bool, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #298 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    def _coconut_where_step_0(_coconut_where_acc_0: (_coconut.typing.Tuple[T.List[T.Any], bool]), _coconut_where_child_0: T.Any) -> T.Any:  #302 (line in Coconut source)
        _coconut_where_done_0, _coconut_where_found_0 = _coconut_where_acc_0  #303 (line in Coconut source)
        _coconut_where_kept_0 = pure((_coconut_where_done_0 + [_coconut_where_child_0,], _coconut_where_found_0))  #304 (line in Coconut source)
        if only_one and _coconut_where_found_0:  #305 (line in Coconut source)
            return _coconut_where_kept_0  #305 (line in Coconut source)
        return _coconut_tail_call_of((alt))(((fmap)(lambda new: (_coconut_where_done_0 + [new,], True), func(_coconut_where_child_0))), _coconut_where_kept_0)  #305 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, {"_coconut": lambda: _coconut, "T": lambda: T, "bool": lambda: bool})  #302 (line in Coconut source)


    @_coconut_tco  #308 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #308 (line in Coconut source)
    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)
        _coconut_match_check_6 = False  #308 (line in Coconut source)
        _coconut_match_temp_45 = False  #308 (line in Coconut source)
        _coconut_match_set_name_children = _coconut_sentinel  #308 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #308 (line in Coconut source)
        if TYPE_CHECKING:  #308 (line in Coconut source)
            children = _coconut_sentinel  #308 (line in Coconut source)
            _coconut_where_found_0 = _coconut_sentinel  #308 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #308 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #308 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #308 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
        if _coconut_match_args_len == 1:  #308 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_args[0]  #308 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_46, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 2):  #308 (line in Coconut source)
                _coconut_match_temp_45 = _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)  #308 (line in Coconut source)
                _coconut_match_set_name_children = _coconut_match_temp_46[0]  #308 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_46[1]  #308 (line in Coconut source)
                if not _coconut_match_kwargs:  #308 (line in Coconut source)
                    _coconut_match_check_6 = True  #308 (line in Coconut source)
        if _coconut_match_check_6:  #308 (line in Coconut source)
            if _coconut_match_set_name_children is not _coconut_sentinel:  #308 (line in Coconut source)
                children = _coconut_match_set_name_children  #308 (line in Coconut source)
            if _coconut_match_set_name_found is not _coconut_sentinel:  #308 (line in Coconut source)
                _coconut_where_found_0 = _coconut_match_set_name_found  #308 (line in Coconut source)
        if _coconut_match_check_6 and (_coconut_match_temp_45):  #308 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((children, found)) => pure(_with_children(x, children)) if found else empty\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)
        if _coconut_match_check_6 is False:  #308 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((children, found)) => pure(_with_children(x, children)) if found else empty', _coconut_match_args)  #308 (line in Coconut source)
        if _coconut_where_found_0:  #308 (line in Coconut source)
            return _coconut_tail_call_of(pure)(_with_children(x, children))  #308 (line in Coconut source)
        return empty  #308 (line in Coconut source)

    return (bind)(foldlM(_coconut_where_step_0, ([], False), _children(x)), (_coconut_lambda_0))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gmap_some)  #298 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _collect(n: int, build: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any], args: T.Tuple[T.Any, ...]=()) -> T.Any:  #308 (line in Coconut source)
    """A curried function of n arguments (or if n is 0, a value) that calls build with a list of them."""  #309 (line in Coconut source)
    if len(args) == n:  #310 (line in Coconut source)
        return _coconut_tail_call_of(build)(args)  #310 (line in Coconut source)
    return (lambda arg: _collect(n, build, (*args, arg)))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #308 (line in Coconut source)


def gfoldl(k: _coconut.typing.Callable[[T.Any, T.Any], T.Any], z: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #313 (line in Coconut source)
    """
    gfoldl :: Data a => (forall d b. Data d => c (d -> b) -> d -> c b) -> (forall g. g -> c g) -> a -> c a
    -- folds over x as its (curried) constructor applied to its children,
    --  replacing each application with k and the constructor with z of it
    """  #318 (line in Coconut source)
    _coconut_where_children_0 = list(_children(x))  #320 (line in Coconut source)


    return reduce(k, _coconut_where_children_0, z(_collect(len(_coconut_where_children_0), _coconut_partial(_with_children, x))))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfoldl)  #313 (line in Coconut source)


def gunfold(k: _coconut.typing.Callable[[T.Any], T.Any], z: _coconut.typing.Callable[[T.Any], T.Any], con: Constr) -> T.Any:  #323 (line in Coconut source)
    """
    gunfold :: Data a => (forall b r. Data b => c (b -> r) -> c r) -> (forall r. r -> c r) -> Constr -> c a
    -- builds a value made with con: k gives each argument to the (curried)
    --  constructor that z is called with
    """  #328 (line in Coconut source)
    return reduce(lambda acc, _: k(acc), con.conFields, z(_collect(len(con.conFields), lambda args: _build(con, args))))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gunfold)  #323 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def _build(con: Constr, args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #332 (line in Coconut source)
    return _coconut_tail_call_of(fromConstrB)(iter(args).__next__, con)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build)  #332 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def fromConstrM(make: T.Any, con: Constr) -> T.Any:  #336 (line in Coconut source)
    """
    fromConstrM :: (Monad m, Data a) => (forall d. Data d => m d) -> Constr -> m a
    -- fromConstrB, running the action make for each field
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(gunfold)(lambda m: (bind)(m, (lambda f: (fmap)(f, make))), pure, con)  #341 (line in Coconut source)


# Representations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromConstrM)  #336 (line in Coconut source)


class _coconut_union_ConstrRep(_coconut.union_base):  #347 (line in Coconut source)
    """
    data ConstrRep = AlgConstr ConIndex | IntConstr Integer | FloatConstr Rational | CharConstr Char
    """  #350 (line in Coconut source)
    __slots__ = ()  #347 (line in Coconut source)
    if TYPE_CHECKING:  #347 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlgConstr], _coconut.typing.Type[IntConstr], _coconut.typing.Type[FloatConstr], _coconut.typing.Type[CharConstr]], ...]]'  #347 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ConstrRep]]'  #347 (line in Coconut source)
    else:  #347 (line in Coconut source)
        _coconut_union_variants = ('AlgConstr', 'IntConstr', 'FloatConstr', 'CharConstr')  #347 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ConstrRep'))(_coconut_union_ConstrRep)  #347 (line in Coconut source)
class AlgConstr(_coconut_union_ConstrRep, _coconut.typing.NamedTuple("AlgConstr", [("index", 'int')]), _coconut.union_variant):  #351 (line in Coconut source)
    __slots__ = ()  #351 (line in Coconut source)
    _coconut_is_data = True  #351 (line in Coconut source)
    __match_args__ = ('index',)  #351 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #351 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #351 (line in Coconut source)
    def __eq__(self, other):  #351 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #351 (line in Coconut source)
    def __hash__(self):  #351 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #351 (line in Coconut source)
    if not TYPE_CHECKING:  #351 (line in Coconut source)
        index: int  #351 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #351 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #351 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #351 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #351 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #351 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #351 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #351 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #351 (line in Coconut source)
class IntConstr(_coconut_union_ConstrRep, _coconut.typing.NamedTuple("IntConstr", [("int_value", 'int')]), _coconut.union_variant):  #352 (line in Coconut source)
    __slots__ = ()  #352 (line in Coconut source)
    _coconut_is_data = True  #352 (line in Coconut source)
    __match_args__ = ('int_value',)  #352 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #352 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #352 (line in Coconut source)
    def __eq__(self, other):  #352 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #352 (line in Coconut source)
    def __hash__(self):  #352 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #352 (line in Coconut source)
    if not TYPE_CHECKING:  #352 (line in Coconut source)
        int_value: int  #352 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #352 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #352 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #352 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #352 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #352 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (int_value,) = _coconut.data_field_getters(1)  #352 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #352 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('int_value',))  #352 (line in Coconut source)
class FloatConstr(_coconut_union_ConstrRep, _coconut.typing.NamedTuple("FloatConstr", [("float_value", 'T.Any')]), _coconut.union_variant):  #353 (line in Coconut source)
    __slots__ = ()  #353 (line in Coconut source)
    _coconut_is_data = True  #353 (line in Coconut source)
    __match_args__ = ('float_value',)  #353 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #353 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #353 (line in Coconut source)
    def __eq__(self, other):  #353 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #353 (line in Coconut source)
    def __hash__(self):  #353 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #353 (line in Coconut source)
    if not TYPE_CHECKING:  #353 (line in Coconut source)
        float_value: T.Any  #353 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #353 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #353 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #353 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #353 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #353 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (float_value,) = _coconut.data_field_getters(1)  #353 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #353 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('float_value',))  #353 (line in Coconut source)
class CharConstr(_coconut_union_ConstrRep, _coconut.typing.NamedTuple("CharConstr", [("char", 'str')]), _coconut.union_variant):  #354 (line in Coconut source)
    __slots__ = ()  #354 (line in Coconut source)
    _coconut_is_data = True  #354 (line in Coconut source)
    __match_args__ = ('char',)  #354 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #354 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #354 (line in Coconut source)
    def __eq__(self, other):  #354 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #354 (line in Coconut source)
    def __hash__(self):  #354 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #354 (line in Coconut source)
    if not TYPE_CHECKING:  #354 (line in Coconut source)
        char: str  #354 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #354 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #354 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #354 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #354 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #354 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (char,) = _coconut.data_field_getters(1)  #354 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #354 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('char',))  #354 (line in Coconut source)


if TYPE_CHECKING:  #347 (line in Coconut source)
    ConstrRep = AlgConstr | IntConstr | FloatConstr | CharConstr  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    _coconut_union_ConstrRep.__union_variants__ = (AlgConstr, IntConstr, FloatConstr, CharConstr)  #347 (line in Coconut source)
    _coconut_union_ConstrRep.__union__ = _coconut_union_ConstrRep  #347 (line in Coconut source)
    ConstrRep = _coconut_union_ConstrRep  #347 (line in Coconut source)

if TYPE_CHECKING:  #357 (line in Coconut source)
    def constrRep(con: Constr) -> ConstrRep:  #357 (line in Coconut source)
        """
    constrRep :: Constr -> ConstrRep
    """  #357 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #357 (line in Coconut source)
else:  #357 (line in Coconut source)
    @_coconut_match_params('0 con', {"con": 'Constr', "return": 'ConstrRep'})  #357 (line in Coconut source)
    def constrRep(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #357 (line in Coconut source)
        """
    constrRep :: Constr -> ConstrRep
    """  #357 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #357 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #357 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #357 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #357 (line in Coconut source)
        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #357 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #357 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #357 (line in Coconut source)
        if not _coconut_match_check_7:  #362 (line in Coconut source)
            if not TYPE_CHECKING:  #362 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut_match_args_len == 1)  #362 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], Constr)):  #362 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #362 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #362 (line in Coconut source)
                if TYPE_CHECKING:  #362 (line in Coconut source)
                    x = _coconut_sentinel  #362 (line in Coconut source)
                if _coconut_match_args_len == 1:  #362 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[0]  #362 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, Constr):  #362 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_match_temp_47, Constr, 'Constr', 4)  #362 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #362 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_48[3]  #362 (line in Coconut source)
                            if not _coconut_match_kwargs:  #362 (line in Coconut source)
                                _coconut_match_check_7 = True  #362 (line in Coconut source)
                if _coconut_match_check_7:  #362 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #362 (line in Coconut source)
                        x = _coconut_match_set_name_x  #362 (line in Coconut source)
                if _coconut_match_check_7 and not ((isinstance)(x, int)):  #362 (line in Coconut source)
                    _coconut_match_check_7 = False  #362 (line in Coconut source)

            if _coconut_match_check_7:  #362 (line in Coconut source)

                    if TYPE_CHECKING:  #362 (line in Coconut source)
                        assert (isinstance)(x, int)  #362 (line in Coconut source)
                    return IntConstr(x)  #362 (line in Coconut source)

        if not _coconut_match_check_7:  #363 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], Constr)):  #363 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #363 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #363 (line in Coconut source)
                if TYPE_CHECKING:  #363 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #363 (line in Coconut source)
                    x = _coconut_sentinel  #363 (line in Coconut source)
                if _coconut_match_args_len == 1:  #363 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[0]  #363 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_49, Constr):  #363 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_49, Constr, 'Constr', 4)  #363 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #363 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_50[3]  #363 (line in Coconut source)
                            if not _coconut_match_kwargs:  #363 (line in Coconut source)
                                _coconut_match_check_7 = True  #363 (line in Coconut source)
                if _coconut_match_check_7:  #363 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #363 (line in Coconut source)
                        x = _coconut_match_set_name_x  #363 (line in Coconut source)
                if _coconut_match_check_7 and not ((isinstance)(x, (float, _Fraction))):  #363 (line in Coconut source)
                    _coconut_match_check_7 = False  #363 (line in Coconut source)

            if _coconut_match_check_7:  #363 (line in Coconut source)

                    if TYPE_CHECKING:  #363 (line in Coconut source)
                        assert (isinstance)(x, (float, _Fraction))  #363 (line in Coconut source)
                    return FloatConstr(x)  #363 (line in Coconut source)

        if not _coconut_match_check_7:  #364 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 and (_coconut.isinstance(_coconut_match_args[0], Constr)):  #364 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #364 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #364 (line in Coconut source)
                if TYPE_CHECKING:  #364 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #364 (line in Coconut source)
                    x = _coconut_sentinel  #364 (line in Coconut source)
                if _coconut_match_args_len == 1:  #364 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[0]  #364 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, Constr):  #364 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_data_fields(_coconut_match_temp_51, Constr, 'Constr', 4)  #364 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #364 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_52[3]  #364 (line in Coconut source)
                            if not _coconut_match_kwargs:  #364 (line in Coconut source)
                                _coconut_match_check_7 = True  #364 (line in Coconut source)
                if _coconut_match_check_7:  #364 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #364 (line in Coconut source)
                        x = _coconut_match_set_name_x  #364 (line in Coconut source)
                if _coconut_match_check_7 and not ((isinstance)(x, str)):  #364 (line in Coconut source)
                    _coconut_match_check_7 = False  #364 (line in Coconut source)

            if _coconut_match_check_7:  #364 (line in Coconut source)

                    if TYPE_CHECKING:  #364 (line in Coconut source)
                        assert (isinstance)(x, str)  #364 (line in Coconut source)
                    return CharConstr(x)  #364 (line in Coconut source)

        if not _coconut_match_check_7:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #365 (line in Coconut source)
            _coconut_match_set_name_con = _coconut_sentinel  #365 (line in Coconut source)
            if TYPE_CHECKING:  #365 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #365 (line in Coconut source)
                con = _coconut_sentinel  #365 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("con" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("con")  #365 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_temp_53  #365 (line in Coconut source)
                if not _coconut_match_kwargs:  #365 (line in Coconut source)
                    _coconut_match_check_7 = True  #365 (line in Coconut source)
            if _coconut_match_check_7:  #365 (line in Coconut source)
                if _coconut_match_set_name_con is not _coconut_sentinel:  #365 (line in Coconut source)
                    con = _coconut_match_set_name_con  #365 (line in Coconut source)

            if _coconut_match_check_7:  #365 (line in Coconut source)

                    return AlgConstr(constrIndex(con))  #365 (line in Coconut source)



        if _coconut_match_check_7 is False:  #357 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def constrRep:', _coconut_match_args)  #357 (line in Coconut source)




if TYPE_CHECKING:  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    def repConstr(tp: DataType, rep: ConstrRep) -> Constr:  #368 (line in Coconut source)
        """
    repConstr :: DataType -> ConstrRep -> Constr
    -- the constructor of tp that rep describes
    """  #368 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #368 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(tp: DataType, rep: ConstrRep) -> None:  #368 (line in Coconut source)
        if _coconut.isinstance(rep, AlgConstr) or _coconut.isinstance(rep, IntConstr) or _coconut.isinstance(rep, FloatConstr) or _coconut.isinstance(rep, CharConstr):  #368 (line in Coconut source)
            pass  #368 (line in Coconut source)
        else:  #368 (line in Coconut source)
            _coconut.match_must_be_total(rep)  #368 (line in Coconut source)

else:  #368 (line in Coconut source)
    @_coconut_tco  #368 (line in Coconut source)
    @_coconut_match_params('2 tp, rep', {"tp": 'DataType', "rep": 'ConstrRep', "return": 'Constr'})  #372 (line in Coconut source)
    def repConstr(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #368 (line in Coconut source)
        """
    repConstr :: DataType -> ConstrRep -> Constr
    -- the constructor of tp that rep describes
    """  #368 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #368 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #368 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #368 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #368 (line in Coconut source)
        if TYPE_CHECKING:  #368 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #368 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #368 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #368 (line in Coconut source)
        if not _coconut_match_check_8:  #374 (line in Coconut source)
            if not TYPE_CHECKING:  #374 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut_match_args_len == 2)  #374 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[1], AlgConstr)):  #374 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #374 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #374 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #374 (line in Coconut source)
                if TYPE_CHECKING:  #374 (line in Coconut source)
                    tp = _coconut_sentinel  #374 (line in Coconut source)
                    n = _coconut_sentinel  #374 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #374 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #374 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1]  #374 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_54, AlgConstr):  #374 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_data_fields(_coconut_match_temp_54, AlgConstr, 'AlgConstr', 1)  #374 (line in Coconut source)
                        if _coconut_match_temp_55 is not None:  #374 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_55[0]  #374 (line in Coconut source)
                            if not _coconut_match_kwargs:  #374 (line in Coconut source)
                                _coconut_match_check_8 = True  #374 (line in Coconut source)
                if _coconut_match_check_8:  #374 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #374 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #374 (line in Coconut source)
                    if _coconut_match_set_name_n is not _coconut_sentinel:  #374 (line in Coconut source)
                        n = _coconut_match_set_name_n  #374 (line in Coconut source)

            if _coconut_match_check_8:  #374 (line in Coconut source)

                    return _coconut_tail_call_of(indexConstr)(tp, n)  #374 (line in Coconut source)

        if not _coconut_match_check_8:  #375 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[1], IntConstr)):  #375 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #375 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #375 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #375 (line in Coconut source)
                if TYPE_CHECKING:  #375 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #375 (line in Coconut source)
                    tp = _coconut_sentinel  #375 (line in Coconut source)
                    x = _coconut_sentinel  #375 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #375 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #375 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[1]  #375 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_56, IntConstr):  #375 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_data_fields(_coconut_match_temp_56, IntConstr, 'IntConstr', 1)  #375 (line in Coconut source)
                        if _coconut_match_temp_57 is not None:  #375 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_57[0]  #375 (line in Coconut source)
                            if not _coconut_match_kwargs:  #375 (line in Coconut source)
                                _coconut_match_check_8 = True  #375 (line in Coconut source)
                if _coconut_match_check_8:  #375 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #375 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #375 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #375 (line in Coconut source)
                        x = _coconut_match_set_name_x  #375 (line in Coconut source)

            if _coconut_match_check_8:  #375 (line in Coconut source)

                    return Constr(show(x), tp.tycon, (), x)  #375 (line in Coconut source)

        if not _coconut_match_check_8:  #376 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[1], FloatConstr)):  #376 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #376 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #376 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #376 (line in Coconut source)
                if TYPE_CHECKING:  #376 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #376 (line in Coconut source)
                    tp = _coconut_sentinel  #376 (line in Coconut source)
                    x = _coconut_sentinel  #376 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #376 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #376 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1]  #376 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_58, FloatConstr):  #376 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_58, FloatConstr, 'FloatConstr', 1)  #376 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #376 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_59[0]  #376 (line in Coconut source)
                            if not _coconut_match_kwargs:  #376 (line in Coconut source)
                                _coconut_match_check_8 = True  #376 (line in Coconut source)
                if _coconut_match_check_8:  #376 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #376 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #376 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #376 (line in Coconut source)
                        x = _coconut_match_set_name_x  #376 (line in Coconut source)

            if _coconut_match_check_8:  #376 (line in Coconut source)

                    return Constr(show(x), tp.tycon, (), x)  #376 (line in Coconut source)

        if not _coconut_match_check_8:  #377 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 and (_coconut.isinstance(_coconut_match_args[1], CharConstr)):  #377 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #377 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #377 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #377 (line in Coconut source)
                if TYPE_CHECKING:  #377 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #377 (line in Coconut source)
                    tp = _coconut_sentinel  #377 (line in Coconut source)
                    x = _coconut_sentinel  #377 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #377 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #377 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[1]  #377 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_60, CharConstr):  #377 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, CharConstr, 'CharConstr', 1)  #377 (line in Coconut source)
                        if _coconut_match_temp_61 is not None:  #377 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_61[0]  #377 (line in Coconut source)
                            if not _coconut_match_kwargs:  #377 (line in Coconut source)
                                _coconut_match_check_8 = True  #377 (line in Coconut source)
                if _coconut_match_check_8:  #377 (line in Coconut source)
                    if _coconut_match_set_name_tp is not _coconut_sentinel:  #377 (line in Coconut source)
                        tp = _coconut_match_set_name_tp  #377 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #377 (line in Coconut source)
                        x = _coconut_match_set_name_x  #377 (line in Coconut source)

            if _coconut_match_check_8:  #377 (line in Coconut source)

                    return Constr(show(x), tp.tycon, (), x)  #377 (line in Coconut source)



        if _coconut_match_check_8 is False:  #368 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def repConstr:', _coconut_match_args)  #368 (line in Coconut source)




class _coconut_union_DataRep(_coconut.union_base):  #380 (line in Coconut source)
    """
    data DataRep = AlgRep [Constr] | IntRep | FloatRep | CharRep | NoRep
    """  #383 (line in Coconut source)
    __slots__ = ()  #380 (line in Coconut source)
    if TYPE_CHECKING:  #380 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlgRep], _coconut.typing.Type[IntRep], _coconut.typing.Type[FloatRep], _coconut.typing.Type[CharRep], _coconut.typing.Type[NoRep]], ...]]'  #380 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DataRep]]'  #380 (line in Coconut source)
    else:  #380 (line in Coconut source)
        _coconut_union_variants = ('AlgRep', 'IntRep', 'FloatRep', 'CharRep', 'NoRep')  #380 (line in Coconut source)
_coconut.class_named(_coconut_py_str('DataRep'))(_coconut_union_DataRep)  #380 (line in Coconut source)
class AlgRep(_coconut_union_DataRep, _coconut.typing.NamedTuple("AlgRep", [("constrs", 'T.List[Constr]')]), _coconut.union_variant):  #384 (line in Coconut source)
    __slots__ = ()  #384 (line in Coconut source)
    _coconut_is_data = True  #384 (line in Coconut source)
    __match_args__ = ('constrs',)  #384 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #384 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #384 (line in Coconut source)
    def __eq__(self, other):  #384 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #384 (line in Coconut source)
    def __hash__(self):  #384 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #384 (line in Coconut source)
    if not TYPE_CHECKING:  #384 (line in Coconut source)
        constrs: T.List[Constr]  #384 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #384 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #384 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #384 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #384 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #384 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (constrs,) = _coconut.data_field_getters(1)  #384 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #384 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('constrs',))  #384 (line in Coconut source)
class IntRep(_coconut_union_DataRep, _coconut.collections.namedtuple("IntRep", ()), _coconut.union_variant):  #385 (line in Coconut source)
    __slots__ = ()  #385 (line in Coconut source)
    _coconut_is_data = True  #385 (line in Coconut source)
    __match_args__ = ()  #385 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #385 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #385 (line in Coconut source)
    def __eq__(self, other):  #385 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #385 (line in Coconut source)
    def __hash__(self):  #385 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #385 (line in Coconut source)
    if not TYPE_CHECKING:  #385 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #385 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #385 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #385 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #385 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #385 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #385 (line in Coconut source)

class FloatRep(_coconut_union_DataRep, _coconut.collections.namedtuple("FloatRep", ()), _coconut.union_variant):  #386 (line in Coconut source)
    __slots__ = ()  #386 (line in Coconut source)
    _coconut_is_data = True  #386 (line in Coconut source)
    __match_args__ = ()  #386 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #386 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #386 (line in Coconut source)
    def __eq__(self, other):  #386 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #386 (line in Coconut source)
    def __hash__(self):  #386 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #386 (line in Coconut source)
    if not TYPE_CHECKING:  #386 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #386 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #386 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #386 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #386 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #386 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #386 (line in Coconut source)

class CharRep(_coconut_union_DataRep, _coconut.collections.namedtuple("CharRep", ()), _coconut.union_variant):  #387 (line in Coconut source)
    __slots__ = ()  #387 (line in Coconut source)
    _coconut_is_data = True  #387 (line in Coconut source)
    __match_args__ = ()  #387 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #387 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #387 (line in Coconut source)
    def __eq__(self, other):  #387 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #387 (line in Coconut source)
    def __hash__(self):  #387 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #387 (line in Coconut source)
    if not TYPE_CHECKING:  #387 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #387 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #387 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #387 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #387 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #387 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #387 (line in Coconut source)

class NoRep(_coconut_union_DataRep, _coconut.collections.namedtuple("NoRep", ()), _coconut.union_variant):  #388 (line in Coconut source)
    __slots__ = ()  #388 (line in Coconut source)
    _coconut_is_data = True  #388 (line in Coconut source)
    __match_args__ = ()  #388 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #388 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #388 (line in Coconut source)
    def __eq__(self, other):  #388 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #388 (line in Coconut source)
    def __hash__(self):  #388 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #388 (line in Coconut source)
    if not TYPE_CHECKING:  #388 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #388 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #388 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #388 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #388 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #388 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #388 (line in Coconut source)



if TYPE_CHECKING:  #380 (line in Coconut source)
    DataRep = AlgRep | IntRep | FloatRep | CharRep | NoRep  #380 (line in Coconut source)
else:  #380 (line in Coconut source)
    _coconut_union_DataRep.__union_variants__ = (AlgRep, IntRep, FloatRep, CharRep, NoRep)  #380 (line in Coconut source)
    _coconut_union_DataRep.__union__ = _coconut_union_DataRep  #380 (line in Coconut source)
    DataRep = _coconut_union_DataRep  #380 (line in Coconut source)

if TYPE_CHECKING:  #391 (line in Coconut source)
    def dataTypeRep(tp: DataType) -> DataRep:  #391 (line in Coconut source)
        """
    dataTypeRep :: DataType -> DataRep
    """  #391 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #391 (line in Coconut source)
else:  #391 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'DataType', "return": 'DataRep'})  #391 (line in Coconut source)
    def dataTypeRep(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #391 (line in Coconut source)
        """
    dataTypeRep :: DataType -> DataRep
    """  #391 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #391 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #391 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #391 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #391 (line in Coconut source)
        if TYPE_CHECKING:  #391 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #391 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #391 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #391 (line in Coconut source)
        if not _coconut_match_check_9:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #396 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_sentinel  #396 (line in Coconut source)
            if TYPE_CHECKING:  #396 (line in Coconut source)
                tp = _coconut_sentinel  #396 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #396 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_62  #396 (line in Coconut source)
                if not _coconut_match_kwargs:  #396 (line in Coconut source)
                    _coconut_match_check_9 = True  #396 (line in Coconut source)
            if _coconut_match_check_9:  #396 (line in Coconut source)
                if _coconut_match_set_name_tp is not _coconut_sentinel:  #396 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #396 (line in Coconut source)
            if _coconut_match_check_9 and not (isAlgType(tp)):  #396 (line in Coconut source)
                _coconut_match_check_9 = False  #396 (line in Coconut source)

            if _coconut_match_check_9:  #396 (line in Coconut source)

                    if TYPE_CHECKING:  #396 (line in Coconut source)
                        assert isAlgType(tp)  #396 (line in Coconut source)
                    return AlgRep(dataTypeConstrs(tp))  #396 (line in Coconut source)

        if not _coconut_match_check_9:  #397 (line in Coconut source)
            if not TYPE_CHECKING:  #397 (line in Coconut source)
                _coconut_case_fact_4 = (_coconut_match_args_len == 1)  #397 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and (_coconut.isinstance(_coconut_match_args[0], DataType)):  #397 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #397 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #397 (line in Coconut source)
                if TYPE_CHECKING:  #397 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #397 (line in Coconut source)
                    tycon = _coconut_sentinel  #397 (line in Coconut source)
                if _coconut_match_args_len == 1:  #397 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #397 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, DataType):  #397 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_data_fields(_coconut_match_temp_63, DataType, 'DataType', 2)  #397 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #397 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_64[1]  #397 (line in Coconut source)
                            if not _coconut_match_kwargs:  #397 (line in Coconut source)
                                _coconut_match_check_9 = True  #397 (line in Coconut source)
                if _coconut_match_check_9:  #397 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #397 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #397 (line in Coconut source)
                if _coconut_match_check_9 and not (tycon is int):  #397 (line in Coconut source)
                    _coconut_match_check_9 = False  #397 (line in Coconut source)

            if _coconut_match_check_9:  #397 (line in Coconut source)

                    if TYPE_CHECKING:  #397 (line in Coconut source)
                        assert tycon is int  #397 (line in Coconut source)
                    return IntRep()  #397 (line in Coconut source)

        if not _coconut_match_check_9:  #398 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and (_coconut.isinstance(_coconut_match_args[0], DataType)):  #398 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #398 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #398 (line in Coconut source)
                if TYPE_CHECKING:  #398 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #398 (line in Coconut source)
                    tycon = _coconut_sentinel  #398 (line in Coconut source)
                if _coconut_match_args_len == 1:  #398 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[0]  #398 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_65, DataType):  #398 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_65, DataType, 'DataType', 2)  #398 (line in Coconut source)
                        if _coconut_match_temp_66 is not None:  #398 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_66[1]  #398 (line in Coconut source)
                            if not _coconut_match_kwargs:  #398 (line in Coconut source)
                                _coconut_match_check_9 = True  #398 (line in Coconut source)
                if _coconut_match_check_9:  #398 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #398 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #398 (line in Coconut source)
                if _coconut_match_check_9 and not (tycon in (float, _Fraction)):  #398 (line in Coconut source)
                    _coconut_match_check_9 = False  #398 (line in Coconut source)

            if _coconut_match_check_9:  #398 (line in Coconut source)

                    if TYPE_CHECKING:  #398 (line in Coconut source)
                        assert tycon in (float, _Fraction)  #398 (line in Coconut source)
                    return FloatRep()  #398 (line in Coconut source)

        if not _coconut_match_check_9:  #399 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4 and (_coconut.isinstance(_coconut_match_args[0], DataType)):  #399 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #399 (line in Coconut source)
                _coconut_match_set_name_tycon = _coconut_sentinel  #399 (line in Coconut source)
                if TYPE_CHECKING:  #399 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #399 (line in Coconut source)
                    tycon = _coconut_sentinel  #399 (line in Coconut source)
                if _coconut_match_args_len == 1:  #399 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #399 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, DataType):  #399 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_data_fields(_coconut_match_temp_67, DataType, 'DataType', 2)  #399 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #399 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_68[1]  #399 (line in Coconut source)
                            if not _coconut_match_kwargs:  #399 (line in Coconut source)
                                _coconut_match_check_9 = True  #399 (line in Coconut source)
                if _coconut_match_check_9:  #399 (line in Coconut source)
                    if _coconut_match_set_name_tycon is not _coconut_sentinel:  #399 (line in Coconut source)
                        tycon = _coconut_match_set_name_tycon  #399 (line in Coconut source)
                if _coconut_match_check_9 and not (tycon is str):  #399 (line in Coconut source)
                    _coconut_match_check_9 = False  #399 (line in Coconut source)

            if _coconut_match_check_9:  #399 (line in Coconut source)

                    if TYPE_CHECKING:  #399 (line in Coconut source)
                        assert tycon is str  #399 (line in Coconut source)
                    return CharRep()  #399 (line in Coconut source)

        if not _coconut_match_check_9:  #400 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #400 (line in Coconut source)
            if TYPE_CHECKING:  #400 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #400 (line in Coconut source)
            if _coconut_match_args_len == 1:  #400 (line in Coconut source)
                if not _coconut_match_kwargs:  #400 (line in Coconut source)
                    _coconut_match_check_9 = True  #400 (line in Coconut source)

            if _coconut_match_check_9:  #400 (line in Coconut source)

                    return NoRep()  #400 (line in Coconut source)



        if _coconut_match_check_9 is False:  #391 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def dataTypeRep:', _coconut_match_args)  #391 (line in Coconut source)




dataTypeName = ((lambda _coconut_obj: _coconut_obj.dataTypeName) if TYPE_CHECKING else _coconut.operator.attrgetter("dataTypeName"))  #403 (line in Coconut source)


def isNorepType(tp: DataType) -> bool:  #406 (line in Coconut source)
    """
    isNorepType :: DataType -> Bool
    """  #409 (line in Coconut source)
    return dataTypeRep(tp) == NoRep()  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNorepType)  #406 (line in Coconut source)


def tyconUQname(name: str) -> str:  #413 (line in Coconut source)
    """
    tyconUQname :: String -> String
    -- a type's name without its module
    """  #417 (line in Coconut source)
    return name.rpartition(".")[2]  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyconUQname)  #413 (line in Coconut source)


def tyconModule(name: str) -> str:  #421 (line in Coconut source)
    """
    tyconModule :: String -> String
    """  #424 (line in Coconut source)
    return name.rpartition(".")[0]  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyconModule)  #421 (line in Coconut source)


__all__ = ["Fixity", "Prefix", "Infix", "Constr", "DataType", "toConstr", "dataTypeOf", "dataTypeConstrs", "constrType", "showConstr", "readConstr", "constrFields", "constrFixity", "constrIndex", "indexConstr", "maxConstrIndex", "isAlgType", "fromConstr", "fromConstrB", "gmapT", "gmapQ", "gmapM", "gmapQl", "gmapQr", "gmapQi", "glength", "TypeRep", "typeOf", "typeRep", "cast", "eqT", "gfoldl", "gunfold", "gmapMp", "gmapMo", "fromConstrM", "ConstrRep", "AlgConstr", "IntConstr", "FloatConstr", "CharConstr", "constrRep", "repConstr", "DataRep", "AlgRep", "IntRep", "FloatRep", "CharRep", "NoRep", "dataTypeRep", "dataTypeName", "isNorepType", "tyconUQname", "tyconModule"]  #428 (line in Coconut source)
