#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdaf65466

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Data/Csv/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Csv: CSV files (the cassava package).

Records convert to and from Python values by type, as cassava's instances (with
Generic deriving) do:

    import prelude.Data.Csv as C

    data Person(name: str, age: int, email: Maybe[str])

    people = [Person("Ada", 36, Just("ada@example.com")), Person("Alan", 41, nothing)]
    text = C.encodeDefaultOrderedByName(people)
    # b'name,age,email\\r\\nAda,36,ada@example.com\\r\\nAlan,41,\\r\\n'
    C.decodeByName(Person, text) == Right((["name", "age", "email"], people))

    type Row = (str; int)
    C.decode(Row, C.NoHeader(), "a,1\\nb,2\\n") == Right([("a", 1), ("b", 2)])
    C.decode(Row, C.NoHeader(), "a,1\\nb,x\\n")
    # Left('conversion error in record 2: field 2: expected Int, got "x"')

The type of a record can be a data type, a tuple, or a list (any number of
fields of the same type), or, by name, a data type or a dict. The type of a
field can be str, bytes, int, float, bool, a Maybe (nothing if the field is
empty), an Either[str, A] (Left the field if it can't be converted), a newtype
of any of those, or a union whose variants have no fields (as their names).

To name a data type's columns differently, give deriveCSV some Options:

    @C.deriveCSV(C.defaultOptions._replace(fieldLabelModifier=str.title))
    data Person(name: str, age: int)

To convert a type in another way, define __toField__ and a static
__parseField__; __toRecord__ and __parseRecord__; or __toNamedRecord__,
__parseNamedRecord__, and __headerOrder__, in the type or in an @instance for
it. The __parse…__ methods give an Either.

cassava's (.:) and (.=) can't be custom operators, so they're field and
namedField.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



import csv as _csv  #41 (line in Coconut source)
import io as _io  #42 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    import typing as T  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    try:  #43 (line in Coconut source)
        T = _coconut.typing  #43 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #43 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #43 (line in Coconut source)
import collections.abc as _abc  #44 (line in Coconut source)

from prelude.base.classes import fmap  #46 (line in Coconut source)
from prelude.base.classes import bind  #46 (line in Coconut source)
from prelude.base.instances import defines  #47 (line in Coconut source)
from prelude.base.instances import method  #47 (line in Coconut source)
from prelude.base.instances import instance  #47 (line in Coconut source)
from prelude.base.newtype import Wrapper  #48 (line in Coconut source)
from prelude.base.types import Maybe  #49 (line in Coconut source)
from prelude.base.types import Just  #49 (line in Coconut source)
from prelude.base.types import Nothing  #49 (line in Coconut source)
from prelude.base.types import nothing  #49 (line in Coconut source)
from prelude.base.types import Either  #49 (line in Coconut source)
from prelude.base.types import Left  #49 (line in Coconut source)
from prelude.base.types import Right  #49 (line in Coconut source)
from prelude.base.types import either  #49 (line in Coconut source)
from prelude.base.types import maybe  #49 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #50 (line in Coconut source)
from prelude.Data.Scientific import _from_text  #50 (line in Coconut source)
from prelude.typevars import TypeForm  #51 (line in Coconut source)
from prelude.util import _union_variants  #52 (line in Coconut source)
from prelude.util import type_parts  #52 (line in Coconut source)
from prelude.util import field_types  #52 (line in Coconut source)


# Fields are strs, a Record is a list of them, and a NamedRecord is a dict.
if TYPE_CHECKING:  #56 (line in Coconut source)
    Field = _coconut.TypeAliasType("Field", 'str')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Field = _coconut_type_alias('Field', 'str', _coconut.globals())  #56 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    Name = _coconut.TypeAliasType("Name", 'str')  # type: _coconut.typing.TypeAlias  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    Name = _coconut_type_alias('Name', 'str', _coconut.globals())  #57 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    Header = _coconut.TypeAliasType("Header", '_coconut.typing.Sequence[Name]')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    Header = _coconut_type_alias('Header', '_coconut.typing.Sequence[Name]', _coconut.globals())  #58 (line in Coconut source)

if TYPE_CHECKING:  #59 (line in Coconut source)
    Record = _coconut.TypeAliasType("Record", '_coconut.typing.Sequence[Field]')  # type: _coconut.typing.TypeAlias  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    Record = _coconut_type_alias('Record', '_coconut.typing.Sequence[Field]', _coconut.globals())  #59 (line in Coconut source)

if TYPE_CHECKING:  #60 (line in Coconut source)
    NamedRecord = _coconut.TypeAliasType("NamedRecord", 'T.Mapping[Name, Field]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    NamedRecord = _coconut_type_alias('NamedRecord', 'T.Mapping[Name, Field]', _coconut.globals())  #60 (line in Coconut source)



class _coconut_union_HeaderOption(_coconut.union_base):  #63 (line in Coconut source)
    """
    data HasHeader = HasHeader | NoHeader
    -- whether decode should skip a header
    """  #67 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HasHeader], _coconut.typing.Type[NoHeader]], ...]]'  #63 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HeaderOption]]'  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        _coconut_union_variants = ('HasHeader', 'NoHeader')  #63 (line in Coconut source)
_coconut.class_named(_coconut_py_str('HeaderOption'))(_coconut_union_HeaderOption)  #63 (line in Coconut source)
class HasHeader(_coconut_union_HeaderOption, _coconut.collections.namedtuple("HasHeader", ()), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ()  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

class NoHeader(_coconut_union_HeaderOption, _coconut.collections.namedtuple("NoHeader", ()), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)



if TYPE_CHECKING:  #63 (line in Coconut source)
    HeaderOption = HasHeader | NoHeader  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    _coconut_union_HeaderOption.__union_variants__ = (HasHeader, NoHeader)  #63 (line in Coconut source)
    _coconut_union_HeaderOption.__union__ = _coconut_union_HeaderOption  #63 (line in Coconut source)
    HeaderOption = _coconut_union_HeaderOption  #63 (line in Coconut source)

class _coconut_union_Quoting(_coconut.union_base):  #72 (line in Coconut source)
    """
    data Quoting = QuoteNone | QuoteMinimal | QuoteAll
    -- which fields to quote: QuoteMinimal quotes the ones that need it
    """  #76 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[QuoteNone], _coconut.typing.Type[QuoteMinimal], _coconut.typing.Type[QuoteAll]], ...]]'  #72 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Quoting]]'  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        _coconut_union_variants = ('QuoteNone', 'QuoteMinimal', 'QuoteAll')  #72 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Quoting'))(_coconut_union_Quoting)  #72 (line in Coconut source)
class QuoteNone(_coconut_union_Quoting, _coconut.collections.namedtuple("QuoteNone", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

class QuoteMinimal(_coconut_union_Quoting, _coconut.collections.namedtuple("QuoteMinimal", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class QuoteAll(_coconut_union_Quoting, _coconut.collections.namedtuple("QuoteAll", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)



if TYPE_CHECKING:  #72 (line in Coconut source)
    Quoting = QuoteNone | QuoteMinimal | QuoteAll  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    _coconut_union_Quoting.__union_variants__ = (QuoteNone, QuoteMinimal, QuoteAll)  #72 (line in Coconut source)
    _coconut_union_Quoting.__union__ = _coconut_union_Quoting  #72 (line in Coconut source)
    Quoting = _coconut_union_Quoting  #72 (line in Coconut source)

class DecodeOptions(_coconut.typing.NamedTuple("DecodeOptions", [("decDelimiter", 'str')])):  #82 (line in Coconut source)
    """
    data DecodeOptions = DecodeOptions {decDelimiter :: Word8}
    """  #85 (line in Coconut source)


    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('decDelimiter',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        decDelimiter: str  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decDelimiter,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    def __new__(cls, decDelimiter: str=","):  #82 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (decDelimiter,))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #82 (line in Coconut source)
        _field_defaults = {"decDelimiter": __new__.__defaults__[0]}  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decDelimiter',))  #82 (line in Coconut source)

class EncodeOptions(_coconut.typing.NamedTuple("EncodeOptions", [("encDelimiter", 'str'), ("encUseCrLf", 'bool'), ("encIncludeHeader", 'bool'), ("encQuoting", 'Quoting')])):  #88 (line in Coconut source)
    """
    data EncodeOptions = EncodeOptions {encDelimiter :: Word8, encUseCrLf :: Bool, ...}
    """  #96 (line in Coconut source)


    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('encDelimiter', 'encUseCrLf', 'encIncludeHeader', 'encQuoting')  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        encDelimiter: str  #88 (line in Coconut source)
        encUseCrLf: bool  #88 (line in Coconut source)
        encIncludeHeader: bool  #88 (line in Coconut source)
        encQuoting: Quoting  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encDelimiter, encUseCrLf, encIncludeHeader, encQuoting,) = _coconut.data_field_getters(4)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    def __new__(cls,  #88 (line in Coconut source)
        encDelimiter: str=",",  #89 (line in Coconut source)
        encUseCrLf: bool=True,  #90 (line in Coconut source)
        encIncludeHeader: bool=True,  #91 (line in Coconut source)
        encQuoting: Quoting=QuoteMinimal()):  #92 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (encDelimiter, encUseCrLf, encIncludeHeader, encQuoting))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #88 (line in Coconut source)
        _field_defaults = {"encDelimiter": __new__.__defaults__[0], "encUseCrLf": __new__.__defaults__[1], "encIncludeHeader": __new__.__defaults__[2], "encQuoting": __new__.__defaults__[3]}  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encDelimiter', 'encUseCrLf', 'encIncludeHeader', 'encQuoting'))  #88 (line in Coconut source)

class Options(_coconut.typing.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]')])):  #99 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String}
    -- how a data type's fields are named in a header
    """  #103 (line in Coconut source)


#: defaultDecodeOptions :: DecodeOptions
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    def __new__(cls, fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident):  #99 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier,))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #99 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0]}  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier',))  #99 (line in Coconut source)

defaultDecodeOptions = DecodeOptions()  #107 (line in Coconut source)

#: defaultEncodeOptions :: EncodeOptions
defaultEncodeOptions = EncodeOptions()  #110 (line in Coconut source)

#: defaultOptions :: Options
defaultOptions = Options()  #113 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #116 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    class _coconut_data_fields_Only(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        __match_args__ = ('fromOnly',)  #116 (line in Coconut source)
        def __new__(cls, fromOnly: '_coconut_typevar_A_0'):  #116 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #116 (line in Coconut source)
        @_coconut.property  #116 (line in Coconut source)
        def fromOnly(self) -> '_coconut_typevar_A_0':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    class _coconut_data_fields_Only(_coconut.typing.NamedTuple("Only", [("fromOnly", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
        __slots__ = ()  #116 (line in Coconut source)
class Only(_coconut_data_fields_Only[_coconut_typevar_A_0], Wrapper, _coconut.typing.Generic[_coconut_typevar_A_0]):  #116 (line in Coconut source)
    """
    newtype Only a = Only {fromOnly :: a}
    -- a record with one field
    """  #120 (line in Coconut source)


    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('fromOnly',)  #116 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        fromOnly: _coconut_typevar_A_0  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromOnly,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromOnly',))  #116 (line in Coconut source)

fromOnly = ((lambda _coconut_obj: _coconut_obj.fromOnly) if TYPE_CHECKING else _coconut.operator.attrgetter("fromOnly"))  #123 (line in Coconut source)


# Fields:


if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def toField(x: T.Any) -> str:  #129 (line in Coconut source)
        """
    toField :: ToField a => a -> Field
    """  #129 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #132 (line in Coconut source)
    def toField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """
    toField :: ToField a => a -> Field
    """  #129 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #129 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #129 (line in Coconut source)
        while True:  #129 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #129 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
            if not _coconut_match_check_0:  #134 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
                if TYPE_CHECKING:  #134 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #134 (line in Coconut source)
                    x = _coconut_sentinel  #134 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #134 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_0 = True  #134 (line in Coconut source)
                if _coconut_match_check_0:  #134 (line in Coconut source)
                    x = _coconut_match_set_name_x  #134 (line in Coconut source)
                    if (defines)(x, "__toField__"):  #134 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toField__"))()  #134 (line in Coconut source)
                    else:  #134 (line in Coconut source)
                        _coconut_match_check_0 = False  #134 (line in Coconut source)

            if not _coconut_match_check_0:  #135 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
                if TYPE_CHECKING:  #135 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #135 (line in Coconut source)
                    x = _coconut_sentinel  #135 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #135 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, str):  #135 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_0 = True  #135 (line in Coconut source)
                if _coconut_match_check_0:  #135 (line in Coconut source)
                    x = _coconut_match_set_name_x  #135 (line in Coconut source)

                    return str(x)  #135 (line in Coconut source)

            if not _coconut_match_check_0:  #136 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
                if TYPE_CHECKING:  #136 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #136 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #136 (line in Coconut source)
                    x = _coconut_sentinel  #136 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #136 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, bool):  #136 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_0 = True  #136 (line in Coconut source)
                if _coconut_match_check_0:  #136 (line in Coconut source)
                    x = _coconut_match_set_name_x  #136 (line in Coconut source)

                    return "true" if x else "false"  #136 (line in Coconut source)

            if not _coconut_match_check_0:  #137 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
                if TYPE_CHECKING:  #137 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #137 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #137 (line in Coconut source)
                    x = _coconut_sentinel  #137 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #137 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, float):  #137 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_0 = True  #137 (line in Coconut source)
                if _coconut_match_check_0:  #137 (line in Coconut source)
                    x = _coconut_match_set_name_x  #137 (line in Coconut source)

                    return repr(x)  #137 (line in Coconut source)

            if not _coconut_match_check_0:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
                if TYPE_CHECKING:  #138 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #138 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #138 (line in Coconut source)
                    x = _coconut_sentinel  #138 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #138 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, (int, Scientific)):  #138 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_0 = True  #138 (line in Coconut source)
                if _coconut_match_check_0:  #138 (line in Coconut source)
                    x = _coconut_match_set_name_x  #138 (line in Coconut source)

                    return str(x)  #138 (line in Coconut source)

            if not _coconut_match_check_0:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
                if TYPE_CHECKING:  #139 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #139 (line in Coconut source)
                    x = _coconut_sentinel  #139 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #139 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, (bytes, bytearray)):  #139 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_0 = True  #139 (line in Coconut source)
                if _coconut_match_check_0:  #139 (line in Coconut source)
                    x = _coconut_match_set_name_x  #139 (line in Coconut source)

                    return _coconut_tail_call_of(x.decode)(errors="surrogateescape")  #139 (line in Coconut source)

            if not _coconut_match_check_0:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
                if TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_0 = True  #140 (line in Coconut source)
                if _coconut_match_check_0:  #140 (line in Coconut source)

                    return ""  #140 (line in Coconut source)

            if not _coconut_match_check_0:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #141 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Nothing):  #141 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #141 (line in Coconut source)
                            if not _coconut_match_kwargs:  #141 (line in Coconut source)
                                _coconut_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_match_check_0:  #141 (line in Coconut source)

                    return ""  #141 (line in Coconut source)

            if not _coconut_match_check_0:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
                if TYPE_CHECKING:  #142 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #142 (line in Coconut source)
                    y = _coconut_sentinel  #142 (line in Coconut source)
                if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #142 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Just):  #142 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #142 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_9[0]  #142 (line in Coconut source)
                            if not _coconut_match_kwargs:  #142 (line in Coconut source)
                                _coconut_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_match_check_0:  #142 (line in Coconut source)
                    y = _coconut_match_set_name_y  #142 (line in Coconut source)

                    try:  #142 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #142 (line in Coconut source)
                    except _coconut.NameError:  #142 (line in Coconut source)
                        _coconut_tre_check_0 = False  #142 (line in Coconut source)
                    if _coconut_tre_check_0:  #142 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #142 (line in Coconut source)
                        continue  #142 (line in Coconut source)
                    else:  #142 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(y)  #142 (line in Coconut source)


            if not _coconut_match_check_0:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
                if TYPE_CHECKING:  #143 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #143 (line in Coconut source)
                    l = _coconut_sentinel  #143 (line in Coconut source)
                if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #143 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Left):  #143 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #143 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_11[0]  #143 (line in Coconut source)
                            if not _coconut_match_kwargs:  #143 (line in Coconut source)
                                _coconut_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_match_check_0:  #143 (line in Coconut source)
                    l = _coconut_match_set_name_l  #143 (line in Coconut source)

                    try:  #143 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #143 (line in Coconut source)
                    except _coconut.NameError:  #143 (line in Coconut source)
                        _coconut_tre_check_0 = False  #143 (line in Coconut source)
                    if _coconut_tre_check_0:  #143 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(l)  #143 (line in Coconut source)
                        continue  #143 (line in Coconut source)
                    else:  #143 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(l)  #143 (line in Coconut source)


            if not _coconut_match_check_0:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
                if TYPE_CHECKING:  #144 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #144 (line in Coconut source)
                    r = _coconut_sentinel  #144 (line in Coconut source)
                if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #144 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Right):  #144 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #144 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_13[0]  #144 (line in Coconut source)
                            if not _coconut_match_kwargs:  #144 (line in Coconut source)
                                _coconut_match_check_0 = True  #144 (line in Coconut source)
                if _coconut_match_check_0:  #144 (line in Coconut source)
                    r = _coconut_match_set_name_r  #144 (line in Coconut source)

                    try:  #144 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #144 (line in Coconut source)
                    except _coconut.NameError:  #144 (line in Coconut source)
                        _coconut_tre_check_0 = False  #144 (line in Coconut source)
                    if _coconut_tre_check_0:  #144 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(r)  #144 (line in Coconut source)
                        continue  #144 (line in Coconut source)
                    else:  #144 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(r)  #144 (line in Coconut source)


            if not _coconut_match_check_0:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
                if TYPE_CHECKING:  #145 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #145 (line in Coconut source)
                    x = _coconut_sentinel  #145 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #145 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, Wrapper):  #145 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)
                    x = _coconut_match_set_name_x  #145 (line in Coconut source)

                    try:  #145 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #145 (line in Coconut source)
                    except _coconut.NameError:  #145 (line in Coconut source)
                        _coconut_tre_check_0 = False  #145 (line in Coconut source)
                    if _coconut_tre_check_0:  #145 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #145 (line in Coconut source)
                        continue  #145 (line in Coconut source)
                    else:  #145 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(x.unwrap())  #145 (line in Coconut source)


            if not _coconut_match_check_0:  #146 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
                if TYPE_CHECKING:  #146 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #146 (line in Coconut source)
                    x = _coconut_sentinel  #146 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #146 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_0 = True  #146 (line in Coconut source)
                if _coconut_match_check_0:  #146 (line in Coconut source)
                    x = _coconut_match_set_name_x  #146 (line in Coconut source)
                    if (hasattr)(x, "_fields") and not x._fields:  #146 (line in Coconut source)

                        return type(x).__name__  #146 (line in Coconut source)
                    else:  #146 (line in Coconut source)
                        _coconut_match_check_0 = False  #146 (line in Coconut source)

            if not _coconut_match_check_0:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
                if TYPE_CHECKING:  #147 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #147 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
                    x = _coconut_sentinel  #147 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #147 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_match_check_0:  #147 (line in Coconut source)
                    x = _coconut_match_set_name_x  #147 (line in Coconut source)

                    raise TypeError(f"no ToField instance for {type(x).__name__}")  #148 (line in Coconut source)



            if _coconut_match_check_0 is False:  #129 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toField:', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)
            return None  #129 (line in Coconut source)

    _coconut_recursive_func_0 = toField  #129 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #151 (line in Coconut source)
def parseField(tp: TypeForm[_coconut_typevar_A_1], s: str) -> Either[str, _coconut_typevar_A_1]:  #151 (line in Coconut source)
    """
    parseField :: FromField a => Field -> Parser a
    -- s as a tp, or an error message
    """  #155 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #157 (line in Coconut source)


    return _coconut_tail_call_of(_parse_field)(_coconut_where_origin_0, _coconut_where_args_0, s)  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseField)  #151 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _parse_field(origin: T.Any, args: T.Tuple[T.Any, ...], s: str) -> Either[str, T.Any]:  #160 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    @_coconut_match_params('0 origin, args, s', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "s": 'str', "return": 'Either[str, T.Any]'})  #161 (line in Coconut source)
    def _parse_field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #160 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #160 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #160 (line in Coconut source)
        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #162 (line in Coconut source)
                origin = _coconut_sentinel  #162 (line in Coconut source)
                args = _coconut_sentinel  #162 (line in Coconut source)
                s = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #162 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #162 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #162 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_17  #162 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_18  #162 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_19  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #162 (line in Coconut source)
                args = _coconut_match_set_name_args  #162 (line in Coconut source)
                s = _coconut_match_set_name_s  #162 (line in Coconut source)
                if (defines)(origin, "__parseField__"):  #162 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseField__"))(s, *args)  #162 (line in Coconut source)
                else:  #162 (line in Coconut source)
                    _coconut_match_check_1 = False  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #163 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #163 (line in Coconut source)
                origin = _coconut_sentinel  #163 (line in Coconut source)
                s = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #163 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_20  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #163 (line in Coconut source)
                s = _coconut_match_set_name_s  #163 (line in Coconut source)
                if origin in (str, T.Any, object):  #163 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s)  #163 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut_match_check_1 = False  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #164 (line in Coconut source)
                s = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #164 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #164 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  #164 (line in Coconut source)
                        _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                s = _coconut_match_set_name_s  #164 (line in Coconut source)

                return _coconut_tail_call_of(Right)(s.encode(errors="surrogateescape"))  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #165 (line in Coconut source)
                s = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #165 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #165 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_22  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                s = _coconut_match_set_name_s  #165 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(s.strip().lower(), _expected("Bool", s))  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #166 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #166 (line in Coconut source)
                origin = _coconut_sentinel  #166 (line in Coconut source)
                s = _coconut_sentinel  #166 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #166 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #166 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_23  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #166 (line in Coconut source)
                s = _coconut_match_set_name_s  #166 (line in Coconut source)
                if (_is_subclass)(origin, int):  #166 (line in Coconut source)

                    return _coconut_tail_call_of(_number)(origin, "Int", s)  #166 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    _coconut_match_check_1 = False  #166 (line in Coconut source)

        if not _coconut_match_check_1:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #167 (line in Coconut source)
                s = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                if _coconut_match_args[0] == float:  #167 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #167 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_24  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                        _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                s = _coconut_match_set_name_s  #167 (line in Coconut source)

                return _coconut_tail_call_of(_number)(float, "Double", s)  #167 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #168 (line in Coconut source)
                s = _coconut_sentinel  #168 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                if _coconut_match_args[0] == Scientific:  #168 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #168 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_25  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                s = _coconut_match_set_name_s  #168 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(_expected("Scientific", s), Right, _from_text(s.strip()))  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #169 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #169 (line in Coconut source)
                origin = _coconut_sentinel  #169 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #169 (line in Coconut source)
                if _coconut_match_args[2] == "":  #169 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #169 (line in Coconut source)
                if origin is Maybe or origin is Just:  #169 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    _coconut_match_check_1 = False  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #170 (line in Coconut source)
                origin = _coconut_sentinel  #170 (line in Coconut source)
                args = _coconut_sentinel  #170 (line in Coconut source)
                s = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #170 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #170 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #170 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_26  #170 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_27  #170 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_28  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #170 (line in Coconut source)
                args = _coconut_match_set_name_args  #170 (line in Coconut source)
                s = _coconut_match_set_name_s  #170 (line in Coconut source)
                if origin is Maybe or origin is Just:  #170 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Just, parseField(_arg(args), s))  #170 (line in Coconut source)
                else:  #170 (line in Coconut source)
                    _coconut_match_check_1 = False  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #171 (line in Coconut source)
                args = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                if (_coconut_match_args[0] == T.Union) and (_coconut_match_args[2] == ""):  #171 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #171 (line in Coconut source)
                    if not _coconut_match_kwargs:  #171 (line in Coconut source)
                        _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                args = _coconut_match_set_name_args  #171 (line in Coconut source)
                if type(None) in args:  #171 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_1 = False  #171 (line in Coconut source)

        if not _coconut_match_check_1:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #172 (line in Coconut source)
                args = _coconut_sentinel  #172 (line in Coconut source)
                s = _coconut_sentinel  #172 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #172 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #172 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #172 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_29  #172 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_30  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                        _coconut_match_check_1 = True  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)
                args = _coconut_match_set_name_args  #172 (line in Coconut source)
                s = _coconut_match_set_name_s  #172 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)([tp for tp in args if tp is not type(None)], s)  #172 (line in Coconut source)

        if not _coconut_match_check_1:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #173 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #173 (line in Coconut source)
                args = _coconut_sentinel  #173 (line in Coconut source)
                s = _coconut_sentinel  #173 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #173 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #173 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #173 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_31  #173 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_32  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  #173 (line in Coconut source)
                        _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                args = _coconut_match_set_name_args  #173 (line in Coconut source)
                s = _coconut_match_set_name_s  #173 (line in Coconut source)

                return _coconut_tail_call_of(Right)(either(const(Left(s)), Right, parseField(_arg(args[1:]), s)))  #173 (line in Coconut source)

        if not _coconut_match_check_1:  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #174 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #174 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #174 (line in Coconut source)
                origin = _coconut_sentinel  #174 (line in Coconut source)
                args = _coconut_sentinel  #174 (line in Coconut source)
                s = _coconut_sentinel  #174 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #174 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #174 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #174 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #174 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_33  #174 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_34  #174 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_35  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                    _coconut_match_check_1 = True  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #174 (line in Coconut source)
                args = _coconut_match_set_name_args  #174 (line in Coconut source)
                s = _coconut_match_set_name_s  #174 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #174 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin, parseField(_arg(_types(origin, args)), s))  #174 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    _coconut_match_check_1 = False  #174 (line in Coconut source)

        if not _coconut_match_check_1:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #175 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #175 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #175 (line in Coconut source)
                origin = _coconut_sentinel  #175 (line in Coconut source)
                s = _coconut_sentinel  #175 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #175 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #175 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_36  #175 (line in Coconut source)
                if not _coconut_match_kwargs:  #175 (line in Coconut source)
                    _coconut_match_check_1 = True  #175 (line in Coconut source)
            if _coconut_match_check_1:  #175 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #175 (line in Coconut source)
                s = _coconut_match_set_name_s  #175 (line in Coconut source)
                if _is_enumeration(origin):  #175 (line in Coconut source)

                    return _coconut_tail_call_of({tp.__name__: Right(tp()) for tp in _variants(origin)}.get)(s, _expected(origin.__name__, s))  #176 (line in Coconut source)
                else:  #175 (line in Coconut source)
                    _coconut_match_check_1 = False  #175 (line in Coconut source)

        if not _coconut_match_check_1:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #178 (line in Coconut source)
                origin = _coconut_sentinel  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #178 (line in Coconut source)
                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                    _coconut_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #178 (line in Coconut source)

                raise TypeError(f"no FromField instance for {_type_name(origin)}")  #179 (line in Coconut source)



        if _coconut_match_check_1 is False:  #160 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_field:', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)




@_coconut_tco  #182 (line in Coconut source)
def _type_name(tp: T.Any) -> str:  #182 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #182 (line in Coconut source)
    else:  #182 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #182 (line in Coconut source)
        if _coconut_tail_operand_0:  #182 (line in Coconut source)
            return _coconut_tail_operand_0  #182 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)("typing.", "")  #182 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #182 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _expected(name: str, s: str) -> Either:  #185 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'expected {name}, got "{s}"')  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #185 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _number(tp: T.Any, name: str, s: str) -> Either:  #188 (line in Coconut source)
    _coconut_where_parsed_0 = safe_call(tp, s)  #190 (line in Coconut source)


    if _coconut_where_parsed_0.error:  #189 (line in Coconut source)
        return _coconut_tail_call_of(_expected)(name, s)  #189 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_coconut_where_parsed_0.result)  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #188 (line in Coconut source)


def _arg(args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #193 (line in Coconut source)
    return args[0] if args else T.Any  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #193 (line in Coconut source)


def _is_subclass(origin: T.Any, cls: type) -> bool:  #196 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, cls)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #196 (line in Coconut source)


def _types(cls: T.Any, args: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #199 (line in Coconut source)
    return (list)(field_types(cls, args).values())  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types)  #199 (line in Coconut source)


def _variants(origin: T.Any) -> T.List[T.Any]:  #202 (line in Coconut source)
    return list(_union_variants(origin)) or ([origin,] if (hasattr)(origin, "_fields") else [])  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #202 (line in Coconut source)


def _is_enumeration(origin: T.Any) -> bool:  #206 (line in Coconut source)
    return (isinstance)(origin, type) and bool(_variants(origin)) and all((not tp._fields for tp in _variants(origin)))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #206 (line in Coconut source)


def _first_that_fits(tps: T.List[T.Any], s: str) -> Either:  #210 (line in Coconut source)
    _coconut_where_results_0 = [parseField(tp, s) for tp in tps]  #212 (line in Coconut source)


# Records:


    return next((r for r in _coconut_where_results_0 if (isinstance)(r, Right)), _coconut_where_results_0[-1])  #211 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_that_fits)  #210 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _collect(results: _coconut.typing.Iterable[Either]) -> Either:  #218 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #219 (line in Coconut source)
    _coconut_where_items_0 = tuple(results)  #221 (line in Coconut source)


    if (__coconut_none_coalesce_0__ := next((r for r in _coconut_where_items_0 if (isinstance)(r, Left)), None)) is None:  #220 (line in Coconut source)
        return _coconut_tail_call_of(Right)([r.x for r in _coconut_where_items_0])  #220 (line in Coconut source)
    return __coconut_none_coalesce_0__  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #218 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _in(place: str, result: Either) -> Either:  #224 (line in Coconut source)
    if (isinstance)(result, Left):  #224 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"{place}: {result.x}")  #224 (line in Coconut source)
    return result  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in)  #224 (line in Coconut source)


if TYPE_CHECKING:  #227 (line in Coconut source)
    def toRecord(x: T.Any) -> T.List[str]:  #227 (line in Coconut source)
        """
    toRecord :: ToRecord a => a -> Record
    """  #227 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #227 (line in Coconut source)
else:  #227 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[str]'})  #227 (line in Coconut source)
    def toRecord(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)
        """
    toRecord :: ToRecord a => a -> Record
    """  #227 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #227 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
        if not _coconut_match_check_2:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #232 (line in Coconut source)
                x = _coconut_sentinel  #232 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #232 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  #232 (line in Coconut source)
                if not _coconut_match_kwargs:  #232 (line in Coconut source)
                    _coconut_match_check_2 = True  #232 (line in Coconut source)
            if _coconut_match_check_2:  #232 (line in Coconut source)
                x = _coconut_match_set_name_x  #232 (line in Coconut source)
                if (defines)(x, "__toRecord__"):  #232 (line in Coconut source)

                    return list(method(x, "__toRecord__")())  #232 (line in Coconut source)
                else:  #232 (line in Coconut source)
                    _coconut_match_check_2 = False  #232 (line in Coconut source)

        if not _coconut_match_check_2:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #233 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #233 (line in Coconut source)
                x = _coconut_sentinel  #233 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #233 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_38, _abc.Iterable):  #233 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  #233 (line in Coconut source)
                    if not _coconut_match_kwargs:  #233 (line in Coconut source)
                        _coconut_match_check_2 = True  #233 (line in Coconut source)
            if _coconut_match_check_2:  #233 (line in Coconut source)
                x = _coconut_match_set_name_x  #233 (line in Coconut source)
                if not (isinstance)(x, (str, bytes, bytearray, _abc.Mapping)):  #234 (line in Coconut source)

                    return list(map(toField, x))  #235 (line in Coconut source)
                else:  #234 (line in Coconut source)
                    _coconut_match_check_2 = False  #233 (line in Coconut source)

        if not _coconut_match_check_2:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #236 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #236 (line in Coconut source)
                x = _coconut_sentinel  #236 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #236 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_2 = True  #236 (line in Coconut source)
            if _coconut_match_check_2:  #236 (line in Coconut source)
                x = _coconut_match_set_name_x  #236 (line in Coconut source)

                raise TypeError(f"no ToRecord instance for {type(x).__name__}")  #237 (line in Coconut source)



        if _coconut_match_check_2 is False:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toRecord:', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #240 (line in Coconut source)

@_coconut_tco  #240 (line in Coconut source)
def parseRecord(tp: TypeForm[_coconut_typevar_A_2], rec: Record) -> Either[str, _coconut_typevar_A_2]:  #240 (line in Coconut source)
    """
    parseRecord :: FromRecord a => Record -> Parser a
    """  #243 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #245 (line in Coconut source)


    return _coconut_tail_call_of(_parse_record)(_coconut_where_origin_1, _coconut_where_args_1, rec)  #244 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRecord)  #240 (line in Coconut source)


if TYPE_CHECKING:  #248 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    def _parse_record(origin: T.Any, args: T.Tuple[T.Any, ...], rec: Record) -> Either[str, T.Any]:  #248 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    @_coconut_match_params('0 origin, args, rec', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "rec": 'Record', "return": 'Either[str, T.Any]'})  #249 (line in Coconut source)
    def _parse_record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #248 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #248 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #248 (line in Coconut source)

        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #248 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #248 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #248 (line in Coconut source)
        if not _coconut_match_check_3:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #250 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #250 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #250 (line in Coconut source)
                origin = _coconut_sentinel  #250 (line in Coconut source)
                args = _coconut_sentinel  #250 (line in Coconut source)
                rec = _coconut_sentinel  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #250 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #250 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #250 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_40  #250 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_41  #250 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_42  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_3 = True  #250 (line in Coconut source)
            if _coconut_match_check_3:  #250 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #250 (line in Coconut source)
                args = _coconut_match_set_name_args  #250 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #250 (line in Coconut source)
                if (defines)(origin, "__parseRecord__"):  #250 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseRecord__"))(rec, *args)  #250 (line in Coconut source)
                else:  #250 (line in Coconut source)
                    _coconut_match_check_3 = False  #250 (line in Coconut source)

        if not _coconut_match_check_3:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #251 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #251 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #251 (line in Coconut source)
                origin = _coconut_sentinel  #251 (line in Coconut source)
                rec = _coconut_sentinel  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #251 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #251 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_43  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_3 = True  #251 (line in Coconut source)
            if _coconut_match_check_3:  #251 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #251 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #251 (line in Coconut source)
                if origin is T.Any or origin is object:  #251 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(list(rec))  #251 (line in Coconut source)
                else:  #251 (line in Coconut source)
                    _coconut_match_check_3 = False  #251 (line in Coconut source)

        if not _coconut_match_check_3:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #252 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #252 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #252 (line in Coconut source)
                tp = _coconut_sentinel  #252 (line in Coconut source)
                rec = _coconut_sentinel  #252 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #252 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1]  #252 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #252 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 2):  #252 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_44[0]  #252 (line in Coconut source)
                        _coconut_match_set_name_rec = _coconut_match_temp_45  #252 (line in Coconut source)
                        if _coconut_match_temp_44[1] == ...:  #252 (line in Coconut source)
                            if not _coconut_match_kwargs:  #252 (line in Coconut source)
                                _coconut_match_check_3 = True  #252 (line in Coconut source)
            if _coconut_match_check_3:  #252 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #252 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #252 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #252 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_record:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #252 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_fields([tp,] * len(rec), rec))  #252 (line in Coconut source)

        if not _coconut_match_check_3:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #253 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #253 (line in Coconut source)
                rec = _coconut_sentinel  #253 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #253 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1]  #253 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #253 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 0):  #253 (line in Coconut source)
                        _coconut_match_set_name_rec = _coconut_match_temp_47  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_3 = True  #253 (line in Coconut source)
            if _coconut_match_check_3:  #253 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #253 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #253 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_record:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #253 (line in Coconut source)

                return _coconut_tail_call_of(Right)(tuple(rec))  #253 (line in Coconut source)

        if not _coconut_match_check_3:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
            if TYPE_CHECKING:  #254 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #254 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #254 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #254 (line in Coconut source)
                args = _coconut_sentinel  #254 (line in Coconut source)
                rec = _coconut_sentinel  #254 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #254 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #254 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #254 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_48  #254 (line in Coconut source)
                    _coconut_match_set_name_rec = _coconut_match_temp_49  #254 (line in Coconut source)
                    if not _coconut_match_kwargs:  #254 (line in Coconut source)
                        _coconut_match_check_3 = True  #254 (line in Coconut source)
            if _coconut_match_check_3:  #254 (line in Coconut source)
                args = _coconut_match_set_name_args  #254 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #254 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_exactly("a tuple", list(args), rec))  #254 (line in Coconut source)

        if not _coconut_match_check_3:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #255 (line in Coconut source)
            if TYPE_CHECKING:  #255 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #255 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #255 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #255 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #255 (line in Coconut source)
                origin = _coconut_sentinel  #255 (line in Coconut source)
                args = _coconut_sentinel  #255 (line in Coconut source)
                rec = _coconut_sentinel  #255 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #255 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #255 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #255 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #255 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_50  #255 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_51  #255 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_52  #255 (line in Coconut source)
                if not _coconut_match_kwargs:  #255 (line in Coconut source)
                    _coconut_match_check_3 = True  #255 (line in Coconut source)
            if _coconut_match_check_3:  #255 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #255 (line in Coconut source)
                args = _coconut_match_set_name_args  #255 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #255 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #256 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_fields)([_arg(args),] * len(rec), rec)  #257 (line in Coconut source)
                else:  #256 (line in Coconut source)
                    _coconut_match_check_3 = False  #255 (line in Coconut source)

        if not _coconut_match_check_3:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #258 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #258 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #258 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #258 (line in Coconut source)
                origin = _coconut_sentinel  #258 (line in Coconut source)
                args = _coconut_sentinel  #258 (line in Coconut source)
                rec = _coconut_sentinel  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #258 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #258 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #258 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_53  #258 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_54  #258 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_55  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_3 = True  #258 (line in Coconut source)
            if _coconut_match_check_3:  #258 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #258 (line in Coconut source)
                args = _coconut_match_set_name_args  #258 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #258 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #258 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda fields: origin(*fields), _parse_exactly(origin.__name__, _types(origin, args), rec))  #259 (line in Coconut source)
                else:  #258 (line in Coconut source)
                    _coconut_match_check_3 = False  #258 (line in Coconut source)

        if not _coconut_match_check_3:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if TYPE_CHECKING:  #261 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #261 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #261 (line in Coconut source)
                origin = _coconut_sentinel  #261 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #261 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_3 = True  #261 (line in Coconut source)
            if _coconut_match_check_3:  #261 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #261 (line in Coconut source)

                raise TypeError(f"no FromRecord instance for {_type_name(origin)}")  #262 (line in Coconut source)



        if _coconut_match_check_3 is False:  #248 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_record:', _coconut_match_args, _coconut_match_kwargs)  #248 (line in Coconut source)




@_coconut_tco  #265 (line in Coconut source)
def _parse_exactly(name: str, tps: T.List[T.Any], rec: Record) -> Either:  #265 (line in Coconut source)
    if len(tps) == len(rec):  #267 (line in Coconut source)
        return _coconut_tail_call_of(_parse_fields)(tps, rec)  #267 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"cannot unpack {len(rec)} fields into {name} (which has {len(tps)}): {list(rec)!r}")  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_exactly)  #265 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def _parse_fields(tps: T.List[T.Any], rec: Record) -> Either:  #272 (line in Coconut source)
    return _coconut_tail_call_of(_collect)((_in(f"field {i}", parseField(tp, s)) for i, (tp, s) in enumerate(zip(tps, rec), 1)))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_fields)  #272 (line in Coconut source)


if TYPE_CHECKING:  #276 (line in Coconut source)
    @_coconut_tco  #276 (line in Coconut source)
    def toNamedRecord(x: T.Any) -> NamedRecord:  #276 (line in Coconut source)
        """
    toNamedRecord :: ToNamedRecord a => a -> NamedRecord
    """  #276 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #276 (line in Coconut source)
else:  #276 (line in Coconut source)
    @_coconut_tco  #276 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'NamedRecord'})  #279 (line in Coconut source)
    def toNamedRecord(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #276 (line in Coconut source)
        """
    toNamedRecord :: ToNamedRecord a => a -> NamedRecord
    """  #276 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #276 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

        if TYPE_CHECKING:  #276 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #276 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #276 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #276 (line in Coconut source)
        if not _coconut_match_check_4:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #281 (line in Coconut source)
                x = _coconut_sentinel  #281 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #281 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_56  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_4 = True  #281 (line in Coconut source)
            if _coconut_match_check_4:  #281 (line in Coconut source)
                x = _coconut_match_set_name_x  #281 (line in Coconut source)
                if (defines)(x, "__toNamedRecord__"):  #281 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toNamedRecord__"))()  #281 (line in Coconut source)
                else:  #281 (line in Coconut source)
                    _coconut_match_check_4 = False  #281 (line in Coconut source)

        if not _coconut_match_check_4:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #282 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #282 (line in Coconut source)
                x = _coconut_sentinel  #282 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #282 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, _abc.Mapping):  #282 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57  #282 (line in Coconut source)
                    if not _coconut_match_kwargs:  #282 (line in Coconut source)
                        _coconut_match_check_4 = True  #282 (line in Coconut source)
            if _coconut_match_check_4:  #282 (line in Coconut source)
                x = _coconut_match_set_name_x  #282 (line in Coconut source)

                return {toField(key): toField(val) for key, val in x.items()}  #282 (line in Coconut source)

        if not _coconut_match_check_4:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
            if TYPE_CHECKING:  #283 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #283 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #283 (line in Coconut source)
                x = _coconut_sentinel  #283 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #283 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_58  #283 (line in Coconut source)
                if not _coconut_match_kwargs:  #283 (line in Coconut source)
                    _coconut_match_check_4 = True  #283 (line in Coconut source)
            if _coconut_match_check_4:  #283 (line in Coconut source)
                x = _coconut_match_set_name_x  #283 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #283 (line in Coconut source)

                    return _coconut_tail_call_of(genericToNamedRecord)(defaultOptions, x)  #283 (line in Coconut source)
                else:  #283 (line in Coconut source)
                    _coconut_match_check_4 = False  #283 (line in Coconut source)

        if not _coconut_match_check_4:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #284 (line in Coconut source)
            if TYPE_CHECKING:  #284 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #284 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #284 (line in Coconut source)
                x = _coconut_sentinel  #284 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #284 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_59  #284 (line in Coconut source)
                if not _coconut_match_kwargs:  #284 (line in Coconut source)
                    _coconut_match_check_4 = True  #284 (line in Coconut source)
            if _coconut_match_check_4:  #284 (line in Coconut source)
                x = _coconut_match_set_name_x  #284 (line in Coconut source)

                raise TypeError(f"no ToNamedRecord instance for {type(x).__name__}")  #285 (line in Coconut source)



        if _coconut_match_check_4 is False:  #276 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toNamedRecord:', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #288 (line in Coconut source)

@_coconut_tco  #288 (line in Coconut source)
def parseNamedRecord(tp: TypeForm[_coconut_typevar_A_3], rec: NamedRecord) -> Either[str, _coconut_typevar_A_3]:  #288 (line in Coconut source)
    """
    parseNamedRecord :: FromNamedRecord a => NamedRecord -> Parser a
    """  #291 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #293 (line in Coconut source)


    return _coconut_tail_call_of(_parse_named)(_coconut_where_origin_2, _coconut_where_args_2, rec)  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseNamedRecord)  #288 (line in Coconut source)


if TYPE_CHECKING:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def _parse_named(origin: T.Any, args: T.Tuple[T.Any, ...], rec: NamedRecord) -> Either[str, T.Any]:  #296 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #296 (line in Coconut source)
else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('0 origin, args, rec', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "rec": 'NamedRecord', "return": 'Either[str, T.Any]'})  #297 (line in Coconut source)
    def _parse_named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        if TYPE_CHECKING:  #296 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #296 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #296 (line in Coconut source)
        if not _coconut_match_check_5:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #298 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #298 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #298 (line in Coconut source)
                origin = _coconut_sentinel  #298 (line in Coconut source)
                args = _coconut_sentinel  #298 (line in Coconut source)
                rec = _coconut_sentinel  #298 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #298 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #298 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #298 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_60  #298 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_61  #298 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_62  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_5 = True  #298 (line in Coconut source)
            if _coconut_match_check_5:  #298 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #298 (line in Coconut source)
                args = _coconut_match_set_name_args  #298 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #298 (line in Coconut source)
                if (defines)(origin, "__parseNamedRecord__"):  #299 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseNamedRecord__"))(rec, *args)  #300 (line in Coconut source)
                else:  #299 (line in Coconut source)
                    _coconut_match_check_5 = False  #298 (line in Coconut source)

        if not _coconut_match_check_5:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            if TYPE_CHECKING:  #301 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #301 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #301 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #301 (line in Coconut source)
                origin = _coconut_sentinel  #301 (line in Coconut source)
                rec = _coconut_sentinel  #301 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #301 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #301 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_63  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_5 = True  #301 (line in Coconut source)
            if _coconut_match_check_5:  #301 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #301 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #301 (line in Coconut source)
                if origin is T.Any or origin is object:  #301 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(dict(rec))  #301 (line in Coconut source)
                else:  #301 (line in Coconut source)
                    _coconut_match_check_5 = False  #301 (line in Coconut source)

        if not _coconut_match_check_5:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #302 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #302 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #302 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #302 (line in Coconut source)
                origin = _coconut_sentinel  #302 (line in Coconut source)
                args = _coconut_sentinel  #302 (line in Coconut source)
                rec = _coconut_sentinel  #302 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #302 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #302 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #302 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_64  #302 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_65  #302 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_66  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_5 = True  #302 (line in Coconut source)
            if _coconut_match_check_5:  #302 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #302 (line in Coconut source)
                args = _coconut_match_set_name_args  #302 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #302 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #302 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda vals: dict(zip(rec, vals)),  #304 (line in Coconut source)
                        _collect((_in(f'field "{name}"', parseField(_arg(args[1:]), s)) for name, s in rec.items())))  #303 (line in Coconut source)
                else:  #302 (line in Coconut source)
                    _coconut_match_check_5 = False  #302 (line in Coconut source)

        if not _coconut_match_check_5:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #306 (line in Coconut source)
            if TYPE_CHECKING:  #306 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #306 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #306 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #306 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #306 (line in Coconut source)
                origin = _coconut_sentinel  #306 (line in Coconut source)
                args = _coconut_sentinel  #306 (line in Coconut source)
                rec = _coconut_sentinel  #306 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #306 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #306 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #306 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_67  #306 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_68  #306 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_69  #306 (line in Coconut source)
                if not _coconut_match_kwargs:  #306 (line in Coconut source)
                    _coconut_match_check_5 = True  #306 (line in Coconut source)
            if _coconut_match_check_5:  #306 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #306 (line in Coconut source)
                args = _coconut_match_set_name_args  #306 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #306 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #306 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseNamedRecord)(  #306 (line in Coconut source)
                        defaultOptions, origin[args] if args else origin, rec)  #307 (line in Coconut source)
                else:  #306 (line in Coconut source)
                    _coconut_match_check_5 = False  #306 (line in Coconut source)

        if not _coconut_match_check_5:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #309 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #309 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #309 (line in Coconut source)
                origin = _coconut_sentinel  #309 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #309 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #309 (line in Coconut source)
                if not _coconut_match_kwargs:  #309 (line in Coconut source)
                    _coconut_match_check_5 = True  #309 (line in Coconut source)
            if _coconut_match_check_5:  #309 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #309 (line in Coconut source)

                raise TypeError(f"no FromNamedRecord instance for {_type_name(origin)}")  #310 (line in Coconut source)



        if _coconut_match_check_5 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_named:', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




if TYPE_CHECKING:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    def headerOrder(x: T.Any) -> T.List[str]:  #313 (line in Coconut source)
        """
    headerOrder :: DefaultOrdered a => a -> Header
    -- the names of a data type's columns, given the type or a value
    """  #313 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #313 (line in Coconut source)
else:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[str]'})  #317 (line in Coconut source)
    def headerOrder(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)
        """
    headerOrder :: DefaultOrdered a => a -> Header
    -- the names of a data type's columns, given the type or a value
    """  #313 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        if TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #313 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #313 (line in Coconut source)
        if not _coconut_match_check_6:  #319 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #319 (line in Coconut source)
            if TYPE_CHECKING:  #319 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #319 (line in Coconut source)
                x = _coconut_sentinel  #319 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #319 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #319 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_70  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_6 = True  #319 (line in Coconut source)
            if _coconut_match_check_6:  #319 (line in Coconut source)
                x = _coconut_match_set_name_x  #319 (line in Coconut source)
                if (defines)(x, "__headerOrder__"):  #319 (line in Coconut source)

                    return list(method(x, "__headerOrder__")())  #319 (line in Coconut source)
                else:  #319 (line in Coconut source)
                    _coconut_match_check_6 = False  #319 (line in Coconut source)

        if not _coconut_match_check_6:  #320 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #320 (line in Coconut source)
            if TYPE_CHECKING:  #320 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #320 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #320 (line in Coconut source)
                x = _coconut_sentinel  #320 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #320 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_71  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_6 = True  #320 (line in Coconut source)
            if _coconut_match_check_6:  #320 (line in Coconut source)
                x = _coconut_match_set_name_x  #320 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #320 (line in Coconut source)

                    return _coconut_tail_call_of(genericHeaderOrder)(defaultOptions, x)  #320 (line in Coconut source)
                else:  #320 (line in Coconut source)
                    _coconut_match_check_6 = False  #320 (line in Coconut source)

        if not _coconut_match_check_6:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #321 (line in Coconut source)
            if TYPE_CHECKING:  #321 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #321 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #321 (line in Coconut source)
                x = _coconut_sentinel  #321 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #321 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #321 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_72  #321 (line in Coconut source)
                if not _coconut_match_kwargs:  #321 (line in Coconut source)
                    _coconut_match_check_6 = True  #321 (line in Coconut source)
            if _coconut_match_check_6:  #321 (line in Coconut source)
                x = _coconut_match_set_name_x  #321 (line in Coconut source)

                raise TypeError(f"no DefaultOrdered instance for {_type_name(x)}")  #322 (line in Coconut source)



        if _coconut_match_check_6 is False:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def headerOrder:', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)




def genericToRecord(_: Options, x: T.Any) -> T.List[str]:  #325 (line in Coconut source)
    """
    genericToRecord :: (Generic a, GToRecord (Rep a) Field) => Options -> a -> Record
    """  #328 (line in Coconut source)
    return [toField(field) for field in x]  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToRecord)  #325 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def genericParseRecord(_: Options, tp: TypeForm[_coconut_typevar_A_4], rec: Record) -> Either[str, _coconut_typevar_A_4]:  #332 (line in Coconut source)
    """
    genericParseRecord :: (Generic a, GFromRecord (Rep a)) => Options -> Record -> Parser a
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(parseRecord)(tp, rec)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseRecord)  #332 (line in Coconut source)


def genericToNamedRecord(opts: Options, x: T.Any) -> NamedRecord:  #339 (line in Coconut source)
    """
    genericToNamedRecord :: (Generic a, GToRecord (Rep a) (Name, Field)) => Options -> a -> NamedRecord
    """  #342 (line in Coconut source)
    return {opts.fieldLabelModifier(name): toField(getattr(x, name)) for name in x._fields}  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToNamedRecord)  #339 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #346 (line in Coconut source)

@_coconut_tco  #346 (line in Coconut source)
def genericParseNamedRecord(opts: Options, tp: TypeForm[_coconut_typevar_A_5], rec: NamedRecord) -> Either[str, _coconut_typevar_A_5]:  #346 (line in Coconut source)
    """
    genericParseNamedRecord :: (Generic a, GFromNamedRecord (Rep a)) => Options -> NamedRecord -> Parser a
    -- (a field that isn't there gets its default, if it has one)
    """  #350 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_3 = type_parts(tp)  #356 (line in Coconut source)
    _coconut_where_labels_0 = [(name, opts.fieldLabelModifier(name), tp2) for name, tp2 in field_types(_coconut_where_origin_3, _coconut_where_args_3).items()]  #357 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda fields: _coconut_where_origin_3(*fields), _collect(  #351 (line in Coconut source)
        (Right(_coconut_where_origin_3._field_defaults[name]) if label not in rec and name in _coconut_where_origin_3._field_defaults  #352 (line in Coconut source)
        else field(rec, label, tp2)  #353 (line in Coconut source)
        for name, label, tp2 in _coconut_where_labels_0)))  #354 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseNamedRecord)  #346 (line in Coconut source)


def genericHeaderOrder(opts: Options, x: T.Any) -> T.List[str]:  #360 (line in Coconut source)
    """
    genericHeaderOrder :: (Generic a, GToNamedRecordHeader (Rep a)) => Options -> a -> Header
    """  #363 (line in Coconut source)
    return [opts.fieldLabelModifier(name) for name in x._fields]  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericHeaderOrder)  #360 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #370 (line in Coconut source)
class _Deriver(T.Protocol):  #367 (line in Coconut source)
    """A decorator that returns the type it's given."""  #368 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_6, /) -> _coconut_typevar_A_6:  #370 (line in Coconut source)
        ...  #370 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #370 (line in Coconut source)

def deriveCSV(opts: Options) -> _Deriver:  #373 (line in Coconut source)
    """
    A decorator for a data type that names its columns as opts say, like
        instance ToNamedRecord a where toNamedRecord = genericToNamedRecord opts
        instance FromNamedRecord a where parseNamedRecord = genericParseNamedRecord opts
        instance DefaultOrdered a where headerOrder = genericHeaderOrder opts
    """  #379 (line in Coconut source)
    return _coconut_partial(_derive_csv, opts)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveCSV)  #373 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #383 (line in Coconut source)

def _derive_csv(opts: Options, tp: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #383 (line in Coconut source)
    @instance(tp)  #384 (line in Coconut source)
    class _Derived():  #385 (line in Coconut source)
        @_coconut_tco  #386 (line in Coconut source)
        def __toNamedRecord__(self) -> NamedRecord:  #386 (line in Coconut source)
            return _coconut_tail_call_of(genericToNamedRecord)(opts, self)  #386 (line in Coconut source)


        @classmethod  #388 (line in Coconut source)
        @_coconut_tco  #389 (line in Coconut source)
        def __parseNamedRecord__(cls, rec: NamedRecord, *args: T.Any) -> Either:  #389 (line in Coconut source)
            return _coconut_tail_call_of(genericParseNamedRecord)(opts, T.cast(T.Any, cls)[args] if args else cls, rec)  #390 (line in Coconut source)


        @classmethod  #392 (line in Coconut source)
        @_coconut_tco  #393 (line in Coconut source)
        def __headerOrder__(cls) -> T.List[str]:  #393 (line in Coconut source)
            return _coconut_tail_call_of(genericHeaderOrder)(opts, cls)  #393 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"NamedRecord": lambda: NamedRecord, "T": lambda: T, "Either": lambda: Either, "str": lambda: str})  #393 (line in Coconut source)

    return tp  #395 (line in Coconut source)


# Taking records apart, and building them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_csv)  #383 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def index(rec: Record, i: int, tp: T.Any=str) -> Either[str, T.Any]:  #401 (line in Coconut source)
    """
    (.!) :: FromField a => Record -> Int -> Parser a
    -- the field at i, as a tp
    """  #405 (line in Coconut source)
    if 0 <= i < len(rec):  #406 (line in Coconut source)
        return _coconut_tail_call_of(_in)(f"field {i + 1}", parseField(tp, rec[i]))  #406 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"invalid field index {i}")  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #401 (line in Coconut source)


unsafeIndex = index  #409 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def field(rec: NamedRecord, name: str, tp: T.Any=str) -> Either[str, T.Any]:  #412 (line in Coconut source)
    """
    (.:) :: FromField a => NamedRecord -> ByteString -> Parser a
    -- the field with a name, as a tp
    """  #416 (line in Coconut source)
    if name in rec:  #417 (line in Coconut source)
        return _coconut_tail_call_of(_in)(f'field "{name}"', parseField(tp, rec[name]))  #417 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'no field named "{name}"')  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #412 (line in Coconut source)


lookup = field  #420 (line in Coconut source)


def record(fields: _coconut.typing.Iterable[str]) -> T.List[str]:  #423 (line in Coconut source)
    """
    record :: [ByteString] -> Record
    """  #426 (line in Coconut source)
    return list(fields)  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #423 (line in Coconut source)


def namedField(name: str, x: T.Any) -> (_coconut.typing.Tuple[str, str]):  #430 (line in Coconut source)
    """
    (.=) :: ToField a => ByteString -> a -> (ByteString, ByteString)
    """  #433 (line in Coconut source)
    return (name, toField(x))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedField)  #430 (line in Coconut source)


def namedRecord(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> NamedRecord:  #437 (line in Coconut source)
    """
    namedRecord :: [(ByteString, ByteString)] -> NamedRecord
    """  #440 (line in Coconut source)
    return dict(pairs)  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedRecord)  #437 (line in Coconut source)


def header(names: _coconut.typing.Iterable[str]) -> T.List[str]:  #444 (line in Coconut source)
    """
    header :: [ByteString] -> Header
    """  #447 (line in Coconut source)
    return list(names)  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #444 (line in Coconut source)


def runParser(p: Either[str, T.Any]) -> Either[str, T.Any]:  #451 (line in Coconut source)
    """
    runParser :: Parser a -> Either String a
    -- (parsers are just Eithers here)
    """  #455 (line in Coconut source)
    return p  #456 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #451 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def _text(s: _coconut.typing.Union[str, bytes]) -> str:  #462 (line in Coconut source)
    if (isinstance)(s, str):  #463 (line in Coconut source)
        return s  #463 (line in Coconut source)
    return _coconut_tail_call_of(bytes(s).decode)("utf-8-sig", errors="surrogateescape")  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #462 (line in Coconut source)


def _records(opts: DecodeOptions, lines: _coconut.typing.Iterable[str]) -> _coconut.typing.Iterable[Either[str, T.List[str]]]:  #466 (line in Coconut source)
    """The records in some lines, skipping blank ones, and ending with a Left if they're malformed."""  #467 (line in Coconut source)
    try:  #468 (line in Coconut source)
        yield from (Right(rec) for rec in _csv.reader(lines, delimiter=opts.decDelimiter, strict=True) if rec)  #469 (line in Coconut source)
    except _csv.Error as err:  #470 (line in Coconut source)
        yield Left(f"parse error: {err}")  #471 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_records)  #466 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def _all_records(opts: DecodeOptions, s: _coconut.typing.Union[str, bytes]) -> Either[str, T.List[T.List[str]]]:  #474 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(_records(opts, _io.StringIO(_text(s), newline="")))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_records)  #474 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def _converted(parser: _coconut.typing.Callable[[T.Any], Either], i: int, rec: T.Any) -> Either:  #478 (line in Coconut source)
    return _coconut_tail_call_of(_in)(  #478 (line in Coconut source)
        f"conversion error in record {i}", parser(rec))  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #478 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #483 (line in Coconut source)

@_coconut_tco  #483 (line in Coconut source)
def decode(tp: TypeForm[_coconut_typevar_A_8], hasHeader: HeaderOption, s: _coconut.typing.Union[str, bytes]) -> Either[str, T.List[_coconut_typevar_A_8]]:  #483 (line in Coconut source)
    """
    decode :: FromRecord a => HasHeader -> ByteString -> Either String (Vector a)
    -- s as a list of tps, skipping its header if it has one
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(decodeWith)(defaultDecodeOptions, tp, hasHeader, s)  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #483 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #491 (line in Coconut source)

@_coconut_tco  #491 (line in Coconut source)
def decodeWith(  #491 (line in Coconut source)
    opts: DecodeOptions, tp: TypeForm[_coconut_typevar_A_9], hasHeader: HeaderOption, s: _coconut.typing.Union[str, bytes]  #492 (line in Coconut source)
    ) -> Either[str, T.List[_coconut_typevar_A_9]]:  #493 (line in Coconut source)
    """
    decodeWith :: FromRecord a => DecodeOptions -> HasHeader -> ByteString -> Either String (Vector a)
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(decodeWithP)(_coconut_partial(parseRecord, tp), opts, hasHeader, s)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWith)  #491 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def decodeWithP(  #500 (line in Coconut source)
    parser: _coconut.typing.Callable[[T.List[str]], Either[str, T.Any]], opts: DecodeOptions, hasHeader: HeaderOption, s: _coconut.typing.Union[str, bytes]  #501 (line in Coconut source)
    ) -> Either[str, T.List[T.Any]]:  #502 (line in Coconut source)
    """
    decodeWithP :: (Record -> Parser a) -> DecodeOptions -> HasHeader -> ByteString -> Either String (Vector a)
    """  #505 (line in Coconut source)
    _coconut_where_skipped_0 = 0 if (isinstance)(hasHeader, NoHeader) else 1  #507 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_all_records(opts, s), (lambda recs: _collect(starmap(_coconut_partial(_converted, parser), enumerate(recs[_coconut_where_skipped_0:], 1)))))  #506 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWithP)  #500 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #510 (line in Coconut source)

@_coconut_tco  #510 (line in Coconut source)
def decodeByName(tp: TypeForm[_coconut_typevar_A_10], s: _coconut.typing.Union[str, bytes]) -> Either[str, (_coconut.typing.Tuple[T.List[str], T.List[_coconut_typevar_A_10]])]:  #510 (line in Coconut source)
    """
    decodeByName :: FromNamedRecord a => ByteString -> Either String (Header, Vector a)
    -- s as its header and a list of tps
    """  #514 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWith)(defaultDecodeOptions, tp, s)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByName)  #510 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def decodeByNameWith(  #518 (line in Coconut source)
    opts: DecodeOptions, tp: T.Any, s: _coconut.typing.Union[str, bytes]  #519 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[T.List[str], T.List[T.Any]])]:  #520 (line in Coconut source)
    """
    decodeByNameWith :: FromNamedRecord a => DecodeOptions -> ByteString -> Either String (Header, Vector a)
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWithP)(_coconut_partial(parseNamedRecord, tp), opts, s)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWith)  #518 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def decodeByNameWithP(  #527 (line in Coconut source)
    parser: _coconut.typing.Callable[[NamedRecord], Either[str, T.Any]], opts: DecodeOptions, s: _coconut.typing.Union[str, bytes]  #528 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[T.List[str], T.List[T.Any]])]:  #529 (line in Coconut source)
    """
    decodeByNameWithP :: (NamedRecord -> Parser a) -> DecodeOptions -> ByteString -> Either String (Header, Vector a)
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_all_records(opts, s), _coconut_partial(_with_header, parser))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWithP)  #527 (line in Coconut source)


if TYPE_CHECKING:  #536 (line in Coconut source)
    @_coconut_tco  #536 (line in Coconut source)
    def _with_header(parser: _coconut.typing.Callable[[NamedRecord], Either], recs: T.List[T.List[str]]) -> Either:  #536 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #536 (line in Coconut source)
else:  #536 (line in Coconut source)
    @_coconut_tco  #536 (line in Coconut source)
    @_coconut_match_params('2 parser, recs', {"parser": '_coconut.typing.Callable[[NamedRecord], Either]', "recs": 'T.List[T.List[str]]', "return": 'Either'})  #537 (line in Coconut source)
    def _with_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #536 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #536 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #536 (line in Coconut source)

        if TYPE_CHECKING:  #536 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #536 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #536 (line in Coconut source)
        if not _coconut_match_check_7:  #538 (line in Coconut source)
            if _coconut_match_args_len == 2:  #538 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #538 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_73) == 0):  #538 (line in Coconut source)
                    if not _coconut_match_kwargs:  #538 (line in Coconut source)
                        _coconut_match_check_7 = True  #538 (line in Coconut source)
            if _coconut_match_check_7:  #538 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types)):  #538 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_header:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #538 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parse error: there is no header")  #538 (line in Coconut source)

        if not _coconut_match_check_7:  #539 (line in Coconut source)
            if TYPE_CHECKING:  #539 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #539 (line in Coconut source)
                _coconut_match_set_name_parser = _coconut_sentinel  #539 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_sentinel  #539 (line in Coconut source)
                _coconut_match_set_name_recs = _coconut_sentinel  #539 (line in Coconut source)
                parser = _coconut_sentinel  #539 (line in Coconut source)
                names = _coconut_sentinel  #539 (line in Coconut source)
                recs = _coconut_sentinel  #539 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("parser" not in _coconut_match_kwargs):  #539 (line in Coconut source)
                _coconut_match_set_name_parser = _coconut_match_args[0]  #539 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1]  #539 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_74) >= 1):  #539 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_74[0]  #539 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut.list(_coconut_match_temp_74)[1:]  #539 (line in Coconut source)
                    _coconut_match_set_name_recs = _coconut_match_temp_75  #539 (line in Coconut source)
                    if not _coconut_match_kwargs:  #539 (line in Coconut source)
                        _coconut_match_check_7 = True  #539 (line in Coconut source)
            if _coconut_match_check_7:  #539 (line in Coconut source)
                parser = _coconut_match_set_name_parser  #539 (line in Coconut source)
                names = _coconut_match_set_name_names  #539 (line in Coconut source)
                recs = _coconut_match_set_name_recs  #539 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #539 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_header:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #539 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda rows: (names, rows),  #541 (line in Coconut source)
                    _collect(starmap(_coconut_partial(_converted, parser), enumerate(map(lambda rec: dict(zip(names, rec)), recs), 1))))  #540 (line in Coconut source)


# Encoding:



        if _coconut_match_check_7 is False:  #536 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_header:', _coconut_match_args, _coconut_match_kwargs)  #536 (line in Coconut source)




def _quoted(opts: EncodeOptions, s: str) -> str:  #548 (line in Coconut source)
    return (  #549 (line in Coconut source)
        '"' + s.replace('"', '""') + '"'  #550 (line in Coconut source)
        if (isinstance)(opts.encQuoting, QuoteAll) or  #551 (line in Coconut source)
        (isinstance)(opts.encQuoting, QuoteMinimal) and any((c in s for c in ('"', "\n", "\r", opts.encDelimiter)))  #552 (line in Coconut source)
        else s)  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #548 (line in Coconut source)


def _line(opts: EncodeOptions, rec: Record) -> str:  #557 (line in Coconut source)
    return (  #558 (line in Coconut source)
        '""' if list(rec) == ["",] and not (isinstance)(opts.encQuoting, QuoteNone)  #560 (line in Coconut source)
        else opts.encDelimiter.join((_quoted(opts, s) for s in rec))  #561 (line in Coconut source)
        ) + ("\r\n" if opts.encUseCrLf else "\n")  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #557 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def encode(rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #565 (line in Coconut source)
    """
    encode :: ToRecord a => [a] -> ByteString
    """  #568 (line in Coconut source)
    return _coconut_tail_call_of(encodeWith)(defaultEncodeOptions, rows)  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #565 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def encodeWith(opts: EncodeOptions, rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #572 (line in Coconut source)
    """
    encodeWith :: ToRecord a => EncodeOptions -> [a] -> ByteString
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of("".join((_line(opts, toRecord(row)) for row in rows)).encode)(errors="surrogateescape")  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeWith)  #572 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def encodeByName(names: Header, rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #579 (line in Coconut source)
    """
    encodeByName :: ToNamedRecord a => Header -> [a] -> ByteString
    -- the columns of rows that names lists, in that order
    """  #583 (line in Coconut source)
    return _coconut_tail_call_of(encodeByNameWith)(defaultEncodeOptions, names, rows)  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByName)  #579 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def encodeByNameWith(opts: EncodeOptions, names: Header, rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #587 (line in Coconut source)
    """
    encodeByNameWith :: ToNamedRecord a => EncodeOptions -> Header -> [a] -> ByteString
    """  #590 (line in Coconut source)
    _coconut_where_first_0 = [_line(opts, names),] if opts.encIncludeHeader else []  #592 (line in Coconut source)


    return _coconut_tail_call_of("".join(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_first_0), lambda: (_line(opts, _in_order(names, toNamedRecord(row))) for row in rows))))).encode)(errors="surrogateescape")  #591 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByNameWith)  #587 (line in Coconut source)


def _in_order(names: Header, rec: NamedRecord) -> T.List[str]:  #595 (line in Coconut source)
    missing = [name for name in names if name not in rec]  #596 (line in Coconut source)
    if missing:  #597 (line in Coconut source)
        raise KeyError(f"the header has fields that the record {dict(rec)!r} doesn't: {missing!r}")  #598 (line in Coconut source)
    return [rec[name] for name in names]  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #595 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def encodeDefaultOrderedByName(rows: _coconut.typing.Iterable[T.Any], tp: T.Any=None) -> bytes:  #602 (line in Coconut source)
    """
    encodeDefaultOrderedByName :: (DefaultOrdered a, ToNamedRecord a) => [a] -> ByteString
    -- encodeByName, with the header from the type of the rows (without any
    --  rows, there's only a header if tp says what their type is)
    """  #607 (line in Coconut source)
    return _coconut_tail_call_of(encodeDefaultOrderedByNameWith)(defaultEncodeOptions, rows, tp)  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByName)  #602 (line in Coconut source)


@_coconut_tco  #611 (line in Coconut source)
def encodeDefaultOrderedByNameWith(opts: EncodeOptions, rows: _coconut.typing.Iterable[T.Any], tp: T.Any=None) -> bytes:  #611 (line in Coconut source)
    """
    encodeDefaultOrderedByNameWith :: (DefaultOrdered a, ToNamedRecord a) => EncodeOptions -> [a] -> ByteString
    """  #614 (line in Coconut source)
    _coconut_where_items_1 = list(rows)  #616 (line in Coconut source)


    if _coconut_where_items_1 or tp is not None:  #615 (line in Coconut source)
        return _coconut_tail_call_of(encodeByNameWith)(opts, headerOrder(type_parts(tp)[0] if tp is not None else _coconut_where_items_1[0]), _coconut_where_items_1)  #615 (line in Coconut source)
    return b""  #615 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByNameWith)  #611 (line in Coconut source)


__all__ = [  #619 (line in Coconut source)
    "field",  #620 (line in Coconut source)
    "namedField",  #621 (line in Coconut source)
    "HeaderOption",  #622 (line in Coconut source)
    "Quoting",  #623 (line in Coconut source)
    "DecodeOptions",  #624 (line in Coconut source)
    "EncodeOptions",  #625 (line in Coconut source)
    "Options",  #626 (line in Coconut source)
    "defaultDecodeOptions",  #627 (line in Coconut source)
    "defaultEncodeOptions",  #628 (line in Coconut source)
    "defaultOptions",  #629 (line in Coconut source)
    "Only",  #630 (line in Coconut source)
    "fromOnly",  #631 (line in Coconut source)
    "toField",  #632 (line in Coconut source)
    "parseField",  #633 (line in Coconut source)
    "toRecord",  #634 (line in Coconut source)
    "parseRecord",  #635 (line in Coconut source)
    "toNamedRecord",  #636 (line in Coconut source)
    "parseNamedRecord",  #637 (line in Coconut source)
    "headerOrder",  #638 (line in Coconut source)
    "genericToRecord",  #639 (line in Coconut source)
    "genericParseRecord",  #640 (line in Coconut source)
    "genericToNamedRecord",  #641 (line in Coconut source)
    "genericParseNamedRecord",  #642 (line in Coconut source)
    "genericHeaderOrder",  #643 (line in Coconut source)
    "deriveCSV",  #644 (line in Coconut source)
    "index",  #645 (line in Coconut source)
    "unsafeIndex",  #646 (line in Coconut source)
    "lookup",  #647 (line in Coconut source)
    "record",  #648 (line in Coconut source)
    "namedRecord",  #649 (line in Coconut source)
    "header",  #650 (line in Coconut source)
    "runParser",  #651 (line in Coconut source)
    "decode",  #652 (line in Coconut source)
    "decodeWith",  #653 (line in Coconut source)
    "decodeWithP",  #654 (line in Coconut source)
    "decodeByName",  #655 (line in Coconut source)
    "decodeByNameWith",  #656 (line in Coconut source)
    "decodeByNameWithP",  #657 (line in Coconut source)
    "encode",  #658 (line in Coconut source)
    "encodeWith",  #659 (line in Coconut source)
    "encodeByName",  #660 (line in Coconut source)
    "encodeByNameWith",  #661 (line in Coconut source)
    "encodeDefaultOrderedByName",  #662 (line in Coconut source)
    "encodeDefaultOrderedByNameWith"]  #663 (line in Coconut source)
