#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5b75a280

# Compiled with Coconut version 3.4.0-post_dev13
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
_coconut_header_info = ('3.4.0-post_dev13', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.util import _union_variants  #50 (line in Coconut source)
from prelude.util import type_parts  #50 (line in Coconut source)
from prelude.util import field_types  #50 (line in Coconut source)


# Fields are strs, a Record is a list of them, and a NamedRecord is a dict.
if TYPE_CHECKING:  #54 (line in Coconut source)
    Field: _coconut.typing.TypeAlias = 'str'  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    Field = _coconut_type_alias('Field', 'str', _coconut.globals())  #54 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    Name: _coconut.typing.TypeAlias = 'str'  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    Name = _coconut_type_alias('Name', 'str', _coconut.globals())  #55 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    Header: _coconut.typing.TypeAlias = '_coconut.typing.Sequence[Name]'  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Header = _coconut_type_alias('Header', '_coconut.typing.Sequence[Name]', _coconut.globals())  #56 (line in Coconut source)

if TYPE_CHECKING:  #57 (line in Coconut source)
    Record: _coconut.typing.TypeAlias = '_coconut.typing.Sequence[Field]'  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    Record = _coconut_type_alias('Record', '_coconut.typing.Sequence[Field]', _coconut.globals())  #57 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    NamedRecord: _coconut.typing.TypeAlias = 'T.Mapping[Name, Field]'  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    NamedRecord = _coconut_type_alias('NamedRecord', 'T.Mapping[Name, Field]', _coconut.globals())  #58 (line in Coconut source)



class _coconut_union_HeaderOption(_coconut.union_base):  #61 (line in Coconut source)
    """
    data HasHeader = HasHeader | NoHeader
    -- whether decode should skip a header
    """  #65 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HasHeader], _coconut.typing.Type[NoHeader]], ...]]'  #61 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HeaderOption]]'  #61 (line in Coconut source)
    else:  #61 (line in Coconut source)
        _coconut_union_variants = ('HasHeader', 'NoHeader')  #61 (line in Coconut source)
_coconut.class_named(_coconut_py_str('HeaderOption'))(_coconut_union_HeaderOption)  #61 (line in Coconut source)
class HasHeader(_coconut_union_HeaderOption, _coconut.collections.namedtuple("HasHeader", ()), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ()  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

class NoHeader(_coconut_union_HeaderOption, _coconut.collections.namedtuple("NoHeader", ()), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ()  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)



if TYPE_CHECKING:  #61 (line in Coconut source)
    HeaderOption = HasHeader | NoHeader  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    _coconut_union_HeaderOption.__union_variants__ = (HasHeader, NoHeader)  #61 (line in Coconut source)
    _coconut_union_HeaderOption.__union__ = _coconut_union_HeaderOption  #61 (line in Coconut source)
    HeaderOption = _coconut_union_HeaderOption  #61 (line in Coconut source)

class _coconut_union_Quoting(_coconut.union_base):  #70 (line in Coconut source)
    """
    data Quoting = QuoteNone | QuoteMinimal | QuoteAll
    -- which fields to quote: QuoteMinimal quotes the ones that need it
    """  #74 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[QuoteNone], _coconut.typing.Type[QuoteMinimal], _coconut.typing.Type[QuoteAll]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Quoting]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('QuoteNone', 'QuoteMinimal', 'QuoteAll')  #70 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Quoting'))(_coconut_union_Quoting)  #70 (line in Coconut source)
class QuoteNone(_coconut_union_Quoting, _coconut.collections.namedtuple("QuoteNone", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

class QuoteMinimal(_coconut_union_Quoting, _coconut.collections.namedtuple("QuoteMinimal", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)

class QuoteAll(_coconut_union_Quoting, _coconut.collections.namedtuple("QuoteAll", ()), _coconut.union_variant):  #77 (line in Coconut source)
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



if TYPE_CHECKING:  #70 (line in Coconut source)
    Quoting = QuoteNone | QuoteMinimal | QuoteAll  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_Quoting.__union_variants__ = (QuoteNone, QuoteMinimal, QuoteAll)  #70 (line in Coconut source)
    _coconut_union_Quoting.__union__ = _coconut_union_Quoting  #70 (line in Coconut source)
    Quoting = _coconut_union_Quoting  #70 (line in Coconut source)

class DecodeOptions(_coconut.typing.NamedTuple("DecodeOptions", [("decDelimiter", 'str')])):  #80 (line in Coconut source)
    """
    data DecodeOptions = DecodeOptions {decDelimiter :: Word8}
    """  #83 (line in Coconut source)


    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('decDelimiter',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        decDelimiter: str  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decDelimiter,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    def __new__(cls, decDelimiter: str=","):  #80 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (decDelimiter,))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #80 (line in Coconut source)
        _field_defaults = {"decDelimiter": __new__.__defaults__[0]}  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decDelimiter',))  #80 (line in Coconut source)

class EncodeOptions(_coconut.typing.NamedTuple("EncodeOptions", [("encDelimiter", 'str'), ("encUseCrLf", 'bool'), ("encIncludeHeader", 'bool'), ("encQuoting", 'Quoting')])):  #86 (line in Coconut source)
    """
    data EncodeOptions = EncodeOptions {encDelimiter :: Word8, encUseCrLf :: Bool, ...}
    """  #94 (line in Coconut source)


    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('encDelimiter', 'encUseCrLf', 'encIncludeHeader', 'encQuoting')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        encDelimiter: str  #86 (line in Coconut source)
        encUseCrLf: bool  #86 (line in Coconut source)
        encIncludeHeader: bool  #86 (line in Coconut source)
        encQuoting: Quoting  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encDelimiter, encUseCrLf, encIncludeHeader, encQuoting,) = _coconut.data_field_getters(4)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    def __new__(cls, encDelimiter: str=",", encUseCrLf: bool=True, encIncludeHeader: bool=True, encQuoting: Quoting=QuoteMinimal()):  #86 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (encDelimiter, encUseCrLf, encIncludeHeader, encQuoting))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #86 (line in Coconut source)
        _field_defaults = {"encDelimiter": __new__.__defaults__[0], "encUseCrLf": __new__.__defaults__[1], "encIncludeHeader": __new__.__defaults__[2], "encQuoting": __new__.__defaults__[3]}  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encDelimiter', 'encUseCrLf', 'encIncludeHeader', 'encQuoting'))  #86 (line in Coconut source)

class Options(_coconut.typing.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]')])):  #97 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String}
    -- how a data type's fields are named in a header
    """  #101 (line in Coconut source)


#: defaultDecodeOptions :: DecodeOptions
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    def __new__(cls, fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident):  #97 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier,))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #97 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0]}  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier',))  #97 (line in Coconut source)

defaultDecodeOptions = DecodeOptions()  #105 (line in Coconut source)

#: defaultEncodeOptions :: EncodeOptions
defaultEncodeOptions = EncodeOptions()  #108 (line in Coconut source)

#: defaultOptions :: Options
defaultOptions = Options()  #111 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #114 (line in Coconut source)
if TYPE_CHECKING:  #114 (line in Coconut source)
    class _coconut_data_fields_Only(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #114 (line in Coconut source)
        __match_args__ = ('fromOnly',)  #114 (line in Coconut source)
        def __new__(cls, fromOnly: '_coconut_typevar_A_0'):  #114 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #114 (line in Coconut source)
        @_coconut.property  #114 (line in Coconut source)
        def fromOnly(self) -> '_coconut_typevar_A_0':  #114 (line in Coconut source)
            raise _coconut.NotImplementedError()  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    class _coconut_data_fields_Only(_coconut.typing.NamedTuple("Only", [("fromOnly", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #114 (line in Coconut source)
        __slots__ = ()  #114 (line in Coconut source)
class Only(_coconut_data_fields_Only[_coconut_typevar_A_0], Wrapper, _coconut.typing.Generic[_coconut_typevar_A_0]):  #114 (line in Coconut source)
    """
    newtype Only a = Only {fromOnly :: a}
    -- a record with one field
    """  #118 (line in Coconut source)


    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('fromOnly',)  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        fromOnly: _coconut_typevar_A_0  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromOnly,) = _coconut.data_field_getters(1)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromOnly',))  #114 (line in Coconut source)

fromOnly = ((lambda _coconut_obj: _coconut_obj.fromOnly) if TYPE_CHECKING else _coconut.operator.attrgetter("fromOnly"))  #121 (line in Coconut source)


# Fields:


if TYPE_CHECKING:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def toField(x: T.Any) -> str:  #127 (line in Coconut source)
        """
    toField :: ToField a => a -> Field
    """  #127 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #130 (line in Coconut source)
    def toField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """
    toField :: ToField a => a -> Field
    """  #127 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #127 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #127 (line in Coconut source)
        while True:  #127 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #127 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #127 (line in Coconut source)
            if not _coconut_match_check_0:  #132 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #132 (line in Coconut source)
                if TYPE_CHECKING:  #132 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #132 (line in Coconut source)
                    x = _coconut_sentinel  #132 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #132 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #132 (line in Coconut source)
                    if not _coconut_match_kwargs:  #132 (line in Coconut source)
                        _coconut_match_check_0 = True  #132 (line in Coconut source)
                if _coconut_match_check_0:  #132 (line in Coconut source)
                    x = _coconut_match_set_name_x  #132 (line in Coconut source)
                    if (defines)(x, "__toField__"):  #132 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toField__"))()  #132 (line in Coconut source)
                    else:  #132 (line in Coconut source)
                        _coconut_match_check_0 = False  #132 (line in Coconut source)

            if not _coconut_match_check_0:  #133 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
                if TYPE_CHECKING:  #133 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #133 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #133 (line in Coconut source)
                    x = _coconut_sentinel  #133 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #133 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, str):  #133 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_0 = True  #133 (line in Coconut source)
                if _coconut_match_check_0:  #133 (line in Coconut source)
                    x = _coconut_match_set_name_x  #133 (line in Coconut source)

                    return str(x)  #133 (line in Coconut source)

            if not _coconut_match_check_0:  #134 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
                if TYPE_CHECKING:  #134 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #134 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #134 (line in Coconut source)
                    x = _coconut_sentinel  #134 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #134 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, bool):  #134 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_0 = True  #134 (line in Coconut source)
                if _coconut_match_check_0:  #134 (line in Coconut source)
                    x = _coconut_match_set_name_x  #134 (line in Coconut source)

                    return "true" if x else "false"  #134 (line in Coconut source)

            if not _coconut_match_check_0:  #135 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
                if TYPE_CHECKING:  #135 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #135 (line in Coconut source)
                    x = _coconut_sentinel  #135 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #135 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, float):  #135 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_0 = True  #135 (line in Coconut source)
                if _coconut_match_check_0:  #135 (line in Coconut source)
                    x = _coconut_match_set_name_x  #135 (line in Coconut source)

                    return repr(x)  #135 (line in Coconut source)

            if not _coconut_match_check_0:  #136 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
                if TYPE_CHECKING:  #136 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #136 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #136 (line in Coconut source)
                    x = _coconut_sentinel  #136 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #136 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, int):  #136 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_0 = True  #136 (line in Coconut source)
                if _coconut_match_check_0:  #136 (line in Coconut source)
                    x = _coconut_match_set_name_x  #136 (line in Coconut source)

                    return str(x)  #136 (line in Coconut source)

            if not _coconut_match_check_0:  #137 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
                if TYPE_CHECKING:  #137 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #137 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #137 (line in Coconut source)
                    x = _coconut_sentinel  #137 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #137 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, (bytes, bytearray)):  #137 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_0 = True  #137 (line in Coconut source)
                if _coconut_match_check_0:  #137 (line in Coconut source)
                    x = _coconut_match_set_name_x  #137 (line in Coconut source)

                    return _coconut_tail_call_of(x.decode)(errors="surrogateescape")  #137 (line in Coconut source)

            if not _coconut_match_check_0:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #138 (line in Coconut source)
                if TYPE_CHECKING:  #138 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #138 (line in Coconut source)
                if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_0 = True  #138 (line in Coconut source)
                if _coconut_match_check_0:  #138 (line in Coconut source)

                    return ""  #138 (line in Coconut source)

            if not _coconut_match_check_0:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
                if TYPE_CHECKING:  #139 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #139 (line in Coconut source)
                if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Nothing):  #139 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  #139 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_0 = True  #139 (line in Coconut source)
                if _coconut_match_check_0:  #139 (line in Coconut source)

                    return ""  #139 (line in Coconut source)

            if not _coconut_match_check_0:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
                if TYPE_CHECKING:  #140 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #140 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #140 (line in Coconut source)
                    y = _coconut_sentinel  #140 (line in Coconut source)
                if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #140 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Just):  #140 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  #140 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #140 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_9[0]  #140 (line in Coconut source)
                            if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                _coconut_match_check_0 = True  #140 (line in Coconut source)
                if _coconut_match_check_0:  #140 (line in Coconut source)
                    y = _coconut_match_set_name_y  #140 (line in Coconut source)

                    try:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #140 (line in Coconut source)
                    except _coconut.NameError:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = False  #140 (line in Coconut source)
                    if _coconut_tre_check_0:  #140 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #140 (line in Coconut source)
                        continue  #140 (line in Coconut source)
                    else:  #140 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(y)  #140 (line in Coconut source)


            if not _coconut_match_check_0:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
                if TYPE_CHECKING:  #141 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #141 (line in Coconut source)
                    _coconut_match_set_name_l = _coconut_sentinel  #141 (line in Coconut source)
                    l = _coconut_sentinel  #141 (line in Coconut source)
                if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #141 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Left):  #141 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  #141 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #141 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_11[0]  #141 (line in Coconut source)
                            if not _coconut_match_kwargs:  #141 (line in Coconut source)
                                _coconut_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_match_check_0:  #141 (line in Coconut source)
                    l = _coconut_match_set_name_l  #141 (line in Coconut source)

                    try:  #141 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #141 (line in Coconut source)
                    except _coconut.NameError:  #141 (line in Coconut source)
                        _coconut_tre_check_0 = False  #141 (line in Coconut source)
                    if _coconut_tre_check_0:  #141 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(l)  #141 (line in Coconut source)
                        continue  #141 (line in Coconut source)
                    else:  #141 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(l)  #141 (line in Coconut source)


            if not _coconut_match_check_0:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
                if TYPE_CHECKING:  #142 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #142 (line in Coconut source)
                    r = _coconut_sentinel  #142 (line in Coconut source)
                if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #142 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Right):  #142 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  #142 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #142 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_13[0]  #142 (line in Coconut source)
                            if not _coconut_match_kwargs:  #142 (line in Coconut source)
                                _coconut_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_match_check_0:  #142 (line in Coconut source)
                    r = _coconut_match_set_name_r  #142 (line in Coconut source)

                    try:  #142 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #142 (line in Coconut source)
                    except _coconut.NameError:  #142 (line in Coconut source)
                        _coconut_tre_check_0 = False  #142 (line in Coconut source)
                    if _coconut_tre_check_0:  #142 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(r)  #142 (line in Coconut source)
                        continue  #142 (line in Coconut source)
                    else:  #142 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(r)  #142 (line in Coconut source)


            if not _coconut_match_check_0:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
                if TYPE_CHECKING:  #143 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #143 (line in Coconut source)
                    x = _coconut_sentinel  #143 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, Wrapper):  #143 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_match_check_0:  #143 (line in Coconut source)
                    x = _coconut_match_set_name_x  #143 (line in Coconut source)

                    try:  #143 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #143 (line in Coconut source)
                    except _coconut.NameError:  #143 (line in Coconut source)
                        _coconut_tre_check_0 = False  #143 (line in Coconut source)
                    if _coconut_tre_check_0:  #143 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #143 (line in Coconut source)
                        continue  #143 (line in Coconut source)
                    else:  #143 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(x.unwrap())  #143 (line in Coconut source)


            if not _coconut_match_check_0:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
                if TYPE_CHECKING:  #144 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #144 (line in Coconut source)
                    x = _coconut_sentinel  #144 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #144 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_0 = True  #144 (line in Coconut source)
                if _coconut_match_check_0:  #144 (line in Coconut source)
                    x = _coconut_match_set_name_x  #144 (line in Coconut source)
                    if (hasattr)(x, "_fields") and not x._fields:  #144 (line in Coconut source)

                        return type(x).__name__  #144 (line in Coconut source)
                    else:  #144 (line in Coconut source)
                        _coconut_match_check_0 = False  #144 (line in Coconut source)

            if not _coconut_match_check_0:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
                if TYPE_CHECKING:  #145 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #145 (line in Coconut source)
                    x = _coconut_sentinel  #145 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #145 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #145 (line in Coconut source)
                    if not _coconut_match_kwargs:  #145 (line in Coconut source)
                        _coconut_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)
                    x = _coconut_match_set_name_x  #145 (line in Coconut source)

                    raise TypeError("no ToField instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #146 (line in Coconut source)



            if _coconut_match_check_0 is False:  #127 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toField:', _coconut_match_args)  #127 (line in Coconut source)
            return None  #127 (line in Coconut source)

    _coconut_recursive_func_0 = toField  #127 (line in Coconut source)



def parseField(tp: T.Any, s: str) -> Either[str, T.Any]:  #149 (line in Coconut source)
    """
    parseField :: FromField a => Field -> Parser a
    -- s as a tp, or an error message
    """  #153 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #155 (line in Coconut source)


    return _parse_field(_coconut_where_origin_0, _coconut_where_args_0, s)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseField)  #149 (line in Coconut source)


if TYPE_CHECKING:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def _parse_field(origin: T.Any, args: T.Tuple[T.Any, ...], s: str) -> Either[str, T.Any]:  #158 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #158 (line in Coconut source)
else:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    @_coconut_match_params('0 origin, args, s', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "s": 'str', "return": 'Either[str, T.Any]'})  #159 (line in Coconut source)
    def _parse_field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #158 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
        if not _coconut_match_check_1:  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #160 (line in Coconut source)
                origin = _coconut_sentinel  #160 (line in Coconut source)
                args = _coconut_sentinel  #160 (line in Coconut source)
                s = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #160 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #160 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #160 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #160 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_17  #160 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_18  #160 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_19  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  #160 (line in Coconut source)
                    _coconut_match_check_1 = True  #160 (line in Coconut source)
            if _coconut_match_check_1:  #160 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #160 (line in Coconut source)
                args = _coconut_match_set_name_args  #160 (line in Coconut source)
                s = _coconut_match_set_name_s  #160 (line in Coconut source)
                if (defines)(origin, "__parseField__"):  #160 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseField__"))(s, *args)  #160 (line in Coconut source)
                else:  #160 (line in Coconut source)
                    _coconut_match_check_1 = False  #160 (line in Coconut source)

        if not _coconut_match_check_1:  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #161 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #161 (line in Coconut source)
                origin = _coconut_sentinel  #161 (line in Coconut source)
                s = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #161 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #161 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #161 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_20  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  #161 (line in Coconut source)
                    _coconut_match_check_1 = True  #161 (line in Coconut source)
            if _coconut_match_check_1:  #161 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #161 (line in Coconut source)
                s = _coconut_match_set_name_s  #161 (line in Coconut source)
                if origin in (str, T.Any, object):  #161 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s)  #161 (line in Coconut source)
                else:  #161 (line in Coconut source)
                    _coconut_match_check_1 = False  #161 (line in Coconut source)

        if not _coconut_match_check_1:  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #162 (line in Coconut source)
                s = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #162 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #162 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #162 (line in Coconut source)
                    if not _coconut_match_kwargs:  #162 (line in Coconut source)
                        _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                s = _coconut_match_set_name_s  #162 (line in Coconut source)

                return _coconut_tail_call_of(Right)(s.encode(errors="surrogateescape"))  #162 (line in Coconut source)

        if not _coconut_match_check_1:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #163 (line in Coconut source)
                s = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #163 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #163 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_22  #163 (line in Coconut source)
                    if not _coconut_match_kwargs:  #163 (line in Coconut source)
                        _coconut_match_check_1 = True  #163 (line in Coconut source)
            if _coconut_match_check_1:  #163 (line in Coconut source)
                s = _coconut_match_set_name_s  #163 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(s.strip().lower(), _expected("Bool", s))  #163 (line in Coconut source)

        if not _coconut_match_check_1:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #164 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #164 (line in Coconut source)
                origin = _coconut_sentinel  #164 (line in Coconut source)
                s = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #164 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_23  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #164 (line in Coconut source)
                s = _coconut_match_set_name_s  #164 (line in Coconut source)
                if (_is_subclass)(origin, int):  #164 (line in Coconut source)

                    return _coconut_tail_call_of(_number)(origin, "Int", s)  #164 (line in Coconut source)
                else:  #164 (line in Coconut source)
                    _coconut_match_check_1 = False  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #165 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #165 (line in Coconut source)
                s = _coconut_sentinel  #165 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                if _coconut_match_args[0] == float:  #165 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #165 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_24  #165 (line in Coconut source)
                    if not _coconut_match_kwargs:  #165 (line in Coconut source)
                        _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                s = _coconut_match_set_name_s  #165 (line in Coconut source)

                return _coconut_tail_call_of(_number)(float, "Double", s)  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #166 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #166 (line in Coconut source)
                origin = _coconut_sentinel  #166 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #166 (line in Coconut source)
                if _coconut_match_args[2] == "":  #166 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #166 (line in Coconut source)
                    if not _coconut_match_kwargs:  #166 (line in Coconut source)
                        _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #166 (line in Coconut source)
                if origin is Maybe or origin is Just:  #166 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #166 (line in Coconut source)
                else:  #166 (line in Coconut source)
                    _coconut_match_check_1 = False  #166 (line in Coconut source)

        if not _coconut_match_check_1:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #167 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #167 (line in Coconut source)
                origin = _coconut_sentinel  #167 (line in Coconut source)
                args = _coconut_sentinel  #167 (line in Coconut source)
                s = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #167 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #167 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #167 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_25  #167 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_26  #167 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_27  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #167 (line in Coconut source)
                args = _coconut_match_set_name_args  #167 (line in Coconut source)
                s = _coconut_match_set_name_s  #167 (line in Coconut source)
                if origin is Maybe or origin is Just:  #167 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Just, parseField(_arg(args), s))  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    _coconut_match_check_1 = False  #167 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #168 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #168 (line in Coconut source)
                args = _coconut_sentinel  #168 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                if (_coconut_match_args[0] == T.Union) and (_coconut_match_args[2] == ""):  #168 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #168 (line in Coconut source)
                    if not _coconut_match_kwargs:  #168 (line in Coconut source)
                        _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                args = _coconut_match_set_name_args  #168 (line in Coconut source)
                if type(None) in args:  #168 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #168 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut_match_check_1 = False  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #169 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #169 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #169 (line in Coconut source)
                args = _coconut_sentinel  #169 (line in Coconut source)
                s = _coconut_sentinel  #169 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #169 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #169 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #169 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_28  #169 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_29  #169 (line in Coconut source)
                    if not _coconut_match_kwargs:  #169 (line in Coconut source)
                        _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                args = _coconut_match_set_name_args  #169 (line in Coconut source)
                s = _coconut_match_set_name_s  #169 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)([tp for tp in args if tp is not type(None)], s)  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #170 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #170 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #170 (line in Coconut source)
                args = _coconut_sentinel  #170 (line in Coconut source)
                s = _coconut_sentinel  #170 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #170 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #170 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #170 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_30  #170 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_31  #170 (line in Coconut source)
                    if not _coconut_match_kwargs:  #170 (line in Coconut source)
                        _coconut_match_check_1 = True  #170 (line in Coconut source)
            if _coconut_match_check_1:  #170 (line in Coconut source)
                args = _coconut_match_set_name_args  #170 (line in Coconut source)
                s = _coconut_match_set_name_s  #170 (line in Coconut source)

                return _coconut_tail_call_of(Right)(either(const(Left(s)), Right, parseField(_arg(args[1:]), s)))  #170 (line in Coconut source)

        if not _coconut_match_check_1:  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #171 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #171 (line in Coconut source)
                origin = _coconut_sentinel  #171 (line in Coconut source)
                args = _coconut_sentinel  #171 (line in Coconut source)
                s = _coconut_sentinel  #171 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #171 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #171 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #171 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #171 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_32  #171 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_33  #171 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_34  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                    _coconut_match_check_1 = True  #171 (line in Coconut source)
            if _coconut_match_check_1:  #171 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #171 (line in Coconut source)
                args = _coconut_match_set_name_args  #171 (line in Coconut source)
                s = _coconut_match_set_name_s  #171 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #171 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin, parseField(_arg(_types(origin, args)), s))  #171 (line in Coconut source)
                else:  #171 (line in Coconut source)
                    _coconut_match_check_1 = False  #171 (line in Coconut source)

        if not _coconut_match_check_1:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #172 (line in Coconut source)
                origin = _coconut_sentinel  #172 (line in Coconut source)
                s = _coconut_sentinel  #172 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #172 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #172 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_35  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_1 = True  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #172 (line in Coconut source)
                s = _coconut_match_set_name_s  #172 (line in Coconut source)
                if _is_enumeration(origin):  #172 (line in Coconut source)

                    return _coconut_tail_call_of({tp.__name__: Right(tp()) for tp in _variants(origin)}.get)(s, _expected(origin.__name__, s))  #172 (line in Coconut source)
                else:  #172 (line in Coconut source)
                    _coconut_match_check_1 = False  #172 (line in Coconut source)

        if not _coconut_match_check_1:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #175 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #175 (line in Coconut source)
                origin = _coconut_sentinel  #175 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #175 (line in Coconut source)
                if not _coconut_match_kwargs:  #175 (line in Coconut source)
                    _coconut_match_check_1 = True  #175 (line in Coconut source)
            if _coconut_match_check_1:  #175 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #175 (line in Coconut source)

                raise TypeError("no FromField instance for {_coconut_format_0}".format(_coconut_format_0=(_type_name(origin))))  #176 (line in Coconut source)



        if _coconut_match_check_1 is False:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_field:', _coconut_match_args)  #158 (line in Coconut source)




def _type_name(tp: T.Any) -> str:  #179 (line in Coconut source)
    return getattr(tp, "__name__", None) or repr(tp).replace("typing.", "")  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #179 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def _expected(name: str, s: str) -> Either:  #182 (line in Coconut source)
    return _coconut_tail_call_of(Left)('expected {_coconut_format_0}, got "{_coconut_format_1}"'.format(_coconut_format_0=(name), _coconut_format_1=(s)))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #182 (line in Coconut source)


def _number(tp: T.Any, name: str, s: str) -> Either:  #185 (line in Coconut source)
    _coconut_where_parsed_0 = safe_call(tp, s)  #187 (line in Coconut source)


    return _expected(name, s) if _coconut_where_parsed_0.error else Right(_coconut_where_parsed_0.result)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #185 (line in Coconut source)


def _arg(args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #186 (line in Coconut source)
    return args[0] if args else T.Any  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #190 (line in Coconut source)


def _is_subclass(origin: T.Any, cls: type) -> bool:  #193 (line in Coconut source)
    return (isinstance)(origin, type) and (issubclass)(origin, cls)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #193 (line in Coconut source)


def _types(cls: T.Any, args: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #196 (line in Coconut source)
    return (list)(field_types(cls, args).values())  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types)  #196 (line in Coconut source)


def _variants(origin: T.Any) -> T.List[T.Any]:  #199 (line in Coconut source)
    return list(_union_variants(origin)) or ([origin,] if (hasattr)(origin, "_fields") else [])  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #199 (line in Coconut source)


def _is_enumeration(origin: T.Any) -> bool:  #203 (line in Coconut source)
    return (isinstance)(origin, type) and bool(_variants(origin)) and all((not tp._fields for tp in _variants(origin)))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #203 (line in Coconut source)


def _first_that_fits(tps: T.List[T.Any], s: str) -> Either:  #207 (line in Coconut source)
    _coconut_where_results_0 = [parseField(tp, s) for tp in tps]  #209 (line in Coconut source)


# Records:


    return next((r for r in _coconut_where_results_0 if (isinstance)(r, Right)), _coconut_where_results_0[-1])  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_that_fits)  #207 (line in Coconut source)


def _collect(results: _coconut.typing.Iterable[Either]) -> Either:  #215 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #216 (line in Coconut source)
    _coconut_where_items_0 = tuple(results)  #218 (line in Coconut source)


    return (Right([r.x for r in _coconut_where_items_0]) if (__coconut_none_coalesce_0__ := next((r for r in _coconut_where_items_0 if (isinstance)(r, Left)), None)) is None else __coconut_none_coalesce_0__)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #215 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _in(place: str, result: Either) -> Either:  #217 (line in Coconut source)
    if (isinstance)(result, Left):  #221 (line in Coconut source)
        return _coconut_tail_call_of(Left)("{_coconut_format_0}: {_coconut_format_1}".format(_coconut_format_0=(place), _coconut_format_1=(result.x)))  #221 (line in Coconut source)
    return result  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in)  #221 (line in Coconut source)


if TYPE_CHECKING:  #224 (line in Coconut source)
    def toRecord(x: T.Any) -> T.List[str]:  #224 (line in Coconut source)
        """
    toRecord :: ToRecord a => a -> Record
    """  #224 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #224 (line in Coconut source)
else:  #224 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[str]'})  #224 (line in Coconut source)
    def toRecord(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #224 (line in Coconut source)
        """
    toRecord :: ToRecord a => a -> Record
    """  #224 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #224 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #224 (line in Coconut source)

        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #224 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #224 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #224 (line in Coconut source)
        if not _coconut_match_check_2:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #229 (line in Coconut source)
                x = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #229 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_2 = True  #229 (line in Coconut source)
            if _coconut_match_check_2:  #229 (line in Coconut source)
                x = _coconut_match_set_name_x  #229 (line in Coconut source)
                if (defines)(x, "__toRecord__"):  #229 (line in Coconut source)

                    return list(method(x, "__toRecord__")())  #229 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut_match_check_2 = False  #229 (line in Coconut source)

        if not _coconut_match_check_2:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #230 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #230 (line in Coconut source)
                x = _coconut_sentinel  #230 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #230 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_37, _abc.Iterable):  #230 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37  #230 (line in Coconut source)
                    if not _coconut_match_kwargs:  #230 (line in Coconut source)
                        _coconut_match_check_2 = True  #230 (line in Coconut source)
            if _coconut_match_check_2:  #230 (line in Coconut source)
                x = _coconut_match_set_name_x  #230 (line in Coconut source)
                if not (isinstance)(x, (str, bytes, bytearray, _abc.Mapping)):  #230 (line in Coconut source)

                    return list(map(toField, x))  #230 (line in Coconut source)
                else:  #230 (line in Coconut source)
                    _coconut_match_check_2 = False  #230 (line in Coconut source)

        if not _coconut_match_check_2:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #233 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #233 (line in Coconut source)
                x = _coconut_sentinel  #233 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #233 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_38  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_2 = True  #233 (line in Coconut source)
            if _coconut_match_check_2:  #233 (line in Coconut source)
                x = _coconut_match_set_name_x  #233 (line in Coconut source)

                raise TypeError("no ToRecord instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #234 (line in Coconut source)



        if _coconut_match_check_2 is False:  #224 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toRecord:', _coconut_match_args)  #224 (line in Coconut source)




def parseRecord(tp: T.Any, rec: Record) -> Either[str, T.Any]:  #237 (line in Coconut source)
    """
    parseRecord :: FromRecord a => Record -> Parser a
    """  #240 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #242 (line in Coconut source)


    return _parse_record(_coconut_where_origin_1, _coconut_where_args_1, rec)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRecord)  #237 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def _parse_record(origin: T.Any, args: T.Tuple[T.Any, ...], rec: Record) -> Either[str, T.Any]:  #245 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #245 (line in Coconut source)
else:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    @_coconut_match_params('0 origin, args, rec', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "rec": 'Record', "return": 'Either[str, T.Any]'})  #246 (line in Coconut source)
    def _parse_record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        if TYPE_CHECKING:  #245 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #245 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #245 (line in Coconut source)
        if not _coconut_match_check_3:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #247 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #247 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #247 (line in Coconut source)
                origin = _coconut_sentinel  #247 (line in Coconut source)
                args = _coconut_sentinel  #247 (line in Coconut source)
                rec = _coconut_sentinel  #247 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #247 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #247 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #247 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_39  #247 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_40  #247 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_41  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_3 = True  #247 (line in Coconut source)
            if _coconut_match_check_3:  #247 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #247 (line in Coconut source)
                args = _coconut_match_set_name_args  #247 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #247 (line in Coconut source)
                if (defines)(origin, "__parseRecord__"):  #247 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseRecord__"))(rec, *args)  #247 (line in Coconut source)
                else:  #247 (line in Coconut source)
                    _coconut_match_check_3 = False  #247 (line in Coconut source)

        if not _coconut_match_check_3:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #248 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #248 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #248 (line in Coconut source)
                origin = _coconut_sentinel  #248 (line in Coconut source)
                rec = _coconut_sentinel  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #248 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #248 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_42  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_3 = True  #248 (line in Coconut source)
            if _coconut_match_check_3:  #248 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #248 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #248 (line in Coconut source)
                if origin is T.Any or origin is object:  #248 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(list(rec))  #248 (line in Coconut source)
                else:  #248 (line in Coconut source)
                    _coconut_match_check_3 = False  #248 (line in Coconut source)

        if not _coconut_match_check_3:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #249 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #249 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #249 (line in Coconut source)
                tp = _coconut_sentinel  #249 (line in Coconut source)
                rec = _coconut_sentinel  #249 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #249 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[1]  #249 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #249 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 2) and (_coconut_match_temp_43[1] == ...):  #249 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_43[0]  #249 (line in Coconut source)
                        _coconut_match_set_name_rec = _coconut_match_temp_44  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_3 = True  #249 (line in Coconut source)
            if _coconut_match_check_3:  #249 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #249 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #249 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #249 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_record:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #249 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_fields([tp,] * len(rec), rec))  #249 (line in Coconut source)

        if not _coconut_match_check_3:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #250 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #250 (line in Coconut source)
                rec = _coconut_sentinel  #250 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #250 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[1]  #250 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #250 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_45) == 0):  #250 (line in Coconut source)
                        _coconut_match_set_name_rec = _coconut_match_temp_46  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_3 = True  #250 (line in Coconut source)
            if _coconut_match_check_3:  #250 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #250 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)):  #250 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _parse_record:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #250 (line in Coconut source)

                return _coconut_tail_call_of(Right)(tuple(rec))  #250 (line in Coconut source)

        if not _coconut_match_check_3:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #251 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #251 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #251 (line in Coconut source)
                args = _coconut_sentinel  #251 (line in Coconut source)
                rec = _coconut_sentinel  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #251 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #251 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #251 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_47  #251 (line in Coconut source)
                    _coconut_match_set_name_rec = _coconut_match_temp_48  #251 (line in Coconut source)
                    if not _coconut_match_kwargs:  #251 (line in Coconut source)
                        _coconut_match_check_3 = True  #251 (line in Coconut source)
            if _coconut_match_check_3:  #251 (line in Coconut source)
                args = _coconut_match_set_name_args  #251 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #251 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_exactly("a tuple", list(args), rec))  #251 (line in Coconut source)

        if not _coconut_match_check_3:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #252 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #252 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #252 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #252 (line in Coconut source)
                origin = _coconut_sentinel  #252 (line in Coconut source)
                args = _coconut_sentinel  #252 (line in Coconut source)
                rec = _coconut_sentinel  #252 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #252 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #252 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #252 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_49  #252 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_50  #252 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_51  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_3 = True  #252 (line in Coconut source)
            if _coconut_match_check_3:  #252 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #252 (line in Coconut source)
                args = _coconut_match_set_name_args  #252 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #252 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #252 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_fields)([_arg(args),] * len(rec), rec)  #252 (line in Coconut source)
                else:  #252 (line in Coconut source)
                    _coconut_match_check_3 = False  #252 (line in Coconut source)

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
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #255 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #255 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #255 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_52  #255 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_53  #255 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_54  #255 (line in Coconut source)
                if not _coconut_match_kwargs:  #255 (line in Coconut source)
                    _coconut_match_check_3 = True  #255 (line in Coconut source)
            if _coconut_match_check_3:  #255 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #255 (line in Coconut source)
                args = _coconut_match_set_name_args  #255 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #255 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #255 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda fields: origin(*fields), _parse_exactly(origin.__name__, _types(origin, args), rec))  #255 (line in Coconut source)
                else:  #255 (line in Coconut source)
                    _coconut_match_check_3 = False  #255 (line in Coconut source)

        if not _coconut_match_check_3:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #258 (line in Coconut source)
            if TYPE_CHECKING:  #258 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #258 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #258 (line in Coconut source)
                origin = _coconut_sentinel  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #258 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_3 = True  #258 (line in Coconut source)
            if _coconut_match_check_3:  #258 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #258 (line in Coconut source)

                raise TypeError("no FromRecord instance for {_coconut_format_0}".format(_coconut_format_0=(_type_name(origin))))  #259 (line in Coconut source)



        if _coconut_match_check_3 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_record:', _coconut_match_args)  #245 (line in Coconut source)




@_coconut_tco  #262 (line in Coconut source)
def _parse_exactly(name: str, tps: T.List[T.Any], rec: Record) -> Either:  #262 (line in Coconut source)
    if len(tps) == len(rec):  #263 (line in Coconut source)
        return _coconut_tail_call_of(_parse_fields)(tps, rec)  #263 (line in Coconut source)
    return _coconut_tail_call_of(Left)("cannot unpack {_coconut_format_0} fields into {_coconut_format_1} (which has {_coconut_format_2}): {_coconut_format_3!r}".format(_coconut_format_0=(len(rec)), _coconut_format_1=(name), _coconut_format_2=(len(tps)), _coconut_format_3=(list(rec))))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_exactly)  #262 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def _parse_fields(tps: T.List[T.Any], rec: Record) -> Either:  #269 (line in Coconut source)
    return _coconut_tail_call_of(_collect)((_in("field {_coconut_format_0}".format(_coconut_format_0=(i)), parseField(tp, s)) for i, (tp, s) in enumerate(zip(tps, rec), 1)))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_fields)  #269 (line in Coconut source)


if TYPE_CHECKING:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    def toNamedRecord(x: T.Any) -> NamedRecord:  #273 (line in Coconut source)
        """
    toNamedRecord :: ToNamedRecord a => a -> NamedRecord
    """  #273 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #273 (line in Coconut source)
else:  #273 (line in Coconut source)
    @_coconut_tco  #273 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'NamedRecord'})  #276 (line in Coconut source)
    def toNamedRecord(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #273 (line in Coconut source)
        """
    toNamedRecord :: ToNamedRecord a => a -> NamedRecord
    """  #273 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #273 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #273 (line in Coconut source)

        if TYPE_CHECKING:  #273 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #273 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #273 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #273 (line in Coconut source)
        if not _coconut_match_check_4:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #278 (line in Coconut source)
                x = _coconut_sentinel  #278 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #278 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_55  #278 (line in Coconut source)
                if not _coconut_match_kwargs:  #278 (line in Coconut source)
                    _coconut_match_check_4 = True  #278 (line in Coconut source)
            if _coconut_match_check_4:  #278 (line in Coconut source)
                x = _coconut_match_set_name_x  #278 (line in Coconut source)
                if (defines)(x, "__toNamedRecord__"):  #278 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toNamedRecord__"))()  #278 (line in Coconut source)
                else:  #278 (line in Coconut source)
                    _coconut_match_check_4 = False  #278 (line in Coconut source)

        if not _coconut_match_check_4:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if TYPE_CHECKING:  #279 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #279 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #279 (line in Coconut source)
                x = _coconut_sentinel  #279 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #279 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_56, _abc.Mapping):  #279 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_56  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_4 = True  #279 (line in Coconut source)
            if _coconut_match_check_4:  #279 (line in Coconut source)
                x = _coconut_match_set_name_x  #279 (line in Coconut source)

                return {toField(key): toField(val) for key, val in x.items()}  #279 (line in Coconut source)

        if not _coconut_match_check_4:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #280 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #280 (line in Coconut source)
                x = _coconut_sentinel  #280 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #280 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_57  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_4 = True  #280 (line in Coconut source)
            if _coconut_match_check_4:  #280 (line in Coconut source)
                x = _coconut_match_set_name_x  #280 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #280 (line in Coconut source)

                    return _coconut_tail_call_of(genericToNamedRecord)(defaultOptions, x)  #280 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    _coconut_match_check_4 = False  #280 (line in Coconut source)

        if not _coconut_match_check_4:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #281 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #281 (line in Coconut source)
                x = _coconut_sentinel  #281 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #281 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_58  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_4 = True  #281 (line in Coconut source)
            if _coconut_match_check_4:  #281 (line in Coconut source)
                x = _coconut_match_set_name_x  #281 (line in Coconut source)

                raise TypeError("no ToNamedRecord instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #282 (line in Coconut source)



        if _coconut_match_check_4 is False:  #273 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toNamedRecord:', _coconut_match_args)  #273 (line in Coconut source)




def parseNamedRecord(tp: T.Any, rec: NamedRecord) -> Either[str, T.Any]:  #285 (line in Coconut source)
    """
    parseNamedRecord :: FromNamedRecord a => NamedRecord -> Parser a
    """  #288 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #290 (line in Coconut source)


    return _parse_named(_coconut_where_origin_2, _coconut_where_args_2, rec)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseNamedRecord)  #285 (line in Coconut source)


if TYPE_CHECKING:  #293 (line in Coconut source)
    @_coconut_tco  #293 (line in Coconut source)
    def _parse_named(origin: T.Any, args: T.Tuple[T.Any, ...], rec: NamedRecord) -> Either[str, T.Any]:  #293 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #293 (line in Coconut source)
else:  #293 (line in Coconut source)
    @_coconut_tco  #293 (line in Coconut source)
    @_coconut_match_params('0 origin, args, rec', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "rec": 'NamedRecord', "return": 'Either[str, T.Any]'})  #294 (line in Coconut source)
    def _parse_named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #293 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #293 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #293 (line in Coconut source)

        if TYPE_CHECKING:  #293 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #293 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #293 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #293 (line in Coconut source)
        if not _coconut_match_check_5:  #295 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #295 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #295 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #295 (line in Coconut source)
                origin = _coconut_sentinel  #295 (line in Coconut source)
                args = _coconut_sentinel  #295 (line in Coconut source)
                rec = _coconut_sentinel  #295 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #295 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #295 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #295 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #295 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_59  #295 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_60  #295 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_61  #295 (line in Coconut source)
                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                    _coconut_match_check_5 = True  #295 (line in Coconut source)
            if _coconut_match_check_5:  #295 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #295 (line in Coconut source)
                args = _coconut_match_set_name_args  #295 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #295 (line in Coconut source)
                if (defines)(origin, "__parseNamedRecord__"):  #295 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseNamedRecord__"))(rec, *args)  #295 (line in Coconut source)
                else:  #295 (line in Coconut source)
                    _coconut_match_check_5 = False  #295 (line in Coconut source)

        if not _coconut_match_check_5:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #298 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #298 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #298 (line in Coconut source)
                origin = _coconut_sentinel  #298 (line in Coconut source)
                rec = _coconut_sentinel  #298 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #298 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #298 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_62  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_5 = True  #298 (line in Coconut source)
            if _coconut_match_check_5:  #298 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #298 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #298 (line in Coconut source)
                if origin is T.Any or origin is object:  #298 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(dict(rec))  #298 (line in Coconut source)
                else:  #298 (line in Coconut source)
                    _coconut_match_check_5 = False  #298 (line in Coconut source)

        if not _coconut_match_check_5:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #299 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #299 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #299 (line in Coconut source)
                origin = _coconut_sentinel  #299 (line in Coconut source)
                args = _coconut_sentinel  #299 (line in Coconut source)
                rec = _coconut_sentinel  #299 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #299 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #299 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #299 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_63  #299 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_64  #299 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_65  #299 (line in Coconut source)
                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                    _coconut_match_check_5 = True  #299 (line in Coconut source)
            if _coconut_match_check_5:  #299 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #299 (line in Coconut source)
                args = _coconut_match_set_name_args  #299 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #299 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #299 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda vals: dict(zip(rec, vals)), _collect((_in('field "{_coconut_format_0}"'.format(_coconut_format_0=(name)), parseField(_arg(args[1:]), s)) for name, s in rec.items())))  #299 (line in Coconut source)
                else:  #299 (line in Coconut source)
                    _coconut_match_check_5 = False  #299 (line in Coconut source)

        if not _coconut_match_check_5:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if TYPE_CHECKING:  #303 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #303 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #303 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #303 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #303 (line in Coconut source)
                origin = _coconut_sentinel  #303 (line in Coconut source)
                args = _coconut_sentinel  #303 (line in Coconut source)
                rec = _coconut_sentinel  #303 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #303 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #303 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #303 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_66  #303 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_67  #303 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_68  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_5 = True  #303 (line in Coconut source)
            if _coconut_match_check_5:  #303 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #303 (line in Coconut source)
                args = _coconut_match_set_name_args  #303 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #303 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #303 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseNamedRecord)(defaultOptions, origin[args] if args else origin, rec)  #303 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut_match_check_5 = False  #303 (line in Coconut source)

        if not _coconut_match_check_5:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
            if TYPE_CHECKING:  #306 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #306 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #306 (line in Coconut source)
                origin = _coconut_sentinel  #306 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #306 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #306 (line in Coconut source)
                if not _coconut_match_kwargs:  #306 (line in Coconut source)
                    _coconut_match_check_5 = True  #306 (line in Coconut source)
            if _coconut_match_check_5:  #306 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #306 (line in Coconut source)

                raise TypeError("no FromNamedRecord instance for {_coconut_format_0}".format(_coconut_format_0=(_type_name(origin))))  #307 (line in Coconut source)



        if _coconut_match_check_5 is False:  #293 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_named:', _coconut_match_args)  #293 (line in Coconut source)




if TYPE_CHECKING:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    def headerOrder(x: T.Any) -> T.List[str]:  #310 (line in Coconut source)
        """
    headerOrder :: DefaultOrdered a => a -> Header
    -- the names of a data type's columns, given the type or a value
    """  #310 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #310 (line in Coconut source)
else:  #310 (line in Coconut source)
    @_coconut_tco  #310 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[str]'})  #314 (line in Coconut source)
    def headerOrder(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #310 (line in Coconut source)
        """
    headerOrder :: DefaultOrdered a => a -> Header
    -- the names of a data type's columns, given the type or a value
    """  #310 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #310 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #310 (line in Coconut source)

        if TYPE_CHECKING:  #310 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #310 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #310 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #310 (line in Coconut source)
        if not _coconut_match_check_6:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #316 (line in Coconut source)
            if TYPE_CHECKING:  #316 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #316 (line in Coconut source)
                x = _coconut_sentinel  #316 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #316 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_69  #316 (line in Coconut source)
                if not _coconut_match_kwargs:  #316 (line in Coconut source)
                    _coconut_match_check_6 = True  #316 (line in Coconut source)
            if _coconut_match_check_6:  #316 (line in Coconut source)
                x = _coconut_match_set_name_x  #316 (line in Coconut source)
                if (defines)(x, "__headerOrder__"):  #316 (line in Coconut source)

                    return list(method(x, "__headerOrder__")())  #316 (line in Coconut source)
                else:  #316 (line in Coconut source)
                    _coconut_match_check_6 = False  #316 (line in Coconut source)

        if not _coconut_match_check_6:  #317 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #317 (line in Coconut source)
            if TYPE_CHECKING:  #317 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #317 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #317 (line in Coconut source)
                x = _coconut_sentinel  #317 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #317 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #317 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_70  #317 (line in Coconut source)
                if not _coconut_match_kwargs:  #317 (line in Coconut source)
                    _coconut_match_check_6 = True  #317 (line in Coconut source)
            if _coconut_match_check_6:  #317 (line in Coconut source)
                x = _coconut_match_set_name_x  #317 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #317 (line in Coconut source)

                    return _coconut_tail_call_of(genericHeaderOrder)(defaultOptions, x)  #317 (line in Coconut source)
                else:  #317 (line in Coconut source)
                    _coconut_match_check_6 = False  #317 (line in Coconut source)

        if not _coconut_match_check_6:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #318 (line in Coconut source)
            if TYPE_CHECKING:  #318 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #318 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #318 (line in Coconut source)
                x = _coconut_sentinel  #318 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #318 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_71  #318 (line in Coconut source)
                if not _coconut_match_kwargs:  #318 (line in Coconut source)
                    _coconut_match_check_6 = True  #318 (line in Coconut source)
            if _coconut_match_check_6:  #318 (line in Coconut source)
                x = _coconut_match_set_name_x  #318 (line in Coconut source)

                raise TypeError("no DefaultOrdered instance for {_coconut_format_0}".format(_coconut_format_0=(_type_name(x))))  #319 (line in Coconut source)



        if _coconut_match_check_6 is False:  #310 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def headerOrder:', _coconut_match_args)  #310 (line in Coconut source)




def genericToRecord(_: Options, x: T.Any) -> T.List[str]:  #322 (line in Coconut source)
    """
    genericToRecord :: (Generic a, GToRecord (Rep a) Field) => Options -> a -> Record
    """  #325 (line in Coconut source)
    return [toField(field) for field in x]  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToRecord)  #322 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def genericParseRecord(_: Options, tp: T.Any, rec: Record) -> Either[str, T.Any]:  #329 (line in Coconut source)
    """
    genericParseRecord :: (Generic a, GFromRecord (Rep a)) => Options -> Record -> Parser a
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(parseRecord)(tp, rec)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseRecord)  #329 (line in Coconut source)


def genericToNamedRecord(opts: Options, x: T.Any) -> NamedRecord:  #336 (line in Coconut source)
    """
    genericToNamedRecord :: (Generic a, GToRecord (Rep a) (Name, Field)) => Options -> a -> NamedRecord
    """  #339 (line in Coconut source)
    return {opts.fieldLabelModifier(name): toField(getattr(x, name)) for name in x._fields}  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToNamedRecord)  #336 (line in Coconut source)


def genericParseNamedRecord(opts: Options, tp: T.Any, rec: NamedRecord) -> Either[str, T.Any]:  #343 (line in Coconut source)
    """
    genericParseNamedRecord :: (Generic a, GFromNamedRecord (Rep a)) => Options -> NamedRecord -> Parser a
    -- (a field that isn't there gets its default, if it has one)
    """  #347 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_3 = type_parts(tp)  #353 (line in Coconut source)
    _coconut_where_labels_0 = [(name, opts.fieldLabelModifier(name), tp2) for name, tp2 in field_types(_coconut_where_origin_3, _coconut_where_args_3).items()]  #354 (line in Coconut source)


    return (fmap)(lambda fields: _coconut_where_origin_3(*fields), _collect((Right(_coconut_where_origin_3._field_defaults[name]) if label not in rec and name in _coconut_where_origin_3._field_defaults else field(rec, label, tp2) for name, label, tp2 in _coconut_where_labels_0)))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseNamedRecord)  #343 (line in Coconut source)


def genericHeaderOrder(opts: Options, x: T.Any) -> T.List[str]:  #357 (line in Coconut source)
    """
    genericHeaderOrder :: (Generic a, GToNamedRecordHeader (Rep a)) => Options -> a -> Header
    """  #360 (line in Coconut source)
    return [opts.fieldLabelModifier(name) for name in x._fields]  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericHeaderOrder)  #357 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #367 (line in Coconut source)
class _Deriver(T.Protocol):  #364 (line in Coconut source)
    """A decorator that returns the type it's given."""  #365 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_1, /) -> _coconut_typevar_A_1:  #367 (line in Coconut source)
        ...  #367 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #367 (line in Coconut source)

def deriveCSV(opts: Options) -> _Deriver:  #370 (line in Coconut source)
    """
    A decorator for a data type that names its columns as opts say, like
        instance ToNamedRecord a where toNamedRecord = genericToNamedRecord opts
        instance FromNamedRecord a where parseNamedRecord = genericParseNamedRecord opts
        instance DefaultOrdered a where headerOrder = genericHeaderOrder opts
    """  #376 (line in Coconut source)
    return _coconut_partial(_derive_csv, opts)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveCSV)  #370 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #380 (line in Coconut source)

def _derive_csv(opts: Options, tp: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #380 (line in Coconut source)
    @instance(tp)  #381 (line in Coconut source)
    class _Derived():  #382 (line in Coconut source)
        @_coconut_tco  #383 (line in Coconut source)
        def __toNamedRecord__(self) -> NamedRecord:  #383 (line in Coconut source)
            return _coconut_tail_call_of(genericToNamedRecord)(opts, self)  #383 (line in Coconut source)


        @classmethod  #385 (line in Coconut source)
        @_coconut_tco  #386 (line in Coconut source)
        def __parseNamedRecord__(cls, rec: NamedRecord, *args: T.Any) -> Either:  #386 (line in Coconut source)
            return _coconut_tail_call_of(genericParseNamedRecord)(opts, T.cast(T.Any, cls)[args] if args else cls, rec)  #387 (line in Coconut source)


        @classmethod  #389 (line in Coconut source)
        @_coconut_tco  #390 (line in Coconut source)
        def __headerOrder__(cls) -> T.List[str]:  #390 (line in Coconut source)
            return _coconut_tail_call_of(genericHeaderOrder)(opts, cls)  #390 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"NamedRecord": lambda: NamedRecord, "T": lambda: T, "Either": lambda: Either, "str": lambda: str})  #390 (line in Coconut source)

    return tp  #392 (line in Coconut source)


# Taking records apart, and building them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_csv)  #380 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def index(rec: Record, i: int, tp: T.Any=str) -> Either[str, T.Any]:  #398 (line in Coconut source)
    """
    (.!) :: FromField a => Record -> Int -> Parser a
    -- the field at i, as a tp
    """  #402 (line in Coconut source)
    if 0 <= i < len(rec):  #403 (line in Coconut source)
        return _coconut_tail_call_of(_in)("field {_coconut_format_0}".format(_coconut_format_0=(i + 1)), parseField(tp, rec[i]))  #403 (line in Coconut source)
    return _coconut_tail_call_of(Left)("invalid field index {_coconut_format_0}".format(_coconut_format_0=(i)))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #398 (line in Coconut source)


unsafeIndex = index  #406 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def field(rec: NamedRecord, name: str, tp: T.Any=str) -> Either[str, T.Any]:  #409 (line in Coconut source)
    """
    (.:) :: FromField a => NamedRecord -> ByteString -> Parser a
    -- the field with a name, as a tp
    """  #413 (line in Coconut source)
    if name in rec:  #414 (line in Coconut source)
        return _coconut_tail_call_of(_in)('field "{_coconut_format_0}"'.format(_coconut_format_0=(name)), parseField(tp, rec[name]))  #414 (line in Coconut source)
    return _coconut_tail_call_of(Left)('no field named "{_coconut_format_0}"'.format(_coconut_format_0=(name)))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #409 (line in Coconut source)


lookup = field  #417 (line in Coconut source)


def record(fields: _coconut.typing.Iterable[str]) -> T.List[str]:  #420 (line in Coconut source)
    """
    record :: [ByteString] -> Record
    """  #423 (line in Coconut source)
    return list(fields)  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #420 (line in Coconut source)


def namedField(name: str, x: T.Any) -> (_coconut.typing.Tuple[str, str]):  #427 (line in Coconut source)
    """
    (.=) :: ToField a => ByteString -> a -> (ByteString, ByteString)
    """  #430 (line in Coconut source)
    return (name, toField(x))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedField)  #427 (line in Coconut source)


def namedRecord(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> NamedRecord:  #434 (line in Coconut source)
    """
    namedRecord :: [(ByteString, ByteString)] -> NamedRecord
    """  #437 (line in Coconut source)
    return dict(pairs)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedRecord)  #434 (line in Coconut source)


def header(names: _coconut.typing.Iterable[str]) -> T.List[str]:  #441 (line in Coconut source)
    """
    header :: [ByteString] -> Header
    """  #444 (line in Coconut source)
    return list(names)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #441 (line in Coconut source)


def runParser(p: Either[str, T.Any]) -> Either[str, T.Any]:  #448 (line in Coconut source)
    """
    runParser :: Parser a -> Either String a
    -- (parsers are just Eithers here)
    """  #452 (line in Coconut source)
    return p  #453 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #448 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def _text(s: _coconut.typing.Union[str, bytes]) -> str:  #459 (line in Coconut source)
    if (isinstance)(s, str):  #460 (line in Coconut source)
        return s  #460 (line in Coconut source)
    return _coconut_tail_call_of(bytes(s).decode)("utf-8-sig", errors="surrogateescape")  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #459 (line in Coconut source)


def _records(opts: DecodeOptions, lines: _coconut.typing.Iterable[str]) -> _coconut.typing.Iterable[Either[str, T.List[str]]]:  #463 (line in Coconut source)
    """The records in some lines, skipping blank ones, and ending with a Left if they're malformed."""  #464 (line in Coconut source)
    try:  #465 (line in Coconut source)
        yield from (Right(rec) for rec in _csv.reader(lines, delimiter=opts.decDelimiter, strict=True) if rec)  #466 (line in Coconut source)
    except _csv.Error as err:  #467 (line in Coconut source)
        yield Left("parse error: {_coconut_format_0}".format(_coconut_format_0=(err)))  #468 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_records)  #463 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def _all_records(opts: DecodeOptions, s: _coconut.typing.Union[str, bytes]) -> Either[str, T.List[T.List[str]]]:  #471 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(_records(opts, _io.StringIO(_text(s), newline="")))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_records)  #471 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def _converted(parser: _coconut.typing.Callable[[T.Any], Either], i: int, rec: T.Any) -> Either:  #475 (line in Coconut source)
    return _coconut_tail_call_of(_in)("conversion error in record {_coconut_format_0}".format(_coconut_format_0=(i)), parser(rec))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #475 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def decode(tp: T.Any, hasHeader: HeaderOption, s: _coconut.typing.Union[str, bytes]) -> Either[str, T.List[T.Any]]:  #480 (line in Coconut source)
    """
    decode :: FromRecord a => HasHeader -> ByteString -> Either String (Vector a)
    -- s as a list of tps, skipping its header if it has one
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(decodeWith)(defaultDecodeOptions, tp, hasHeader, s)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #480 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def decodeWith(opts: DecodeOptions, tp: T.Any, hasHeader: HeaderOption, s: _coconut.typing.Union[str, bytes]) -> Either[str, T.List[T.Any]]:  #488 (line in Coconut source)
    """
    decodeWith :: FromRecord a => DecodeOptions -> HasHeader -> ByteString -> Either String (Vector a)
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(decodeWithP)(_coconut_partial(parseRecord, tp), opts, hasHeader, s)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWith)  #488 (line in Coconut source)


def decodeWithP(parser: _coconut.typing.Callable[[T.List[str]], Either[str, T.Any]], opts: DecodeOptions, hasHeader: HeaderOption, s: _coconut.typing.Union[str, bytes]) -> Either[str, T.List[T.Any]]:  #495 (line in Coconut source)
    """
    decodeWithP :: (Record -> Parser a) -> DecodeOptions -> HasHeader -> ByteString -> Either String (Vector a)
    """  #500 (line in Coconut source)
    _coconut_where_skipped_0 = 0 if (isinstance)(hasHeader, NoHeader) else 1  #502 (line in Coconut source)


    return (bind)(_all_records(opts, s), (lambda recs: _collect(starmap(_coconut_partial(_converted, parser), enumerate(recs[_coconut_where_skipped_0:], 1)))))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWithP)  #495 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def decodeByName(tp: T.Any, s: _coconut.typing.Union[str, bytes]) -> Either[str, (_coconut.typing.Tuple[T.List[str], T.List[T.Any]])]:  #505 (line in Coconut source)
    """
    decodeByName :: FromNamedRecord a => ByteString -> Either String (Header, Vector a)
    -- s as its header and a list of tps
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWith)(defaultDecodeOptions, tp, s)  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByName)  #505 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def decodeByNameWith(opts: DecodeOptions, tp: T.Any, s: _coconut.typing.Union[str, bytes]) -> Either[str, (_coconut.typing.Tuple[T.List[str], T.List[T.Any]])]:  #513 (line in Coconut source)
    """
    decodeByNameWith :: FromNamedRecord a => DecodeOptions -> ByteString -> Either String (Header, Vector a)
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWithP)(_coconut_partial(parseNamedRecord, tp), opts, s)  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWith)  #513 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def decodeByNameWithP(parser: _coconut.typing.Callable[[NamedRecord], Either[str, T.Any]], opts: DecodeOptions, s: _coconut.typing.Union[str, bytes]) -> Either[str, (_coconut.typing.Tuple[T.List[str], T.List[T.Any]])]:  #522 (line in Coconut source)
    """
    decodeByNameWithP :: (NamedRecord -> Parser a) -> DecodeOptions -> ByteString -> Either String (Header, Vector a)
    """  #527 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_all_records(opts, s), _coconut_partial(_with_header, parser))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWithP)  #522 (line in Coconut source)


if TYPE_CHECKING:  #531 (line in Coconut source)
    @_coconut_tco  #531 (line in Coconut source)
    def _with_header(parser: _coconut.typing.Callable[[NamedRecord], Either], recs: T.List[T.List[str]]) -> Either:  #531 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #531 (line in Coconut source)
else:  #531 (line in Coconut source)
    @_coconut_tco  #531 (line in Coconut source)
    @_coconut_match_params('2 parser, recs', {"parser": '_coconut.typing.Callable[[NamedRecord], Either]', "recs": 'T.List[T.List[str]]', "return": 'Either'})  #532 (line in Coconut source)
    def _with_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #531 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #531 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #531 (line in Coconut source)

        if TYPE_CHECKING:  #531 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #531 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #531 (line in Coconut source)
        if not _coconut_match_check_7:  #533 (line in Coconut source)
            if _coconut_match_args_len == 2:  #533 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #533 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list) or _coconut.isinstance(_coconut_match_temp_72, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_72) == 0):  #533 (line in Coconut source)
                    if not _coconut_match_kwargs:  #533 (line in Coconut source)
                        _coconut_match_check_7 = True  #533 (line in Coconut source)
            if _coconut_match_check_7:  #533 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_72, _coconut.str_like_types)):  #533 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_header:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #533 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parse error: there is no header")  #533 (line in Coconut source)

        if not _coconut_match_check_7:  #534 (line in Coconut source)
            if TYPE_CHECKING:  #534 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #534 (line in Coconut source)
                _coconut_match_set_name_parser = _coconut_sentinel  #534 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_sentinel  #534 (line in Coconut source)
                _coconut_match_set_name_recs = _coconut_sentinel  #534 (line in Coconut source)
                parser = _coconut_sentinel  #534 (line in Coconut source)
                names = _coconut_sentinel  #534 (line in Coconut source)
                recs = _coconut_sentinel  #534 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("parser" not in _coconut_match_kwargs):  #534 (line in Coconut source)
                _coconut_match_set_name_parser = _coconut_match_args[0]  #534 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #534 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_73) >= 1):  #534 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_73[0]  #534 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut.list(_coconut_match_temp_73[1:])  #534 (line in Coconut source)
                    _coconut_match_set_name_recs = _coconut_match_temp_74  #534 (line in Coconut source)
                    if not _coconut_match_kwargs:  #534 (line in Coconut source)
                        _coconut_match_check_7 = True  #534 (line in Coconut source)
            if _coconut_match_check_7:  #534 (line in Coconut source)
                parser = _coconut_match_set_name_parser  #534 (line in Coconut source)
                names = _coconut_match_set_name_names  #534 (line in Coconut source)
                recs = _coconut_match_set_name_recs  #534 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types)):  #534 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_header:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #534 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda rows: (names, rows), _collect(starmap(_coconut_partial(_converted, parser), enumerate(map(lambda rec: dict(zip(names, rec)), recs), 1))))  #534 (line in Coconut source)


# Encoding:



        if _coconut_match_check_7 is False:  #531 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_header:', _coconut_match_args)  #531 (line in Coconut source)




def _quoted(opts: EncodeOptions, s: str) -> str:  #543 (line in Coconut source)
    return ('"' + s.replace('"', '""') + '"' if (isinstance)(opts.encQuoting, QuoteAll) or (isinstance)(opts.encQuoting, QuoteMinimal) and any((c in s for c in ('"', "\n", "\r", opts.encDelimiter))) else s)  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #543 (line in Coconut source)


def _line(opts: EncodeOptions, rec: Record) -> str:  #552 (line in Coconut source)
    return ('""' if list(rec) == ["",] and not (isinstance)(opts.encQuoting, QuoteNone) else opts.encDelimiter.join((_quoted(opts, s) for s in rec))) + ("\r\n" if opts.encUseCrLf else "\n")  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #552 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def encode(rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #560 (line in Coconut source)
    """
    encode :: ToRecord a => [a] -> ByteString
    """  #563 (line in Coconut source)
    return _coconut_tail_call_of(encodeWith)(defaultEncodeOptions, rows)  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #560 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def encodeWith(opts: EncodeOptions, rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #567 (line in Coconut source)
    """
    encodeWith :: ToRecord a => EncodeOptions -> [a] -> ByteString
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of("".join((_line(opts, toRecord(row)) for row in rows)).encode)(errors="surrogateescape")  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeWith)  #567 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def encodeByName(names: Header, rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #574 (line in Coconut source)
    """
    encodeByName :: ToNamedRecord a => Header -> [a] -> ByteString
    -- the columns of rows that names lists, in that order
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(encodeByNameWith)(defaultEncodeOptions, names, rows)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByName)  #574 (line in Coconut source)


def encodeByNameWith(opts: EncodeOptions, names: Header, rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #582 (line in Coconut source)
    """
    encodeByNameWith :: ToNamedRecord a => EncodeOptions -> Header -> [a] -> ByteString
    """  #585 (line in Coconut source)
    _coconut_where_first_0 = [_line(opts, names),] if opts.encIncludeHeader else []  #587 (line in Coconut source)


    return "".join(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_first_0), lambda: (_line(opts, _in_order(names, toNamedRecord(row))) for row in rows))))).encode(errors="surrogateescape")  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByNameWith)  #582 (line in Coconut source)


def _in_order(names: Header, rec: NamedRecord) -> T.List[str]:  #590 (line in Coconut source)
    missing = [name for name in names if name not in rec]  #591 (line in Coconut source)
    if missing:  #592 (line in Coconut source)
        raise KeyError("the header has fields that the record {_coconut_format_0!r} doesn't: {_coconut_format_1!r}".format(_coconut_format_0=(dict(rec)), _coconut_format_1=(missing)))  #593 (line in Coconut source)
    return [rec[name] for name in names]  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #590 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def encodeDefaultOrderedByName(rows: _coconut.typing.Iterable[T.Any], tp: T.Any=None) -> bytes:  #597 (line in Coconut source)
    """
    encodeDefaultOrderedByName :: (DefaultOrdered a, ToNamedRecord a) => [a] -> ByteString
    -- encodeByName, with the header from the type of the rows (without any
    --  rows, there's only a header if tp says what their type is)
    """  #602 (line in Coconut source)
    return _coconut_tail_call_of(encodeDefaultOrderedByNameWith)(defaultEncodeOptions, rows, tp)  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByName)  #597 (line in Coconut source)


def encodeDefaultOrderedByNameWith(opts: EncodeOptions, rows: _coconut.typing.Iterable[T.Any], tp: T.Any=None) -> bytes:  #606 (line in Coconut source)
    """
    encodeDefaultOrderedByNameWith :: (DefaultOrdered a, ToNamedRecord a) => EncodeOptions -> [a] -> ByteString
    """  #609 (line in Coconut source)
    _coconut_where_items_1 = list(rows)  #611 (line in Coconut source)


    return encodeByNameWith(opts, headerOrder(type_parts(tp)[0] if tp is not None else _coconut_where_items_1[0]), _coconut_where_items_1) if _coconut_where_items_1 or tp is not None else b""  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByNameWith)  #606 (line in Coconut source)


__all__ = ["field", "namedField", "HeaderOption", "Quoting", "DecodeOptions", "EncodeOptions", "Options", "defaultDecodeOptions", "defaultEncodeOptions", "defaultOptions", "Only", "fromOnly", "toField", "parseField", "toRecord", "parseRecord", "toNamedRecord", "parseNamedRecord", "headerOrder", "genericToRecord", "genericParseRecord", "genericToNamedRecord", "genericParseNamedRecord", "genericHeaderOrder", "deriveCSV", "index", "unsafeIndex", "lookup", "record", "namedRecord", "header", "runParser", "decode", "decodeWith", "decodeWithP", "decodeByName", "decodeByNameWith", "decodeByNameWithP", "encode", "encodeWith", "encodeByName", "encodeByNameWith", "encodeDefaultOrderedByName", "encodeDefaultOrderedByNameWith"]  #614 (line in Coconut source)
