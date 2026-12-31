#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa5fcebc8

# Compiled with Coconut version 3.4.0-post_dev116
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev116', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import csv as _csv  #41 (line in Coconut source)
import io as _io  #42 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    import typing as T  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    try:  #43 (line in Coconut source)
        T = _coconut.typing  #43 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #43 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #43 (line in Coconut source)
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
from prelude.Data.Scientific import Scientific  #60 (line in Coconut source)
from prelude.Data.Scientific import _from_text  #60 (line in Coconut source)
from prelude.typevars import TypeForm  #61 (line in Coconut source)
from prelude.util import _union_variants  #62 (line in Coconut source)
from prelude.util import type_parts  #62 (line in Coconut source)
from prelude.util import field_types  #62 (line in Coconut source)


# Fields are strs, a Record is a list of them, and a NamedRecord is a dict.
if TYPE_CHECKING:  #66 (line in Coconut source)
    Field = _coconut.TypeAliasType("Field", 'str')  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    Field = _coconut_type_alias('Field', 'str', _coconut.globals())  #66 (line in Coconut source)

if TYPE_CHECKING:  #67 (line in Coconut source)
    Name = _coconut.TypeAliasType("Name", 'str')  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    Name = _coconut_type_alias('Name', 'str', _coconut.globals())  #67 (line in Coconut source)

if TYPE_CHECKING:  #68 (line in Coconut source)
    Header = _coconut.TypeAliasType("Header", '_coconut.typing.Sequence[Name]')  # type: _coconut.typing.TypeAlias  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    Header = _coconut_type_alias('Header', '_coconut.typing.Sequence[Name]', _coconut.globals())  #68 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    Record = _coconut.TypeAliasType("Record", '_coconut.typing.Sequence[Field]')  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    Record = _coconut_type_alias('Record', '_coconut.typing.Sequence[Field]', _coconut.globals())  #69 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    NamedRecord = _coconut.TypeAliasType("NamedRecord", 'T.Mapping[Name, Field]')  # type: _coconut.typing.TypeAlias  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    NamedRecord = _coconut_type_alias('NamedRecord', 'T.Mapping[Name, Field]', _coconut.globals())  #70 (line in Coconut source)



class _coconut_union_HeaderOption(_coconut.union_base):  #73 (line in Coconut source)
    """
    data HasHeader = HasHeader | NoHeader
    -- whether decode should skip a header
    """  #77 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    if TYPE_CHECKING:  #73 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HasHeader], _coconut.typing.Type[NoHeader]], ...]]'  #73 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HeaderOption]]'  #73 (line in Coconut source)
    else:  #73 (line in Coconut source)
        _coconut_union_variants = ('HasHeader', 'NoHeader')  #73 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HeaderOption = _coconut.class_named(_coconut_py_str('HeaderOption'))(_coconut_union_HeaderOption)  #73 (line in Coconut source)
class HasHeader(_coconut_union_HeaderOption, _coconut.collections.namedtuple("HasHeader", ()), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ()  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)

class NoHeader(_coconut_union_HeaderOption, _coconut.collections.namedtuple("NoHeader", ()), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ()  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)



if TYPE_CHECKING:  #73 (line in Coconut source)
    HeaderOption: _coconut.typing.TypeAlias = HasHeader | NoHeader  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _coconut_union_HeaderOption.__union_variants__ = (HasHeader, NoHeader)  #73 (line in Coconut source)
    _coconut_union_HeaderOption.__union__ = _coconut_union_HeaderOption  #73 (line in Coconut source)
    HeaderOption = _coconut_union_HeaderOption  #73 (line in Coconut source)

class _coconut_union_Quoting(_coconut.union_base):  #82 (line in Coconut source)
    """
    data Quoting = QuoteNone | QuoteMinimal | QuoteAll
    -- which fields to quote: QuoteMinimal quotes the ones that need it
    """  #86 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[QuoteNone], _coconut.typing.Type[QuoteMinimal], _coconut.typing.Type[QuoteAll]], ...]]'  #82 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Quoting]]'  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        _coconut_union_variants = ('QuoteNone', 'QuoteMinimal', 'QuoteAll')  #82 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Quoting = _coconut.class_named(_coconut_py_str('Quoting'))(_coconut_union_Quoting)  #82 (line in Coconut source)
class QuoteNone(_coconut_union_Quoting, _coconut.collections.namedtuple("QuoteNone", ()), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ()  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

class QuoteMinimal(_coconut_union_Quoting, _coconut.collections.namedtuple("QuoteMinimal", ()), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ()  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)

class QuoteAll(_coconut_union_Quoting, _coconut.collections.namedtuple("QuoteAll", ()), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ()  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)



if TYPE_CHECKING:  #82 (line in Coconut source)
    Quoting: _coconut.typing.TypeAlias = QuoteNone | QuoteMinimal | QuoteAll  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _coconut_union_Quoting.__union_variants__ = (QuoteNone, QuoteMinimal, QuoteAll)  #82 (line in Coconut source)
    _coconut_union_Quoting.__union__ = _coconut_union_Quoting  #82 (line in Coconut source)
    Quoting = _coconut_union_Quoting  #82 (line in Coconut source)

class DecodeOptions(_coconut.NamedTuple("DecodeOptions", [("decDelimiter", 'str')])):  #92 (line in Coconut source)
    """
    data DecodeOptions = DecodeOptions {decDelimiter :: Word8}
    """  #95 (line in Coconut source)


    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('decDelimiter',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        decDelimiter: str  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (decDelimiter,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    def __new__(cls, decDelimiter: str=","):  #92 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (decDelimiter,))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #92 (line in Coconut source)
        _field_defaults = {"decDelimiter": __new__.__defaults__[0]}  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('decDelimiter',))  #92 (line in Coconut source)

class EncodeOptions(_coconut.NamedTuple("EncodeOptions", [("encDelimiter", 'str'), ("encUseCrLf", 'bool'), ("encIncludeHeader", 'bool'), ("encQuoting", 'Quoting')])):  #98 (line in Coconut source)
    """
    data EncodeOptions = EncodeOptions {encDelimiter :: Word8, encUseCrLf :: Bool, ...}
    """  #106 (line in Coconut source)


    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('encDelimiter', 'encUseCrLf', 'encIncludeHeader', 'encQuoting')  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        encDelimiter: str  #98 (line in Coconut source)
        encUseCrLf: bool  #98 (line in Coconut source)
        encIncludeHeader: bool  #98 (line in Coconut source)
        encQuoting: Quoting  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (encDelimiter, encUseCrLf, encIncludeHeader, encQuoting,) = _coconut.data_field_getters(4)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    def __new__(cls,  #98 (line in Coconut source)
        encDelimiter: str=",",  #99 (line in Coconut source)
        encUseCrLf: bool=True,  #100 (line in Coconut source)
        encIncludeHeader: bool=True,  #101 (line in Coconut source)
        encQuoting: Quoting=QuoteMinimal()):  #102 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (encDelimiter, encUseCrLf, encIncludeHeader, encQuoting))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #98 (line in Coconut source)
        _field_defaults = {"encDelimiter": __new__.__defaults__[0], "encUseCrLf": __new__.__defaults__[1], "encIncludeHeader": __new__.__defaults__[2], "encQuoting": __new__.__defaults__[3]}  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('encDelimiter', 'encUseCrLf', 'encIncludeHeader', 'encQuoting'))  #98 (line in Coconut source)

class Options(_coconut.NamedTuple("Options", [("fieldLabelModifier", '_coconut.typing.Callable[[str], str]')])):  #109 (line in Coconut source)
    """
    data Options = Options {fieldLabelModifier :: String -> String}
    -- how a data type's fields are named in a header
    """  #113 (line in Coconut source)


    #: defaultDecodeOptions :: DecodeOptions
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('fieldLabelModifier',)  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        fieldLabelModifier: _coconut.typing.Callable[[str], str]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fieldLabelModifier,) = _coconut.data_field_getters(1)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    def __new__(cls, fieldLabelModifier: _coconut.typing.Callable[[str], str]=ident):  #109 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (fieldLabelModifier,))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #109 (line in Coconut source)
        _field_defaults = {"fieldLabelModifier": __new__.__defaults__[0]}  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fieldLabelModifier',))  #109 (line in Coconut source)

defaultDecodeOptions = DecodeOptions()  #117 (line in Coconut source)

#: defaultEncodeOptions :: EncodeOptions
defaultEncodeOptions = EncodeOptions()  #120 (line in Coconut source)

#: defaultOptions :: Options
defaultOptions = Options()  #123 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #126 (line in Coconut source)
if TYPE_CHECKING:  #126 (line in Coconut source)
    class _coconut_data_fields_Only(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #126 (line in Coconut source)
        __match_args__ = ('fromOnly',)  #126 (line in Coconut source)
        def __new__(cls, fromOnly: '_coconut_typevar_A_0'):  #126 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #126 (line in Coconut source)
        @_coconut.property  #126 (line in Coconut source)
        def fromOnly(self) -> '_coconut_typevar_A_0':  #126 (line in Coconut source)
            raise _coconut.NotImplementedError()  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    class _coconut_data_fields_Only(_coconut.NamedTuple("Only", [("fromOnly", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #126 (line in Coconut source)
        __slots__ = ()  #126 (line in Coconut source)
class Only(_coconut_data_fields_Only[_coconut_typevar_A_0], Wrapper, _coconut.typing.Generic[_coconut_typevar_A_0]):  #126 (line in Coconut source)
    """
    newtype Only a = Only {fromOnly :: a}
    -- a record with one field
    """  #130 (line in Coconut source)


    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('fromOnly',)  #126 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        fromOnly: _coconut_typevar_A_0  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fromOnly,) = _coconut.data_field_getters(1)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fromOnly',))  #126 (line in Coconut source)

fromOnly = ((lambda _coconut_obj: _coconut_obj.fromOnly) if TYPE_CHECKING else _coconut.operator.attrgetter("fromOnly"))  #133 (line in Coconut source)


# Fields:


if TYPE_CHECKING:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def toField(x: T.Any) -> str:  #139 (line in Coconut source)
        """
    toField :: ToField a => a -> Field
    """  #139 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_x_0 = x  #144 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toField__"):  #144 (line in Coconut source)
            return method(_coconut_case_x_0, "__toField__")()  #144 (line in Coconut source)
        if _coconut.isinstance(x, str):  #145 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #145 (line in Coconut source)
            return str(_coconut_case_x_1)  #145 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #146 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #146 (line in Coconut source)
            return "true" if _coconut_case_x_2 else "false"  #146 (line in Coconut source)
        if _coconut.isinstance(x, float):  #147 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #147 (line in Coconut source)
            return repr(_coconut_case_x_3)  #147 (line in Coconut source)
        _coconut_case_item_0 = x  #148 (line in Coconut source)
        if _coconut.bool():  #148 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #148 (line in Coconut source)
            return str(_coconut_case_x_4)  #148 (line in Coconut source)
        _coconut_case_item_1 = x  #149 (line in Coconut source)
        if _coconut.bool():  #149 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #149 (line in Coconut source)
            return _coconut_case_x_5.decode(errors="surrogateescape")  #149 (line in Coconut source)
        if x is None:  #150 (line in Coconut source)
            return ""  #150 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #151 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #151 (line in Coconut source)
            return ""  #151 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #152 (line in Coconut source)
            y = _coconut_sentinel  #152 (line in Coconut source)
            return toField(y)  #152 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #153 (line in Coconut source)
            l = _coconut_sentinel  #153 (line in Coconut source)
            return toField(l)  #153 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #154 (line in Coconut source)
            r = _coconut_sentinel  #154 (line in Coconut source)
            return toField(r)  #154 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #155 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #155 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #155 (line in Coconut source)
            return toField(_coconut_case_x_6.unwrap())  #155 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #156 (line in Coconut source)
        if (hasattr)(_coconut_case_x_7, "_fields") and not _coconut_case_x_7._fields:  #156 (line in Coconut source)
            return type(_coconut_case_x_7).__name__  #156 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #157 (line in Coconut source)
        raise TypeError(f"no ToField instance for {type(_coconut_case_x_8).__name__}")  #158 (line in Coconut source)


else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #139 (line in Coconut source)
    def toField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)
        """
    toField :: ToField a => a -> Field
    """  #139 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #139 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #139 (line in Coconut source)
        while True:  #139 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #139 (line in Coconut source)
            if not _coconut_match_check_0:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #144 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #144 (line in Coconut source)
                    if not _coconut_match_kwargs:  #144 (line in Coconut source)
                        _coconut_match_check_0 = True  #144 (line in Coconut source)
                if _coconut_match_check_0:  #144 (line in Coconut source)
                    x = _coconut_match_set_name_x  #144 (line in Coconut source)
                    if (defines)(x, "__toField__"):  #144 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toField__"))()  #144 (line in Coconut source)
                    else:  #144 (line in Coconut source)
                        _coconut_match_check_0 = False  #144 (line in Coconut source)

            if not _coconut_match_check_0:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #145 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, str):  #145 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)
                    x = _coconut_match_set_name_x  #145 (line in Coconut source)

                    return str(x)  #145 (line in Coconut source)

            if not _coconut_match_check_0:  #146 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #146 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, bool):  #146 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_0 = True  #146 (line in Coconut source)
                if _coconut_match_check_0:  #146 (line in Coconut source)
                    x = _coconut_match_set_name_x  #146 (line in Coconut source)

                    return "true" if x else "false"  #146 (line in Coconut source)

            if not _coconut_match_check_0:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #147 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_3, float):  #147 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_match_check_0:  #147 (line in Coconut source)
                    x = _coconut_match_set_name_x  #147 (line in Coconut source)

                    return repr(x)  #147 (line in Coconut source)

            if not _coconut_match_check_0:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #148 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, (int, Scientific)):  #148 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)
                    x = _coconut_match_set_name_x  #148 (line in Coconut source)

                    return str(x)  #148 (line in Coconut source)

            if not _coconut_match_check_0:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #149 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, (bytes, bytearray)):  #149 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_0 = True  #149 (line in Coconut source)
                if _coconut_match_check_0:  #149 (line in Coconut source)
                    x = _coconut_match_set_name_x  #149 (line in Coconut source)

                    return _coconut_tail_call_of(x.decode)(errors="surrogateescape")  #149 (line in Coconut source)

            if not _coconut_match_check_0:  #150 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
                if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)
                if _coconut_match_check_0:  #150 (line in Coconut source)

                    return ""  #150 (line in Coconut source)

            if not _coconut_match_check_0:  #151 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
                if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #151 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, Nothing):  #151 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #151 (line in Coconut source)
                            if not _coconut_match_kwargs:  #151 (line in Coconut source)
                                _coconut_match_check_0 = True  #151 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #151 (line in Coconut source)
                            _coconut_match_check_0 = None  #151 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #151 (line in Coconut source)
                if _coconut_match_check_0:  #151 (line in Coconut source)

                    return ""  #151 (line in Coconut source)

            if not _coconut_match_check_0:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
                if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #152 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Just):  #152 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #152 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_9[0]  #152 (line in Coconut source)
                            if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                _coconut_match_check_0 = True  #152 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #152 (line in Coconut source)
                            _coconut_match_check_0 = None  #152 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #152 (line in Coconut source)
                if _coconut_match_check_0:  #152 (line in Coconut source)
                    y = _coconut_match_set_name_y  #152 (line in Coconut source)

                    try:  #152 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #152 (line in Coconut source)
                    except _coconut.NameError:  #152 (line in Coconut source)
                        _coconut_tre_check_0 = False  #152 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #152 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(y)  #152 (line in Coconut source)
                        continue  #152 (line in Coconut source)
                    else:  #152 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(y)  #152 (line in Coconut source)


            if not _coconut_match_check_0:  #153 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #153 (line in Coconut source)
                if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #153 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Left):  #153 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Left, 'Left', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #153 (line in Coconut source)
                            _coconut_match_set_name_l = _coconut_match_temp_11[0]  #153 (line in Coconut source)
                            if not _coconut_match_kwargs:  #153 (line in Coconut source)
                                _coconut_match_check_0 = True  #153 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #153 (line in Coconut source)
                            _coconut_match_check_0 = None  #153 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, Left, 'Left', 1, ())  #153 (line in Coconut source)
                if _coconut_match_check_0:  #153 (line in Coconut source)
                    l = _coconut_match_set_name_l  #153 (line in Coconut source)

                    try:  #153 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #153 (line in Coconut source)
                    except _coconut.NameError:  #153 (line in Coconut source)
                        _coconut_tre_check_0 = False  #153 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #153 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(l)  #153 (line in Coconut source)
                        continue  #153 (line in Coconut source)
                    else:  #153 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(l)  #153 (line in Coconut source)


            if not _coconut_match_check_0:  #154 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #154 (line in Coconut source)
                if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #154 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Right):  #154 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Right, 'Right', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #154 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_13[0]  #154 (line in Coconut source)
                            if not _coconut_match_kwargs:  #154 (line in Coconut source)
                                _coconut_match_check_0 = True  #154 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #154 (line in Coconut source)
                            _coconut_match_check_0 = None  #154 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, Right, 'Right', 1, ())  #154 (line in Coconut source)
                if _coconut_match_check_0:  #154 (line in Coconut source)
                    r = _coconut_match_set_name_r  #154 (line in Coconut source)

                    try:  #154 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #154 (line in Coconut source)
                    except _coconut.NameError:  #154 (line in Coconut source)
                        _coconut_tre_check_0 = False  #154 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #154 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(r)  #154 (line in Coconut source)
                        continue  #154 (line in Coconut source)
                    else:  #154 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(r)  #154 (line in Coconut source)


            if not _coconut_match_check_0:  #155 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #155 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, Wrapper):  #155 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_0 = True  #155 (line in Coconut source)
                if _coconut_match_check_0:  #155 (line in Coconut source)
                    x = _coconut_match_set_name_x  #155 (line in Coconut source)

                    try:  #155 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #155 (line in Coconut source)
                    except _coconut.NameError:  #155 (line in Coconut source)
                        _coconut_tre_check_0 = False  #155 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #155 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x.unwrap())  #155 (line in Coconut source)
                        continue  #155 (line in Coconut source)
                    else:  #155 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(x.unwrap())  #155 (line in Coconut source)


            if not _coconut_match_check_0:  #156 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #156 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #156 (line in Coconut source)
                    if not _coconut_match_kwargs:  #156 (line in Coconut source)
                        _coconut_match_check_0 = True  #156 (line in Coconut source)
                if _coconut_match_check_0:  #156 (line in Coconut source)
                    x = _coconut_match_set_name_x  #156 (line in Coconut source)
                    if (hasattr)(x, "_fields") and not x._fields:  #156 (line in Coconut source)

                        return type(x).__name__  #156 (line in Coconut source)
                    else:  #156 (line in Coconut source)
                        _coconut_match_check_0 = False  #156 (line in Coconut source)

            if not _coconut_match_check_0:  #157 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #157 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #157 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_16  #157 (line in Coconut source)
                    if not _coconut_match_kwargs:  #157 (line in Coconut source)
                        _coconut_match_check_0 = True  #157 (line in Coconut source)
                if _coconut_match_check_0:  #157 (line in Coconut source)
                    x = _coconut_match_set_name_x  #157 (line in Coconut source)

                    raise TypeError(f"no ToField instance for {type(x).__name__}")  #158 (line in Coconut source)



            if not _coconut_match_check_0:  #139 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toField', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #139 (line in Coconut source)
            return None  #139 (line in Coconut source)

    _coconut_recursive_func_0 = toField  #139 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def parseField(tp: TypeForm[_coconut_typevar_A_1], s: str) -> Either[str, _coconut_typevar_A_1]:  #161 (line in Coconut source)
    """
    parseField :: FromField a => Field -> Parser a
    -- s as a tp, or an error message
    """  #165 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #167 (line in Coconut source)


    return _coconut_tail_call_of(_parse_field)(_coconut_where_origin_0, _coconut_where_args_0, s)  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseField)  #161 (line in Coconut source)


if TYPE_CHECKING:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def _parse_field(origin: T.Any, args: T.Tuple[T.Any, ...], s: str) -> Either[str, T.Any]:  #170 (line in Coconut source)

        _coconut_case_origin_0 = origin  #172 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__parseField__"):  #175 (line in Coconut source)
            return method(_coconut_case_origin_0, "__parseField__")(s, *args)  #176 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #177 (line in Coconut source)
        if _coconut_case_origin_1 in (str, T.Any, object):  #177 (line in Coconut source)
            return Right(s)  #177 (line in Coconut source)
        _coconut_case_item_2 = origin  #178 (line in Coconut source)
        if _coconut.bool():  #178 (line in Coconut source)
            return Right(s.encode(errors="surrogateescape"))  #178 (line in Coconut source)
        _coconut_case_item_3 = origin  #179 (line in Coconut source)
        if _coconut.bool():  #179 (line in Coconut source)
            return {"true": Right(True), "false": Right(False)}.get(  #179 (line in Coconut source)
                s.strip().lower(), _expected("Bool", s))  #180 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #182 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_2, int):  #182 (line in Coconut source)
            return _number(_coconut_case_origin_2, "Int", s)  #182 (line in Coconut source)
        _coconut_case_item_4 = origin  #183 (line in Coconut source)
        if _coconut.bool():  #183 (line in Coconut source)
            return _number(float, "Double", s)  #183 (line in Coconut source)
        _coconut_case_item_5 = origin  #184 (line in Coconut source)
        if _coconut.bool():  #184 (line in Coconut source)
            return maybe(  #184 (line in Coconut source)
                _expected("Scientific", s), Right, _from_text(s.strip()))  #185 (line in Coconut source)
        if s == "":  #187 (line in Coconut source)
            _coconut_case_origin_3 = _coconut_sentinel  #187 (line in Coconut source)
            if _coconut_case_origin_3 is Maybe or _coconut_case_origin_3 is Just:  #187 (line in Coconut source)
                return Right(nothing)  #187 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #188 (line in Coconut source)
        if _coconut_case_origin_4 is Maybe or _coconut_case_origin_4 is Just:  #191 (line in Coconut source)
            return (fmap)(Just, parseField(_arg(args), s))  #192 (line in Coconut source)
        _coconut_case_item_6 = origin  #193 (line in Coconut source)
        if s == "" and _coconut.bool():  #193 (line in Coconut source)
            if type(None) in args:  #193 (line in Coconut source)
                return Right(None)  #193 (line in Coconut source)
        if _coconut.bool():  #194 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #194 (line in Coconut source)
            return _first_that_fits(  #194 (line in Coconut source)
                [tp for tp in _coconut_case_args_0 if tp is not type(None)], s)  #195 (line in Coconut source)
        _coconut_case_item_7 = origin  #197 (line in Coconut source)
        if _coconut.bool():  #197 (line in Coconut source)
            _coconut_case_args_1 = _coconut_sentinel  #197 (line in Coconut source)
            return Right(  #197 (line in Coconut source)
                either(const(Left(s)), Right, parseField(_arg(_coconut_case_args_1[1:]), s)))  #198 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_2 = _coconut_sentinel  #200 (line in Coconut source)
        if (_is_subclass)(_coconut_case_origin_5, Wrapper):  #200 (line in Coconut source)
            return ((fmap)(_coconut_case_origin_5, parseField(_arg(_types(_coconut_case_origin_5, _coconut_case_args_2)), s)))  #201 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_sentinel  #203 (line in Coconut source)
        if _is_enumeration(_coconut_case_origin_6):  #203 (line in Coconut source)
            return ({tp.__name__: Right(tp()) for tp in _variants(_coconut_case_origin_6)}.get(  #204 (line in Coconut source)
                    s, _expected(_coconut_case_origin_6.__name__, s)))  #205 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_sentinel  #208 (line in Coconut source)
        raise TypeError(f"no FromField instance for {_type_name(_coconut_case_origin_7)}")  #209 (line in Coconut source)


else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('0 origin, args, s', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "s": 'str', "return": 'Either[str, T.Any]'})  #170 (line in Coconut source)
    def _parse_field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #170 (line in Coconut source)
        if not _coconut_match_check_1:  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #172 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #172 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #172 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #172 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #172 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_17  #172 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_18  #172 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_19  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  #172 (line in Coconut source)
                    _coconut_match_check_1 = True  #172 (line in Coconut source)
            if _coconut_match_check_1:  #172 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #172 (line in Coconut source)
                args = _coconut_match_set_name_args  #172 (line in Coconut source)
                s = _coconut_match_set_name_s  #172 (line in Coconut source)
                if (defines)(origin, "__parseField__"):  #175 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseField__"))(s, *args)  #176 (line in Coconut source)
                else:  #175 (line in Coconut source)
                    _coconut_match_check_1 = False  #172 (line in Coconut source)

        if not _coconut_match_check_1:  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #177 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #177 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #177 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_20  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  #177 (line in Coconut source)
                    _coconut_match_check_1 = True  #177 (line in Coconut source)
            if _coconut_match_check_1:  #177 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #177 (line in Coconut source)
                s = _coconut_match_set_name_s  #177 (line in Coconut source)
                if origin in (str, T.Any, object):  #177 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(s)  #177 (line in Coconut source)
                else:  #177 (line in Coconut source)
                    _coconut_match_check_1 = False  #177 (line in Coconut source)

        if not _coconut_match_check_1:  #178 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #178 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #178 (line in Coconut source)
                if _coconut_match_args[0] == bytes:  #178 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #178 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #178 (line in Coconut source)
                    if not _coconut_match_kwargs:  #178 (line in Coconut source)
                        _coconut_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                s = _coconut_match_set_name_s  #178 (line in Coconut source)

                return _coconut_tail_call_of(Right)(s.encode(errors="surrogateescape"))  #178 (line in Coconut source)

        if not _coconut_match_check_1:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #179 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #179 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_22  #179 (line in Coconut source)
                    if not _coconut_match_kwargs:  #179 (line in Coconut source)
                        _coconut_match_check_1 = True  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                s = _coconut_match_set_name_s  #179 (line in Coconut source)

                return _coconut_tail_call_of({"true": Right(True), "false": Right(False)}.get)(  #179 (line in Coconut source)
                    s.strip().lower(), _expected("Bool", s))  #180 (line in Coconut source)

        if not _coconut_match_check_1:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #182 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #182 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_23  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #182 (line in Coconut source)
                s = _coconut_match_set_name_s  #182 (line in Coconut source)
                if (_is_subclass)(origin, int):  #182 (line in Coconut source)

                    return _coconut_tail_call_of(_number)(origin, "Int", s)  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_1 = False  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                if _coconut_match_args[0] == float:  #183 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #183 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_24  #183 (line in Coconut source)
                    if not _coconut_match_kwargs:  #183 (line in Coconut source)
                        _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                s = _coconut_match_set_name_s  #183 (line in Coconut source)

                return _coconut_tail_call_of(_number)(float, "Double", s)  #183 (line in Coconut source)

        if not _coconut_match_check_1:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                if _coconut_match_args[0] == Scientific:  #184 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #184 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_25  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_1 = True  #184 (line in Coconut source)
            if _coconut_match_check_1:  #184 (line in Coconut source)
                s = _coconut_match_set_name_s  #184 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(  #184 (line in Coconut source)
                    _expected("Scientific", s), Right, _from_text(s.strip()))  #185 (line in Coconut source)

        if not _coconut_match_check_1:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                if _coconut_match_args[2] == "":  #187 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_1 = True  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #187 (line in Coconut source)
                if origin is Maybe or origin is Just:  #187 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(nothing)  #187 (line in Coconut source)
                else:  #187 (line in Coconut source)
                    _coconut_match_check_1 = False  #187 (line in Coconut source)

        if not _coconut_match_check_1:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #188 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #188 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #188 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_26  #188 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_27  #188 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_28  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_1 = True  #188 (line in Coconut source)
            if _coconut_match_check_1:  #188 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #188 (line in Coconut source)
                args = _coconut_match_set_name_args  #188 (line in Coconut source)
                s = _coconut_match_set_name_s  #188 (line in Coconut source)
                if origin is Maybe or origin is Just:  #191 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(Just, parseField(_arg(args), s))  #192 (line in Coconut source)
                else:  #191 (line in Coconut source)
                    _coconut_match_check_1 = False  #188 (line in Coconut source)

        if not _coconut_match_check_1:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #193 (line in Coconut source)
                if (_coconut_match_args[0] == T.Union) and (_coconut_match_args[2] == ""):  #193 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #193 (line in Coconut source)
                    if not _coconut_match_kwargs:  #193 (line in Coconut source)
                        _coconut_match_check_1 = True  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)
                args = _coconut_match_set_name_args  #193 (line in Coconut source)
                if type(None) in args:  #193 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(None)  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut_match_check_1 = False  #193 (line in Coconut source)

        if not _coconut_match_check_1:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #194 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #194 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #194 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_29  #194 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_30  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                        _coconut_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                args = _coconut_match_set_name_args  #194 (line in Coconut source)
                s = _coconut_match_set_name_s  #194 (line in Coconut source)

                return _coconut_tail_call_of(_first_that_fits)(  #194 (line in Coconut source)
                    [tp for tp in args if tp is not type(None)], s)  #195 (line in Coconut source)

        if not _coconut_match_check_1:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                if _coconut_match_args[0] == Either:  #197 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #197 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #197 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_31  #197 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_32  #197 (line in Coconut source)
                    if not _coconut_match_kwargs:  #197 (line in Coconut source)
                        _coconut_match_check_1 = True  #197 (line in Coconut source)
            if _coconut_match_check_1:  #197 (line in Coconut source)
                args = _coconut_match_set_name_args  #197 (line in Coconut source)
                s = _coconut_match_set_name_s  #197 (line in Coconut source)

                return _coconut_tail_call_of(Right)(  #197 (line in Coconut source)
                    either(const(Left(s)), Right, parseField(_arg(args[1:]), s)))  #198 (line in Coconut source)

        if not _coconut_match_check_1:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #200 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #200 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #200 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_33  #200 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_34  #200 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_35  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_match_check_1:  #200 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #200 (line in Coconut source)
                args = _coconut_match_set_name_args  #200 (line in Coconut source)
                s = _coconut_match_set_name_s  #200 (line in Coconut source)
                if (_is_subclass)(origin, Wrapper):  #200 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(origin, parseField(_arg(_types(origin, args)), s))  #201 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    _coconut_match_check_1 = False  #200 (line in Coconut source)

        if not _coconut_match_check_1:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("s" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #203 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("s")  #203 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_36  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_1 = True  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #203 (line in Coconut source)
                s = _coconut_match_set_name_s  #203 (line in Coconut source)
                if _is_enumeration(origin):  #203 (line in Coconut source)

                    return _coconut_tail_call_of({tp.__name__: Right(tp()) for tp in _variants(origin)}.get)(  #204 (line in Coconut source)
                            s, _expected(origin.__name__, s))  #205 (line in Coconut source)
                else:  #203 (line in Coconut source)
                    _coconut_match_check_1 = False  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #208 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #208 (line in Coconut source)

                raise TypeError(f"no FromField instance for {_type_name(origin)}")  #209 (line in Coconut source)



        if _coconut_match_check_1 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_field', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




@_coconut_tco  #212 (line in Coconut source)
def _type_name(tp: T.Any) -> str:  #212 (line in Coconut source)
    if TYPE_CHECKING:  #212 (line in Coconut source)
        return getattr(tp, "__name__", None) or repr(tp).replace(  #212 (line in Coconut source)
            "typing.", "")  #213 (line in Coconut source)
    else:  #212 (line in Coconut source)
        _coconut_tail_operand_0 = getattr(tp, "__name__", None)  #212 (line in Coconut source)
        if _coconut_tail_operand_0:  #212 (line in Coconut source)
            return _coconut_tail_operand_0  #212 (line in Coconut source)
        return _coconut_tail_call_of(repr(tp).replace)(  #212 (line in Coconut source)
            "typing.", "")  #213 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #212 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _expected(name: str, s: str) -> Either:  #217 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'expected {name}, got "{s}"')  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #217 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _number(tp: T.Any, name: str, s: str) -> Either:  #220 (line in Coconut source)
    _coconut_where_parsed_0 = safe_call(tp, s)  #222 (line in Coconut source)


    if _coconut_where_parsed_0.error:  #221 (line in Coconut source)
        return _coconut_tail_call_of(_expected)(name, s)  #221 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_coconut_where_parsed_0.result)  #221 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #220 (line in Coconut source)


def _arg(args: _coconut.typing.Sequence[T.Any]) -> T.Any:  #225 (line in Coconut source)
    return args[0] if args else T.Any  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #225 (line in Coconut source)


def _is_subclass(origin: T.Any, cls: type) -> bool:  #228 (line in Coconut source)
    return ((isinstance)(origin, type) and (issubclass)(origin, cls))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subclass)  #228 (line in Coconut source)


def _types(cls: T.Any, args: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #233 (line in Coconut source)
    return ((list)(field_types(cls, args).values()))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_types)  #233 (line in Coconut source)


def _variants(origin: T.Any) -> T.List[T.Any]:  #238 (line in Coconut source)
    return list(_union_variants(origin)) or ([origin,] if (hasattr)(origin, "_fields") else [])  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variants)  #238 (line in Coconut source)


def _is_enumeration(origin: T.Any) -> bool:  #242 (line in Coconut source)
    return ((isinstance)(origin, type)  #243 (line in Coconut source)
        and bool(_variants(origin))  #244 (line in Coconut source)
        and all((not tp._fields for tp in _variants(origin))))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enumeration)  #242 (line in Coconut source)


def _first_that_fits(tps: T.List[T.Any], s: str) -> Either:  #249 (line in Coconut source)
    _coconut_where_results_0 = [parseField(tp, s) for tp in tps]  #251 (line in Coconut source)


    # Records:


    return next((r for r in _coconut_where_results_0 if (isinstance)(r, Right)), _coconut_where_results_0[-1])  #250 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_that_fits)  #249 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def _collect(results: _coconut.typing.Iterable[Either]) -> Either:  #257 (line in Coconut source)
    """Right of the list of the values, or the first Left."""  #258 (line in Coconut source)
    _coconut_where_items_0 = tuple(results)  #262 (line in Coconut source)


    if (__coconut_none_coalesce_0__ := next((r for r in _coconut_where_items_0 if (isinstance)(r, Left)), None)) is None:  #259 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #259 (line in Coconut source)
            [r.x for r in _coconut_where_items_0])  #260 (line in Coconut source)
    return __coconut_none_coalesce_0__  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #257 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def _in(place: str, result: Either) -> Either:  #265 (line in Coconut source)
    if (isinstance)(result, Left):  #266 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"{place}: {result.x}")  #266 (line in Coconut source)
    return result  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in)  #265 (line in Coconut source)


if TYPE_CHECKING:  #270 (line in Coconut source)
    def toRecord(x: T.Any) -> T.List[str]:  #270 (line in Coconut source)
        """
    toRecord :: ToRecord a => a -> Record
    """  #270 (line in Coconut source)

        _coconut_case_x_9 = x  #275 (line in Coconut source)
        if (defines)(_coconut_case_x_9, "__toRecord__"):  #275 (line in Coconut source)
            return list(method(_coconut_case_x_9, "__toRecord__")())  #275 (line in Coconut source)
        _coconut_case_item_8 = x  #276 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_abc.Iterable, _coconut.typing.cast(_abc.Iterable, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #276 (line in Coconut source)
        if _coconut.bool():  #278 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #276 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_8, _coconut_case_instance_2)  #278 (line in Coconut source)
            if not (isinstance)(_coconut_case_x_10, (str, bytes, bytearray, _abc.Mapping)):  #278 (line in Coconut source)
                return list(map(toField, _coconut_case_x_10))  #279 (line in Coconut source)
        _coconut_case_x_11 = _coconut_sentinel  #280 (line in Coconut source)
        raise TypeError(f"no ToRecord instance for {type(_coconut_case_x_11).__name__}")  #281 (line in Coconut source)


else:  #270 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[str]'})  #270 (line in Coconut source)
    def toRecord(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
        """
    toRecord :: ToRecord a => a -> Record
    """  #270 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #270 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #270 (line in Coconut source)
        if not _coconut_match_check_2:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #275 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_2 = True  #275 (line in Coconut source)
            if _coconut_match_check_2:  #275 (line in Coconut source)
                x = _coconut_match_set_name_x  #275 (line in Coconut source)
                if (defines)(x, "__toRecord__"):  #275 (line in Coconut source)

                    return list(method(x, "__toRecord__")())  #275 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    _coconut_match_check_2 = False  #275 (line in Coconut source)

        if not _coconut_match_check_2:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #276 (line in Coconut source)
                if (isinstance)(  #276 (line in Coconut source)
                    _coconut_match_temp_38, _abc.Iterable):  #277 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_2 = True  #276 (line in Coconut source)
            if _coconut_match_check_2:  #276 (line in Coconut source)
                x = _coconut_match_set_name_x  #276 (line in Coconut source)
                if not (isinstance)(x, (str, bytes, bytearray, _abc.Mapping)):  #278 (line in Coconut source)

                    return list(map(toField, x))  #279 (line in Coconut source)
                else:  #278 (line in Coconut source)
                    _coconut_match_check_2 = False  #276 (line in Coconut source)

        if not _coconut_match_check_2:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #280 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_2 = True  #280 (line in Coconut source)
            if _coconut_match_check_2:  #280 (line in Coconut source)
                x = _coconut_match_set_name_x  #280 (line in Coconut source)

                raise TypeError(f"no ToRecord instance for {type(x).__name__}")  #281 (line in Coconut source)



        if _coconut_match_check_2 is False:  #270 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toRecord', _coconut_match_args, _coconut_match_kwargs)  #270 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def parseRecord(tp: TypeForm[_coconut_typevar_A_2], rec: Record) -> Either[str, _coconut_typevar_A_2]:  #284 (line in Coconut source)
    """
    parseRecord :: FromRecord a => Record -> Parser a
    """  #287 (line in Coconut source)
    _coconut_where_origin_1, _coconut_where_args_1 = type_parts(tp)  #289 (line in Coconut source)


    return _coconut_tail_call_of(_parse_record)(_coconut_where_origin_1, _coconut_where_args_1, rec)  #288 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRecord)  #284 (line in Coconut source)


if TYPE_CHECKING:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def _parse_record(origin: T.Any, args: T.Tuple[T.Any, ...], rec: Record) -> Either[str, T.Any]:  #292 (line in Coconut source)

        _coconut_case_origin_8 = origin  #294 (line in Coconut source)
        if (defines)(_coconut_case_origin_8, "__parseRecord__"):  #297 (line in Coconut source)
            return method(_coconut_case_origin_8, "__parseRecord__")(rec, *args)  #298 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_sentinel  #299 (line in Coconut source)
        if _coconut_case_origin_9 is T.Any or _coconut_case_origin_9 is object:  #299 (line in Coconut source)
            return Right(list(rec))  #299 (line in Coconut source)
        _coconut_case_item_9 = origin  #300 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #300 (line in Coconut source)
        _coconut_case_item_10 = args  #300 (line in Coconut source)
        if _coconut.bool():  #300 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence)  #300 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #300 (line in Coconut source)
            _coconut_case_item_11 = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #300 (line in Coconut source)
            tp = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #300 (line in Coconut source)
            return (fmap)(tuple, _parse_fields([tp,] * len(rec), rec))  #300 (line in Coconut source)
        _coconut_case_item_12 = origin  #301 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #301 (line in Coconut source)
        _coconut_case_item_13 = args  #301 (line in Coconut source)
        if _coconut.bool():  #301 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence)  #301 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 0  #301 (line in Coconut source)
            return Right(tuple(rec))  #301 (line in Coconut source)
        _coconut_case_item_14 = origin  #302 (line in Coconut source)
        if _coconut.bool():  #302 (line in Coconut source)
            _coconut_case_args_3 = _coconut_sentinel  #302 (line in Coconut source)
            return (fmap)(tuple, _parse_exactly("a tuple", list(_coconut_case_args_3), rec))  #302 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_case_args_4 = _coconut_sentinel  #303 (line in Coconut source)
        if _coconut_case_origin_10 in (list, _abc.Sequence, _abc.Iterable):  #306 (line in Coconut source)
            return _parse_fields([_arg(_coconut_case_args_4),] * len(rec), rec)  #307 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_case_args_5 = _coconut_sentinel  #308 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_11, "_fields"):  #308 (line in Coconut source)
            return ((fmap)(lambda fields: _coconut_case_origin_11(*fields),  #310 (line in Coconut source)
                _parse_exactly(_coconut_case_origin_11.__name__, _types(_coconut_case_origin_11, _coconut_case_args_5), rec)))  #309 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_sentinel  #312 (line in Coconut source)
        raise TypeError(f"no FromRecord instance for {_type_name(_coconut_case_origin_12)}")  #313 (line in Coconut source)


else:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    @_coconut_match_params('0 origin, args, rec', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "rec": 'Record', "return": 'Either[str, T.Any]'})  #292 (line in Coconut source)
    def _parse_record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #292 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #292 (line in Coconut source)
        if not _coconut_match_check_3:  #294 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #294 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #294 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #294 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #294 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #294 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_40  #294 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_41  #294 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_42  #294 (line in Coconut source)
                if not _coconut_match_kwargs:  #294 (line in Coconut source)
                    _coconut_match_check_3 = True  #294 (line in Coconut source)
            if _coconut_match_check_3:  #294 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #294 (line in Coconut source)
                args = _coconut_match_set_name_args  #294 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #294 (line in Coconut source)
                if (defines)(origin, "__parseRecord__"):  #297 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseRecord__"))(rec, *args)  #298 (line in Coconut source)
                else:  #297 (line in Coconut source)
                    _coconut_match_check_3 = False  #294 (line in Coconut source)

        if not _coconut_match_check_3:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #299 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #299 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_43  #299 (line in Coconut source)
                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                    _coconut_match_check_3 = True  #299 (line in Coconut source)
            if _coconut_match_check_3:  #299 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #299 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #299 (line in Coconut source)
                if origin is T.Any or origin is object:  #299 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(list(rec))  #299 (line in Coconut source)
                else:  #299 (line in Coconut source)
                    _coconut_match_check_3 = False  #299 (line in Coconut source)

        if not _coconut_match_check_3:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #300 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[1]  #300 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #300 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 2):  #300 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_44[0]  #300 (line in Coconut source)
                        _coconut_match_set_name_rec = _coconut_match_temp_45  #300 (line in Coconut source)
                        if _coconut_match_temp_44[1] == ...:  #300 (line in Coconut source)
                            if not _coconut_match_kwargs:  #300 (line in Coconut source)
                                _coconut_match_check_3 = True  #300 (line in Coconut source)
            if _coconut_match_check_3:  #300 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #300 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #300 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #300 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (tp, ==...), rec)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #300 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_fields([tp,] * len(rec), rec))  #300 (line in Coconut source)

        if not _coconut_match_check_3:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #301 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1]  #301 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #301 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_46) == 0):  #301 (line in Coconut source)
                        _coconut_match_set_name_rec = _coconut_match_temp_47  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_3 = True  #301 (line in Coconut source)
            if _coconut_match_check_3:  #301 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #301 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #301 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (), rec)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #301 (line in Coconut source)

                return _coconut_tail_call_of(Right)(tuple(rec))  #301 (line in Coconut source)

        if not _coconut_match_check_3:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #302 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #302 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #302 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_48  #302 (line in Coconut source)
                    _coconut_match_set_name_rec = _coconut_match_temp_49  #302 (line in Coconut source)
                    if not _coconut_match_kwargs:  #302 (line in Coconut source)
                        _coconut_match_check_3 = True  #302 (line in Coconut source)
            if _coconut_match_check_3:  #302 (line in Coconut source)
                args = _coconut_match_set_name_args  #302 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #302 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(tuple, _parse_exactly("a tuple", list(args), rec))  #302 (line in Coconut source)

        if not _coconut_match_check_3:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #303 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #303 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #303 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_50  #303 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_51  #303 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_52  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_3 = True  #303 (line in Coconut source)
            if _coconut_match_check_3:  #303 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #303 (line in Coconut source)
                args = _coconut_match_set_name_args  #303 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #303 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #306 (line in Coconut source)

                    return _coconut_tail_call_of(_parse_fields)([_arg(args),] * len(rec), rec)  #307 (line in Coconut source)
                else:  #306 (line in Coconut source)
                    _coconut_match_check_3 = False  #303 (line in Coconut source)

        if not _coconut_match_check_3:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #308 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #308 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #308 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_53  #308 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_54  #308 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_55  #308 (line in Coconut source)
                if not _coconut_match_kwargs:  #308 (line in Coconut source)
                    _coconut_match_check_3 = True  #308 (line in Coconut source)
            if _coconut_match_check_3:  #308 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #308 (line in Coconut source)
                args = _coconut_match_set_name_args  #308 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #308 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #308 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda fields: origin(*fields),  #310 (line in Coconut source)
                        _parse_exactly(origin.__name__, _types(origin, args), rec))  #309 (line in Coconut source)
                else:  #308 (line in Coconut source)
                    _coconut_match_check_3 = False  #308 (line in Coconut source)

        if not _coconut_match_check_3:  #312 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #312 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #312 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #312 (line in Coconut source)
                if not _coconut_match_kwargs:  #312 (line in Coconut source)
                    _coconut_match_check_3 = True  #312 (line in Coconut source)
            if _coconut_match_check_3:  #312 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #312 (line in Coconut source)

                raise TypeError(f"no FromRecord instance for {_type_name(origin)}")  #313 (line in Coconut source)



        if _coconut_match_check_3 is False:  #292 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_record', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)




@_coconut_tco  #316 (line in Coconut source)
def _parse_exactly(name: str, tps: T.List[T.Any], rec: Record) -> Either:  #316 (line in Coconut source)
    if len(tps) == len(rec):  #317 (line in Coconut source)
        return _coconut_tail_call_of(_parse_fields)(tps, rec)  #317 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #318 (line in Coconut source)
            f"cannot unpack {len(rec)} fields into {name} (which has {len(tps)}): {list(rec)!r}")  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_exactly)  #316 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def _parse_fields(tps: T.List[T.Any], rec: Record) -> Either:  #324 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(  #325 (line in Coconut source)
        (_in(f"field {i}", parseField(tp, s))  #326 (line in Coconut source)
        for i, (tp, s) in enumerate(zip(tps, rec), 1)))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_fields)  #324 (line in Coconut source)


if TYPE_CHECKING:  #331 (line in Coconut source)
    @_coconut_tco  #331 (line in Coconut source)
    def toNamedRecord(x: T.Any) -> NamedRecord:  #331 (line in Coconut source)
        """
    toNamedRecord :: ToNamedRecord a => a -> NamedRecord
    """  #331 (line in Coconut source)

        _coconut_case_x_12 = x  #336 (line in Coconut source)
        if (defines)(_coconut_case_x_12, "__toNamedRecord__"):  #336 (line in Coconut source)
            return method(_coconut_case_x_12, "__toNamedRecord__")()  #336 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #337 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #338 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #337 (line in Coconut source)
            return {toField(key): toField(val) for key, val in _coconut_case_x_13.items()}  #338 (line in Coconut source)
        _coconut_case_x_14 = _coconut_sentinel  #340 (line in Coconut source)
        if (hasattr)(_coconut_case_x_14, "_fields"):  #340 (line in Coconut source)
            return genericToNamedRecord(defaultOptions, _coconut_case_x_14)  #340 (line in Coconut source)
        _coconut_case_x_15 = _coconut_sentinel  #341 (line in Coconut source)
        raise TypeError(f"no ToNamedRecord instance for {type(_coconut_case_x_15).__name__}")  #342 (line in Coconut source)


else:  #331 (line in Coconut source)
    @_coconut_tco  #331 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'NamedRecord'})  #331 (line in Coconut source)
    def toNamedRecord(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #331 (line in Coconut source)
        """
    toNamedRecord :: ToNamedRecord a => a -> NamedRecord
    """  #331 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #331 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #331 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #331 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #331 (line in Coconut source)
        if not _coconut_match_check_4:  #336 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #336 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #336 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_56  #336 (line in Coconut source)
                if not _coconut_match_kwargs:  #336 (line in Coconut source)
                    _coconut_match_check_4 = True  #336 (line in Coconut source)
            if _coconut_match_check_4:  #336 (line in Coconut source)
                x = _coconut_match_set_name_x  #336 (line in Coconut source)
                if (defines)(x, "__toNamedRecord__"):  #336 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toNamedRecord__"))()  #336 (line in Coconut source)
                else:  #336 (line in Coconut source)
                    _coconut_match_check_4 = False  #336 (line in Coconut source)

        if not _coconut_match_check_4:  #337 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #337 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #337 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #337 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_57, _abc.Mapping):  #337 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57  #337 (line in Coconut source)
                    if not _coconut_match_kwargs:  #337 (line in Coconut source)
                        _coconut_match_check_4 = True  #337 (line in Coconut source)
            if _coconut_match_check_4:  #337 (line in Coconut source)
                x = _coconut_match_set_name_x  #337 (line in Coconut source)

                return {toField(key): toField(val) for key, val in x.items()}  #338 (line in Coconut source)

        if not _coconut_match_check_4:  #340 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #340 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #340 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_58  #340 (line in Coconut source)
                if not _coconut_match_kwargs:  #340 (line in Coconut source)
                    _coconut_match_check_4 = True  #340 (line in Coconut source)
            if _coconut_match_check_4:  #340 (line in Coconut source)
                x = _coconut_match_set_name_x  #340 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #340 (line in Coconut source)

                    return _coconut_tail_call_of(genericToNamedRecord)(defaultOptions, x)  #340 (line in Coconut source)
                else:  #340 (line in Coconut source)
                    _coconut_match_check_4 = False  #340 (line in Coconut source)

        if not _coconut_match_check_4:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #341 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #341 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_59  #341 (line in Coconut source)
                if not _coconut_match_kwargs:  #341 (line in Coconut source)
                    _coconut_match_check_4 = True  #341 (line in Coconut source)
            if _coconut_match_check_4:  #341 (line in Coconut source)
                x = _coconut_match_set_name_x  #341 (line in Coconut source)

                raise TypeError(f"no ToNamedRecord instance for {type(x).__name__}")  #342 (line in Coconut source)



        if _coconut_match_check_4 is False:  #331 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toNamedRecord', _coconut_match_args, _coconut_match_kwargs)  #331 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #345 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def parseNamedRecord(tp: TypeForm[_coconut_typevar_A_3], rec: NamedRecord) -> Either[str, _coconut_typevar_A_3]:  #345 (line in Coconut source)
    """
    parseNamedRecord :: FromNamedRecord a => NamedRecord -> Parser a
    """  #348 (line in Coconut source)
    _coconut_where_origin_2, _coconut_where_args_2 = type_parts(tp)  #350 (line in Coconut source)


    return _coconut_tail_call_of(_parse_named)(_coconut_where_origin_2, _coconut_where_args_2, rec)  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseNamedRecord)  #345 (line in Coconut source)


if TYPE_CHECKING:  #353 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    def _parse_named(origin: T.Any, args: T.Tuple[T.Any, ...], rec: NamedRecord) -> Either[str, T.Any]:  #353 (line in Coconut source)

        _coconut_case_origin_13 = origin  #359 (line in Coconut source)
        if (defines)(_coconut_case_origin_13, "__parseNamedRecord__"):  #362 (line in Coconut source)
            return method(_coconut_case_origin_13, "__parseNamedRecord__")(rec, *args)  #363 (line in Coconut source)
        _coconut_case_origin_14 = _coconut_sentinel  #364 (line in Coconut source)
        if _coconut_case_origin_14 is T.Any or _coconut_case_origin_14 is object:  #364 (line in Coconut source)
            return Right(dict(rec))  #364 (line in Coconut source)
        _coconut_case_origin_15 = _coconut_sentinel  #365 (line in Coconut source)
        if _coconut_case_origin_15 in (dict, _abc.Mapping):  #365 (line in Coconut source)
            return ((fmap)(lambda vals: dict(zip(rec, vals)),  #370 (line in Coconut source)
                _collect(  #366 (line in Coconut source)
                    (_in(f'field "{name}"', parseField(_arg(args[1:]), s))  #367 (line in Coconut source)
                    for name, s in rec.items()))))  #368 (line in Coconut source)
        _coconut_case_origin_16 = _coconut_sentinel  #372 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_16, "_fields"):  #372 (line in Coconut source)
            return genericParseNamedRecord(  #372 (line in Coconut source)
                defaultOptions, _coconut_case_origin_16[args] if args else _coconut_case_origin_16, rec)  #373 (line in Coconut source)
        _coconut_case_origin_17 = _coconut_sentinel  #375 (line in Coconut source)
        raise TypeError(f"no FromNamedRecord instance for {_type_name(_coconut_case_origin_17)}")  #376 (line in Coconut source)


else:  #353 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    @_coconut_match_params('0 origin, args, rec', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "rec": 'NamedRecord', "return": 'Either[str, T.Any]'})  #353 (line in Coconut source)
    def _parse_named(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #353 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #353 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #353 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #353 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #353 (line in Coconut source)
        if not _coconut_match_check_5:  #359 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #359 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #359 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #359 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #359 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #359 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_60  #359 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_61  #359 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_62  #359 (line in Coconut source)
                if not _coconut_match_kwargs:  #359 (line in Coconut source)
                    _coconut_match_check_5 = True  #359 (line in Coconut source)
            if _coconut_match_check_5:  #359 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #359 (line in Coconut source)
                args = _coconut_match_set_name_args  #359 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #359 (line in Coconut source)
                if (defines)(origin, "__parseNamedRecord__"):  #362 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__parseNamedRecord__"))(rec, *args)  #363 (line in Coconut source)
                else:  #362 (line in Coconut source)
                    _coconut_match_check_5 = False  #359 (line in Coconut source)

        if not _coconut_match_check_5:  #364 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #364 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #364 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #364 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #364 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_63  #364 (line in Coconut source)
                if not _coconut_match_kwargs:  #364 (line in Coconut source)
                    _coconut_match_check_5 = True  #364 (line in Coconut source)
            if _coconut_match_check_5:  #364 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #364 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #364 (line in Coconut source)
                if origin is T.Any or origin is object:  #364 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(dict(rec))  #364 (line in Coconut source)
                else:  #364 (line in Coconut source)
                    _coconut_match_check_5 = False  #364 (line in Coconut source)

        if not _coconut_match_check_5:  #365 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #365 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #365 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #365 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #365 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #365 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_64  #365 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_65  #365 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_66  #365 (line in Coconut source)
                if not _coconut_match_kwargs:  #365 (line in Coconut source)
                    _coconut_match_check_5 = True  #365 (line in Coconut source)
            if _coconut_match_check_5:  #365 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #365 (line in Coconut source)
                args = _coconut_match_set_name_args  #365 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #365 (line in Coconut source)
                if origin in (dict, _abc.Mapping):  #365 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda vals: dict(zip(rec, vals)),  #370 (line in Coconut source)
                        _collect(  #366 (line in Coconut source)
                            (_in(f'field "{name}"', parseField(_arg(args[1:]), s))  #367 (line in Coconut source)
                            for name, s in rec.items())))  #368 (line in Coconut source)
                else:  #365 (line in Coconut source)
                    _coconut_match_check_5 = False  #365 (line in Coconut source)

        if not _coconut_match_check_5:  #372 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #372 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("rec" in _coconut_match_kwargs)):  #372 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #372 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #372 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("rec")  #372 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_67  #372 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_68  #372 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_temp_69  #372 (line in Coconut source)
                if not _coconut_match_kwargs:  #372 (line in Coconut source)
                    _coconut_match_check_5 = True  #372 (line in Coconut source)
            if _coconut_match_check_5:  #372 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #372 (line in Coconut source)
                args = _coconut_match_set_name_args  #372 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #372 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #372 (line in Coconut source)

                    return _coconut_tail_call_of(genericParseNamedRecord)(  #372 (line in Coconut source)
                        defaultOptions, origin[args] if args else origin, rec)  #373 (line in Coconut source)
                else:  #372 (line in Coconut source)
                    _coconut_match_check_5 = False  #372 (line in Coconut source)

        if not _coconut_match_check_5:  #375 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #375 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #375 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #375 (line in Coconut source)
                if not _coconut_match_kwargs:  #375 (line in Coconut source)
                    _coconut_match_check_5 = True  #375 (line in Coconut source)
            if _coconut_match_check_5:  #375 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #375 (line in Coconut source)

                raise TypeError(f"no FromNamedRecord instance for {_type_name(origin)}")  #376 (line in Coconut source)



        if _coconut_match_check_5 is False:  #353 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parse_named', _coconut_match_args, _coconut_match_kwargs)  #353 (line in Coconut source)




if TYPE_CHECKING:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    def headerOrder(x: T.Any) -> T.List[str]:  #379 (line in Coconut source)
        """
    headerOrder :: DefaultOrdered a => a -> Header
    -- the names of a data type's columns, given the type or a value
    """  #379 (line in Coconut source)

        _coconut_case_x_16 = x  #385 (line in Coconut source)
        if (defines)(_coconut_case_x_16, "__headerOrder__"):  #385 (line in Coconut source)
            return list(method(_coconut_case_x_16, "__headerOrder__")())  #385 (line in Coconut source)
        _coconut_case_x_17 = _coconut_sentinel  #386 (line in Coconut source)
        if (hasattr)(_coconut_case_x_17, "_fields"):  #386 (line in Coconut source)
            return genericHeaderOrder(defaultOptions, _coconut_case_x_17)  #386 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #387 (line in Coconut source)
        raise TypeError(f"no DefaultOrdered instance for {_type_name(_coconut_case_x_18)}")  #388 (line in Coconut source)


else:  #379 (line in Coconut source)
    @_coconut_tco  #379 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.List[str]'})  #379 (line in Coconut source)
    def headerOrder(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #379 (line in Coconut source)
        """
    headerOrder :: DefaultOrdered a => a -> Header
    -- the names of a data type's columns, given the type or a value
    """  #379 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #379 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #379 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #379 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #379 (line in Coconut source)
        if not _coconut_match_check_6:  #385 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #385 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #385 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #385 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_70  #385 (line in Coconut source)
                if not _coconut_match_kwargs:  #385 (line in Coconut source)
                    _coconut_match_check_6 = True  #385 (line in Coconut source)
            if _coconut_match_check_6:  #385 (line in Coconut source)
                x = _coconut_match_set_name_x  #385 (line in Coconut source)
                if (defines)(x, "__headerOrder__"):  #385 (line in Coconut source)

                    return list(method(x, "__headerOrder__")())  #385 (line in Coconut source)
                else:  #385 (line in Coconut source)
                    _coconut_match_check_6 = False  #385 (line in Coconut source)

        if not _coconut_match_check_6:  #386 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #386 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #386 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #386 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_71  #386 (line in Coconut source)
                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                    _coconut_match_check_6 = True  #386 (line in Coconut source)
            if _coconut_match_check_6:  #386 (line in Coconut source)
                x = _coconut_match_set_name_x  #386 (line in Coconut source)
                if (hasattr)(x, "_fields"):  #386 (line in Coconut source)

                    return _coconut_tail_call_of(genericHeaderOrder)(defaultOptions, x)  #386 (line in Coconut source)
                else:  #386 (line in Coconut source)
                    _coconut_match_check_6 = False  #386 (line in Coconut source)

        if not _coconut_match_check_6:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #387 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #387 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_72  #387 (line in Coconut source)
                if not _coconut_match_kwargs:  #387 (line in Coconut source)
                    _coconut_match_check_6 = True  #387 (line in Coconut source)
            if _coconut_match_check_6:  #387 (line in Coconut source)
                x = _coconut_match_set_name_x  #387 (line in Coconut source)

                raise TypeError(f"no DefaultOrdered instance for {_type_name(x)}")  #388 (line in Coconut source)



        if _coconut_match_check_6 is False:  #379 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def headerOrder', _coconut_match_args, _coconut_match_kwargs)  #379 (line in Coconut source)




def genericToRecord(_: Options, x: T.Any) -> T.List[str]:  #391 (line in Coconut source)
    """
    genericToRecord :: (Generic a, GToRecord (Rep a) Field) => Options -> a -> Record
    """  #394 (line in Coconut source)
    return [toField(field) for field in x]  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToRecord)  #391 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #401 (line in Coconut source)
def genericParseRecord(_: Options, tp: TypeForm[_coconut_typevar_A_4], rec: Record) -> Either[str, _coconut_typevar_A_4]:  #398 (line in Coconut source)
    """
    genericParseRecord :: (Generic a, GFromRecord (Rep a)) => Options -> Record -> Parser a
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(parseRecord)(tp, rec)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseRecord)  #398 (line in Coconut source)


def genericToNamedRecord(opts: Options, x: T.Any) -> NamedRecord:  #405 (line in Coconut source)
    """
    genericToNamedRecord :: (Generic a, GToRecord (Rep a) (Name, Field)) => Options -> a -> NamedRecord
    """  #408 (line in Coconut source)
    return {opts.fieldLabelModifier(name): toField(getattr(x, name)) for name in x._fields}  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericToNamedRecord)  #405 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #412 (line in Coconut source)

@_coconut_tco  #420 (line in Coconut source)
def genericParseNamedRecord(  #412 (line in Coconut source)
    opts: Options,  #413 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_5],  #414 (line in Coconut source)
    rec: NamedRecord  #415 (line in Coconut source)
    ) -> Either[str, _coconut_typevar_A_5]:  #416 (line in Coconut source)
    """
    genericParseNamedRecord :: (Generic a, GFromNamedRecord (Rep a)) => Options -> NamedRecord -> Parser a
    -- (a field that isn't there gets its default, if it has one)
    """  #420 (line in Coconut source)
    _coconut_where_origin_3, _coconut_where_args_3 = type_parts(tp)  #427 (line in Coconut source)
    _coconut_where_labels_0 = [  #428 (line in Coconut source)
        (name, opts.fieldLabelModifier(name), tp2)  #429 (line in Coconut source)
        for name, tp2 in field_types(_coconut_where_origin_3, _coconut_where_args_3).items()]  #430 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(lambda fields: _coconut_where_origin_3(*fields), _collect(  #421 (line in Coconut source)
        (Right(_coconut_where_origin_3._field_defaults[name])  #422 (line in Coconut source)
        if label not in rec and name in _coconut_where_origin_3._field_defaults  #423 (line in Coconut source)
        else field(rec, label, tp2)  #424 (line in Coconut source)
        for name, label, tp2 in _coconut_where_labels_0)))  #425 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericParseNamedRecord)  #412 (line in Coconut source)


def genericHeaderOrder(opts: Options, x: T.Any) -> T.List[str]:  #434 (line in Coconut source)
    """
    genericHeaderOrder :: (Generic a, GToNamedRecordHeader (Rep a)) => Options -> a -> Header
    """  #437 (line in Coconut source)
    return [opts.fieldLabelModifier(name) for name in x._fields]  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genericHeaderOrder)  #434 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #444 (line in Coconut source)
class _Deriver(T.Protocol):  #441 (line in Coconut source)
    """A decorator that returns the type it's given."""  #442 (line in Coconut source)

    def __call__(self, tp: _coconut_typevar_A_6, /) -> _coconut_typevar_A_6:  #444 (line in Coconut source)
        ...  #444 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #444 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #444 (line in Coconut source)

def deriveCSV(opts: Options) -> _Deriver:  #447 (line in Coconut source)
    """
    A decorator for a data type that names its columns as opts say, like
        instance ToNamedRecord a where toNamedRecord = genericToNamedRecord opts
        instance FromNamedRecord a where parseNamedRecord = genericParseNamedRecord opts
        instance DefaultOrdered a where headerOrder = genericHeaderOrder opts
    """  #453 (line in Coconut source)
    return _coconut_partial(_derive_csv, opts)  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveCSV)  #447 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #457 (line in Coconut source)

def _derive_csv(opts: Options, tp: _coconut_typevar_A_7) -> _coconut_typevar_A_7:  #457 (line in Coconut source)
    @instance(tp)  #458 (line in Coconut source)
    class _Derived():  #459 (line in Coconut source)
        @_coconut_tco  #460 (line in Coconut source)
        def __toNamedRecord__(self) -> NamedRecord:  #460 (line in Coconut source)
            return _coconut_tail_call_of(genericToNamedRecord)(opts, self)  #460 (line in Coconut source)


        @classmethod  #462 (line in Coconut source)
        @_coconut_tco  #463 (line in Coconut source)
        def __parseNamedRecord__(cls, rec: NamedRecord, *args: T.Any) -> Either:  #463 (line in Coconut source)
            return _coconut_tail_call_of(genericParseNamedRecord)(opts, T.cast(T.Any, cls)[args] if args else cls, rec)  #464 (line in Coconut source)


        @classmethod  #466 (line in Coconut source)
        @_coconut_tco  #467 (line in Coconut source)
        def __headerOrder__(cls) -> T.List[str]:  #467 (line in Coconut source)
            return _coconut_tail_call_of(genericHeaderOrder)(opts, cls)  #467 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"NamedRecord": lambda: NamedRecord, "T": lambda: T, "Either": lambda: Either, "str": lambda: str})  #467 (line in Coconut source)

    return tp  #469 (line in Coconut source)


# Taking records apart, and building them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_derive_csv)  #457 (line in Coconut source)


@_coconut_tco  #475 (line in Coconut source)
def index(rec: Record, i: int, tp: T.Any=str) -> Either[str, T.Any]:  #475 (line in Coconut source)
    """
    (.!) :: FromField a => Record -> Int -> Parser a
    -- the field at i, as a tp
    """  #479 (line in Coconut source)
    if 0 <= i < len(rec):  #482 (line in Coconut source)
        return _coconut_tail_call_of(_in)(f"field {i + 1}", parseField(tp, rec[i]))  #481 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"invalid field index {i}")  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #475 (line in Coconut source)


unsafeIndex = index  #487 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def field(rec: NamedRecord, name: str, tp: T.Any=str) -> Either[str, T.Any]:  #490 (line in Coconut source)
    """
    (.:) :: FromField a => NamedRecord -> ByteString -> Parser a
    -- the field with a name, as a tp
    """  #494 (line in Coconut source)
    if name in rec:  #497 (line in Coconut source)
        return _coconut_tail_call_of(_in)(f'field "{name}"', parseField(tp, rec[name]))  #496 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f'no field named "{name}"')  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #490 (line in Coconut source)


lookup = field  #502 (line in Coconut source)


def record(fields: _coconut.typing.Iterable[str]) -> T.List[str]:  #505 (line in Coconut source)
    """
    record :: [ByteString] -> Record
    """  #508 (line in Coconut source)
    return list(fields)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #505 (line in Coconut source)


def namedField(name: str, x: T.Any) -> (_coconut.typing.Tuple[str, str]):  #512 (line in Coconut source)
    """
    (.=) :: ToField a => ByteString -> a -> (ByteString, ByteString)
    """  #515 (line in Coconut source)
    return (name, toField(x))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedField)  #512 (line in Coconut source)


def namedRecord(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]) -> NamedRecord:  #519 (line in Coconut source)
    """
    namedRecord :: [(ByteString, ByteString)] -> NamedRecord
    """  #522 (line in Coconut source)
    return dict(pairs)  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namedRecord)  #519 (line in Coconut source)


def header(names: _coconut.typing.Iterable[str]) -> T.List[str]:  #526 (line in Coconut source)
    """
    header :: [ByteString] -> Header
    """  #529 (line in Coconut source)
    return list(names)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #526 (line in Coconut source)


def runParser(p: Either[str, T.Any]) -> Either[str, T.Any]:  #533 (line in Coconut source)
    """
    runParser :: Parser a -> Either String a
    -- (parsers are just Eithers here)
    """  #537 (line in Coconut source)
    return p  #538 (line in Coconut source)


# Decoding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #533 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def _text(s: _coconut.typing.Union[str, bytes]) -> str:  #544 (line in Coconut source)
    if (isinstance)(s, str):  #545 (line in Coconut source)
        return s  #545 (line in Coconut source)
    return _coconut_tail_call_of(bytes(s).decode)("utf-8-sig", errors="surrogateescape")  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #544 (line in Coconut source)


def _records(opts: DecodeOptions, lines: _coconut.typing.Iterable[str]) -> _coconut.typing.Iterable[Either[str, T.List[str]]]:  #548 (line in Coconut source)
    """The records in some lines, skipping blank ones, and ending with a Left if they're malformed."""  #549 (line in Coconut source)
    try:  #550 (line in Coconut source)
        yield from (  #551 (line in Coconut source)
            Right(rec)  #552 (line in Coconut source)
            for rec in _csv.reader(lines, delimiter=opts.decDelimiter, strict=True)  #553 (line in Coconut source)
            if rec)  #554 (line in Coconut source)
    except _csv.Error as err:  #556 (line in Coconut source)
        yield Left(f"parse error: {err}")  #557 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_records)  #548 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def _all_records(  #560 (line in Coconut source)
    opts: DecodeOptions,  #561 (line in Coconut source)
    s: _coconut.typing.Union[str, bytes]  #562 (line in Coconut source)
    ) -> Either[str, T.List[T.List[str]]]:  #563 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(_records(opts, _io.StringIO(_text(s), newline="")))  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_records)  #560 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def _converted(parser: _coconut.typing.Callable[[T.Any], Either], i: int, rec: T.Any) -> Either:  #567 (line in Coconut source)
    return _coconut_tail_call_of(_in)(  #567 (line in Coconut source)
        f"conversion error in record {i}", parser(rec))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #567 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #572 (line in Coconut source)

@_coconut_tco  #580 (line in Coconut source)
def decode(  #572 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_8],  #573 (line in Coconut source)
    hasHeader: HeaderOption,  #574 (line in Coconut source)
    s: _coconut.typing.Union[str, bytes]  #575 (line in Coconut source)
    ) -> Either[str, T.List[_coconut_typevar_A_8]]:  #576 (line in Coconut source)
    """
    decode :: FromRecord a => HasHeader -> ByteString -> Either String (Vector a)
    -- s as a list of tps, skipping its header if it has one
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(decodeWith)(defaultDecodeOptions, tp, hasHeader, s)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decode)  #572 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #584 (line in Coconut source)

@_coconut_tco  #592 (line in Coconut source)
def decodeWith(  #584 (line in Coconut source)
    opts: DecodeOptions,  #585 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_9],  #586 (line in Coconut source)
    hasHeader: HeaderOption,  #587 (line in Coconut source)
    s: _coconut.typing.Union[str, bytes]  #588 (line in Coconut source)
    ) -> Either[str, T.List[_coconut_typevar_A_9]]:  #589 (line in Coconut source)
    """
    decodeWith :: FromRecord a => DecodeOptions -> HasHeader -> ByteString -> Either String (Vector a)
    """  #592 (line in Coconut source)
    return _coconut_tail_call_of(decodeWithP)(_coconut_partial(parseRecord, tp), opts, hasHeader, s)  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWith)  #584 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def decodeWithP(  #596 (line in Coconut source)
    parser: _coconut.typing.Callable[[T.List[str]], Either[str, T.Any]],  #597 (line in Coconut source)
    opts: DecodeOptions,  #598 (line in Coconut source)
    hasHeader: HeaderOption,  #599 (line in Coconut source)
    s: _coconut.typing.Union[str, bytes]  #600 (line in Coconut source)
    ) -> Either[str, T.List[T.Any]]:  #601 (line in Coconut source)
    """
    decodeWithP :: (Record -> Parser a) -> DecodeOptions -> HasHeader -> ByteString -> Either String (Vector a)
    """  #604 (line in Coconut source)
    _coconut_where_skipped_0 = 0 if (isinstance)(hasHeader, NoHeader) else 1  #608 (line in Coconut source)


    return _coconut_tail_call_of((bind))(_all_records(opts, s),  #605 (line in Coconut source)
        (lambda recs: _collect(starmap(_coconut_partial(_converted, parser), enumerate(recs[_coconut_where_skipped_0:], 1)))))  #606 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeWithP)  #596 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #611 (line in Coconut source)

@_coconut_tco  #618 (line in Coconut source)
def decodeByName(  #611 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_10],  #612 (line in Coconut source)
    s: _coconut.typing.Union[str, bytes]  #613 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[T.List[str], T.List[_coconut_typevar_A_10]])]:  #614 (line in Coconut source)
    """
    decodeByName :: FromNamedRecord a => ByteString -> Either String (Header, Vector a)
    -- s as its header and a list of tps
    """  #618 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWith)(defaultDecodeOptions, tp, s)  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByName)  #611 (line in Coconut source)


@_coconut_tco  #622 (line in Coconut source)
def decodeByNameWith(  #622 (line in Coconut source)
    opts: DecodeOptions,  #623 (line in Coconut source)
    tp: T.Any,  #624 (line in Coconut source)
    s: _coconut.typing.Union[str, bytes]  #625 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[T.List[str], T.List[T.Any]])]:  #626 (line in Coconut source)
    """
    decodeByNameWith :: FromNamedRecord a => DecodeOptions -> ByteString -> Either String (Header, Vector a)
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(decodeByNameWithP)(_coconut_partial(parseNamedRecord, tp), opts, s)  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWith)  #622 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def decodeByNameWithP(  #633 (line in Coconut source)
    parser: _coconut.typing.Callable[[NamedRecord], Either[str, T.Any]],  #634 (line in Coconut source)
    opts: DecodeOptions,  #635 (line in Coconut source)
    s: _coconut.typing.Union[str, bytes]  #636 (line in Coconut source)
    ) -> Either[str, (_coconut.typing.Tuple[T.List[str], T.List[T.Any]])]:  #637 (line in Coconut source)
    """
    decodeByNameWithP :: (NamedRecord -> Parser a) -> DecodeOptions -> ByteString -> Either String (Header, Vector a)
    """  #640 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_all_records(opts, s), _coconut_partial(_with_header, parser))  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeByNameWithP)  #633 (line in Coconut source)


if TYPE_CHECKING:  #644 (line in Coconut source)
    @_coconut_tco  #644 (line in Coconut source)
    def _with_header(parser: _coconut.typing.Callable[[NamedRecord], Either], recs: T.List[T.List[str]]) -> Either:  #644 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((recs,)))  #646 (line in Coconut source)
        if _coconut.isinstance(recs, _coconut.abc.Sequence) and _coconut.len(recs) == 0:  #646 (line in Coconut source)
            return Left("parse error: there is no header")  #646 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((recs,)))  #647 (line in Coconut source)
        if _coconut.isinstance(recs, _coconut.abc.Sequence) and _coconut.len(recs) >= 1:  #647 (line in Coconut source)
            names = recs[0]  # pyright: ignore[reportGeneralTypeIssues]  #647 (line in Coconut source)
            _coconut_case_recs_0 = _coconut.list(recs)[1:]  #654 (line in Coconut source)
            return ((fmap)(lambda rows: (names, rows),  #654 (line in Coconut source)
                _collect(  #648 (line in Coconut source)
                    starmap(  #649 (line in Coconut source)
                        _coconut_partial(_converted, parser),  #650 (line in Coconut source)
                        enumerate(map(lambda rec: dict(zip(names, rec)), _coconut_case_recs_0), 1)))))  #651 (line in Coconut source)


        # Encoding:


        raise _coconut.NotImplementedError  #644 (line in Coconut source)
else:  #644 (line in Coconut source)
    @_coconut_tco  #644 (line in Coconut source)
    @_coconut_match_params('2 parser, recs', {"parser": '_coconut.typing.Callable[[NamedRecord], Either]', "recs": 'T.List[T.List[str]]', "return": 'Either'})  #644 (line in Coconut source)
    def _with_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #644 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #644 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #644 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #644 (line in Coconut source)
        if not _coconut_match_check_7:  #646 (line in Coconut source)
            if _coconut_match_args_len == 2:  #646 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[1]  #646 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_73) == 0):  #646 (line in Coconut source)
                    if not _coconut_match_kwargs:  #646 (line in Coconut source)
                        _coconut_match_check_7 = True  #646 (line in Coconut source)
            if _coconut_match_check_7:  #646 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types)):  #646 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #646 (line in Coconut source)

                return _coconut_tail_call_of(Left)("parse error: there is no header")  #646 (line in Coconut source)

        if not _coconut_match_check_7:  #647 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("parser" not in _coconut_match_kwargs):  #647 (line in Coconut source)
                _coconut_match_set_name_parser = _coconut_match_args[0]  #647 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1]  #647 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_74) >= 1):  #647 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_74[0]  #647 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut.list(_coconut_match_temp_74)[1:]  #647 (line in Coconut source)
                    _coconut_match_set_name_recs = _coconut_match_temp_75  #647 (line in Coconut source)
                    if not _coconut_match_kwargs:  #647 (line in Coconut source)
                        _coconut_match_check_7 = True  #647 (line in Coconut source)
            if _coconut_match_check_7:  #647 (line in Coconut source)
                parser = _coconut_match_set_name_parser  #647 (line in Coconut source)
                names = _coconut_match_set_name_names  #647 (line in Coconut source)
                recs = _coconut_match_set_name_recs  #647 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #647 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(parser, [names] + recs)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #647 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(lambda rows: (names, rows),  #654 (line in Coconut source)
                    _collect(  #648 (line in Coconut source)
                        starmap(  #649 (line in Coconut source)
                            _coconut_partial(_converted, parser),  #650 (line in Coconut source)
                            enumerate(map(lambda rec: dict(zip(names, rec)), recs), 1))))  #651 (line in Coconut source)






        if _coconut_match_check_7 is False:  #644 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_header', _coconut_match_args, _coconut_match_kwargs)  #644 (line in Coconut source)




def _quoted(opts: EncodeOptions, s: str) -> str:  #661 (line in Coconut source)
    return ('"' + s.replace('"', '""') + '"'  #662 (line in Coconut source)
        if (isinstance)(opts.encQuoting, QuoteAll) or  #663 (line in Coconut source)
        (isinstance)(opts.encQuoting, QuoteMinimal) and any(  #664 (line in Coconut source)
            (c in s for c in ('"', "\n", "\r", opts.encDelimiter)))  #665 (line in Coconut source)
        else s)  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #661 (line in Coconut source)


def _line(opts: EncodeOptions, rec: Record) -> str:  #671 (line in Coconut source)
    return (  #672 (line in Coconut source)
        # (a blank line wouldn't be a record)
        '""' if list(rec) == ["",] and not (isinstance)(opts.encQuoting, QuoteNone)  #674 (line in Coconut source)
        else opts.encDelimiter.join((_quoted(opts, s) for s in rec))  #675 (line in Coconut source)
        ) + ("\r\n" if opts.encUseCrLf else "\n")  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_line)  #671 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def encode(rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #679 (line in Coconut source)
    """
    encode :: ToRecord a => [a] -> ByteString
    """  #682 (line in Coconut source)
    return _coconut_tail_call_of(encodeWith)(defaultEncodeOptions, rows)  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encode)  #679 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def encodeWith(opts: EncodeOptions, rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #686 (line in Coconut source)
    """
    encodeWith :: ToRecord a => EncodeOptions -> [a] -> ByteString
    """  #689 (line in Coconut source)
    return _coconut_tail_call_of("".join((_line(opts, toRecord(row)) for row in rows)).encode)(errors="surrogateescape")  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeWith)  #686 (line in Coconut source)


@_coconut_tco  #693 (line in Coconut source)
def encodeByName(names: Header, rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #693 (line in Coconut source)
    """
    encodeByName :: ToNamedRecord a => Header -> [a] -> ByteString
    -- the columns of rows that names lists, in that order
    """  #697 (line in Coconut source)
    return _coconut_tail_call_of(encodeByNameWith)(defaultEncodeOptions, names, rows)  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByName)  #693 (line in Coconut source)


@_coconut_tco  #701 (line in Coconut source)
def encodeByNameWith(opts: EncodeOptions, names: Header, rows: _coconut.typing.Iterable[T.Any]) -> bytes:  #701 (line in Coconut source)
    """
    encodeByNameWith :: ToNamedRecord a => EncodeOptions -> Header -> [a] -> ByteString
    """  #704 (line in Coconut source)
    _coconut_where_first_0 = [_line(opts, names),] if opts.encIncludeHeader else []  #708 (line in Coconut source)


    return _coconut_tail_call_of("".join(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: _coconut_where_first_0),  #705 (line in Coconut source)
        lambda: (_line(opts, _in_order(names, toNamedRecord(row))) for row in rows))))  #706 (line in Coconut source)
        ).encode)(errors="surrogateescape")  #707 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeByNameWith)  #701 (line in Coconut source)


def _in_order(names: Header, rec: NamedRecord) -> T.List[str]:  #711 (line in Coconut source)
    missing = [name for name in names if name not in rec]  #712 (line in Coconut source)
    if missing:  #713 (line in Coconut source)
        raise KeyError(  #714 (line in Coconut source)
            f"the header has fields that the record {dict(rec)!r} doesn't: {missing!r}")  #715 (line in Coconut source)
    return [rec[name] for name in names]  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_order)  #711 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def encodeDefaultOrderedByName(rows: _coconut.typing.Iterable[T.Any], tp: T.Any=None) -> bytes:  #720 (line in Coconut source)
    """
    encodeDefaultOrderedByName :: (DefaultOrdered a, ToNamedRecord a) => [a] -> ByteString
    -- encodeByName, with the header from the type of the rows (without any
    --  rows, there's only a header if tp says what their type is)
    """  #725 (line in Coconut source)
    return _coconut_tail_call_of(encodeDefaultOrderedByNameWith)(defaultEncodeOptions, rows, tp)  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByName)  #720 (line in Coconut source)


@_coconut_tco  #729 (line in Coconut source)
def encodeDefaultOrderedByNameWith(  #729 (line in Coconut source)
    opts: EncodeOptions,  #730 (line in Coconut source)
    rows: _coconut.typing.Iterable[T.Any],  #731 (line in Coconut source)
    tp: T.Any=None  #732 (line in Coconut source)
    ) -> bytes:  #733 (line in Coconut source)
    """
    encodeDefaultOrderedByNameWith :: (DefaultOrdered a, ToNamedRecord a) => EncodeOptions -> [a] -> ByteString
    """  #736 (line in Coconut source)
    _coconut_where_items_1 = list(rows)  #744 (line in Coconut source)


    if _coconut_where_items_1 or tp is not None:  #741 (line in Coconut source)
        return _coconut_tail_call_of(encodeByNameWith)(  #738 (line in Coconut source)
                opts, headerOrder(type_parts(tp)[0] if tp is not None else _coconut_where_items_1[0]), _coconut_where_items_1)  #739 (line in Coconut source)
    return b""  #742 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeDefaultOrderedByNameWith)  #729 (line in Coconut source)


__all__ = [  #747 (line in Coconut source)
    "field",  #748 (line in Coconut source)
    "namedField",  #749 (line in Coconut source)
    "HeaderOption",  #750 (line in Coconut source)
    "Quoting",  #751 (line in Coconut source)
    "DecodeOptions",  #752 (line in Coconut source)
    "EncodeOptions",  #753 (line in Coconut source)
    "Options",  #754 (line in Coconut source)
    "defaultDecodeOptions",  #755 (line in Coconut source)
    "defaultEncodeOptions",  #756 (line in Coconut source)
    "defaultOptions",  #757 (line in Coconut source)
    "Only",  #758 (line in Coconut source)
    "fromOnly",  #759 (line in Coconut source)
    "toField",  #760 (line in Coconut source)
    "parseField",  #761 (line in Coconut source)
    "toRecord",  #762 (line in Coconut source)
    "parseRecord",  #763 (line in Coconut source)
    "toNamedRecord",  #764 (line in Coconut source)
    "parseNamedRecord",  #765 (line in Coconut source)
    "headerOrder",  #766 (line in Coconut source)
    "genericToRecord",  #767 (line in Coconut source)
    "genericParseRecord",  #768 (line in Coconut source)
    "genericToNamedRecord",  #769 (line in Coconut source)
    "genericParseNamedRecord",  #770 (line in Coconut source)
    "genericHeaderOrder",  #771 (line in Coconut source)
    "deriveCSV",  #772 (line in Coconut source)
    "index",  #773 (line in Coconut source)
    "unsafeIndex",  #774 (line in Coconut source)
    "lookup",  #775 (line in Coconut source)
    "record",  #776 (line in Coconut source)
    "namedRecord",  #777 (line in Coconut source)
    "header",  #778 (line in Coconut source)
    "runParser",  #779 (line in Coconut source)
    "decode",  #780 (line in Coconut source)
    "decodeWith",  #781 (line in Coconut source)
    "decodeWithP",  #782 (line in Coconut source)
    "decodeByName",  #783 (line in Coconut source)
    "decodeByNameWith",  #784 (line in Coconut source)
    "decodeByNameWithP",  #785 (line in Coconut source)
    "encode",  #786 (line in Coconut source)
    "encodeWith",  #787 (line in Coconut source)
    "encodeByName",  #788 (line in Coconut source)
    "encodeByNameWith",  #789 (line in Coconut source)
    "encodeDefaultOrderedByName",  #790 (line in Coconut source)
    "encodeDefaultOrderedByNameWith"]  #791 (line in Coconut source)
