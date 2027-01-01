#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x380a2b1a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/SafeCopy/SafeCopy.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SafeCopy.SafeCopy: what Data.SafeCopy is made of.

How a type is written is a _Body, which `_body` finds: what it's made from,
and how to read one. The versions of a type are a chain of Kinds, and
`_reader` looks along it for the one that wrote some bytes, and migrates from
there. That's all as in Haskell, except that a Kind holds the functions that
migrate, rather than instances of Migrate.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import collections.abc as _abc  #11 (line in Coconut source)
import dataclasses as _dataclasses  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
from fractions import Fraction as _Fraction  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.instances import noInstance  #16 (line in Coconut source)
from prelude.base.num import decodeFloat  #17 (line in Coconut source)
from prelude.base.num import encodeFloat  #17 (line in Coconut source)
from prelude.base.num import fromRational  #17 (line in Coconut source)
from prelude.base.num import toRational  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import either  #18 (line in Coconut source)
from prelude.base.types import error  #18 (line in Coconut source)
from prelude.Data.Binary import _get_many  #29 (line in Coconut source)
from prelude.Data.Binary import _put_all  #29 (line in Coconut source)
from prelude.Data.Binary import _then  #29 (line in Coconut source)
from prelude.Data.Fixed import Fixed  #30 (line in Coconut source)
from prelude.Data.Fixed import Pico  #30 (line in Coconut source)
from prelude.Data.Int import FixedInt  #31 (line in Coconut source)
from prelude.Data.Int import Int  #31 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #32 (line in Coconut source)
from prelude.Data.Sequence import Seq  #33 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #34 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #35 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #35 (line in Coconut source)
from prelude.Data.Time.Clock import UniversalTime  #35 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #35 (line in Coconut source)
from prelude.Data.Time.Clock import diffTimeToPicoseconds  #35 (line in Coconut source)
from prelude.Data.Time.Clock import nominalDiffTimeToSeconds  #35 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #35 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #35 (line in Coconut source)
from prelude.Data.Time.Clock.TAI import AbsoluteTime  #45 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #46 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #46 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #46 (line in Coconut source)
from prelude.Data.Time.LocalTime import ZonedTime  #46 (line in Coconut source)
from prelude.Data.Tree import Node  #47 (line in Coconut source)
from prelude.Data.Serialize.Get import Get  #48 (line in Coconut source)
from prelude.Data.Serialize.Get import getInt32be  #48 (line in Coconut source)
from prelude.Data.Serialize.Get import getInt64be  #48 (line in Coconut source)
from prelude.Data.Serialize.Get import getWord8  #48 (line in Coconut source)
from prelude.Data.Serialize.Get import label  #48 (line in Coconut source)
from prelude.Data.Serialize.Put import Put  #49 (line in Coconut source)
from prelude.Data.Serialize.Put import PutM  #49 (line in Coconut source)
from prelude.Data.Serialize.Put import asPutM  #49 (line in Coconut source)
from prelude.Data.Serialize.Put import putInt32be  #49 (line in Coconut source)
from prelude.Data.Serialize.Put import putInt64be  #49 (line in Coconut source)
from prelude.Data.Serialize.Put import putWord8  #49 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #52 (line in Coconut source)
from prelude.typevars import TypeForm  #53 (line in Coconut source)
from prelude.util import _union_of  #54 (line in Coconut source)
from prelude.util import _union_variants  #54 (line in Coconut source)
from prelude.util import field_names  #54 (line in Coconut source)
from prelude.util import field_types  #54 (line in Coconut source)
from prelude.util import type_parts  #54 (line in Coconut source)
import prelude.Data.Serialize as _S  #55 (line in Coconut source)


# Declaring versions:


class _coconut_union_Kind(_coconut.union_base):  #61 (line in Coconut source)
    """
    data Kind a
    -- what a version of a type comes after: nothing (base), an older version
    --  (extension), or also a newer one (extended_base, extended_extension);
    --  primitive types have no versions at all
    """  #67 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Primitive], _coconut.typing.Type[_Base], _coconut.typing.Type[_Extends], _coconut.typing.Type[_Extended]], ...]]'  #61 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Kind]]'  #61 (line in Coconut source)
    else:  #61 (line in Coconut source)
        _coconut_union_variants = ('_Primitive', '_Base', '_Extends', '_Extended')  #61 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Kind = _coconut.class_named(_coconut_py_str('Kind'))(_coconut_union_Kind)  #61 (line in Coconut source)
class _Primitive(_coconut_union_Kind, _coconut.collections.namedtuple("_Primitive", ()), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ()  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

class _Base(_coconut_union_Kind, _coconut.collections.namedtuple("_Base", ()), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ()  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

class _Extends(_coconut_union_Kind, _coconut.NamedTuple("_Extends", [("source", 'T.Any'), ("migrate", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('source', 'migrate')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        source: T.Any  #70 (line in Coconut source)
        migrate: _coconut.typing.Callable[[T.Any], T.Any]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source, migrate,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source', 'migrate'))  #70 (line in Coconut source)
class _Extended(_coconut_union_Kind, _coconut.NamedTuple("_Extended", [("kind", 'Kind'), ("newer", '_coconut.typing.Callable[[], T.Any]'), ("migrate", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ('kind', 'newer', 'migrate')  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        kind: Kind  #71 (line in Coconut source)
        newer: _coconut.typing.Callable[[], T.Any]  #71 (line in Coconut source)
        migrate: _coconut.typing.Callable[[T.Any], T.Any]  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (kind, newer, migrate,) = _coconut.data_field_getters(3)  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('kind', 'newer', 'migrate'))  #71 (line in Coconut source)


#: base :: Kind a
#: -- the first version of a type, or the oldest one that's still supported
if TYPE_CHECKING:  #61 (line in Coconut source)
    Kind: _coconut.typing.TypeAlias = _Primitive | _Base | _Extends | _Extended  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    _coconut_union_Kind.__union_variants__ = (_Primitive, _Base, _Extends, _Extended)  #61 (line in Coconut source)
    _coconut_union_Kind.__union__ = _coconut_union_Kind  #61 (line in Coconut source)
    Kind = _coconut_union_Kind  #61 (line in Coconut source)

base: Kind = _Base()  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)

#: primitive :: Kind a
#: -- a type that will never change, and so isn't written with a version
primitive: Kind = _Primitive()  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #83 (line in Coconut source)

def extension(source: TypeForm[_coconut_typevar_A_0], migrate: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> Kind:  #83 (line in Coconut source)
    """
    extension :: (SafeCopy a, Migrate a) => Kind a
    -- what comes after an older type, and the function from that one to this
    """  #87 (line in Coconut source)
    return _Extends(source, migrate)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extension)  #83 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #91 (line in Coconut source)

def extended_base(newer: _coconut.typing.Callable[[], TypeForm[_coconut_typevar_A_1]], migrate: _coconut.typing.Callable[[_coconut_typevar_A_1], T.Any]) -> Kind:  #91 (line in Coconut source)
    """
    extended_base :: Migrate (Reverse a) => Kind a
    -- a first version that can read what the one after it wrote too, for
    --  programs that have to be able to go back. The newer type is given as
    --  a function, since it's only defined later: () => Contacts
    """  #97 (line in Coconut source)
    return _Extended(base, newer, migrate)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extended_base)  #91 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #101 (line in Coconut source)

def extended_extension(  #101 (line in Coconut source)
    source: TypeForm[_coconut_typevar_A_2],  #102 (line in Coconut source)
    migrate: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any],  #103 (line in Coconut source)
    newer: _coconut.typing.Callable[[], TypeForm[_coconut_typevar_B_0]],  #104 (line in Coconut source)
    migrate_back: _coconut.typing.Callable[[_coconut_typevar_B_0], T.Any]  #105 (line in Coconut source)
    ) -> Kind:  #106 (line in Coconut source)
    """
    extended_extension :: (SafeCopy a, Migrate a, Migrate (Reverse a)) => Kind a
    -- both extension and extended_base
    """  #110 (line in Coconut source)
    return _Extended(extension(source, migrate), newer, migrate_back)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extended_extension)  #101 (line in Coconut source)


class _Declared(_coconut.NamedTuple("_Declared", [("version", 'int'), ("kind", 'Kind'), ("together", 'bool'), ("tagged", 'bool')])):  #114 (line in Coconut source)
    """
    What's known about a type: whether the versions of its fields' types are
    written together, once each, and whether it says which constructor it is
    even if there's only one.
    """  #124 (line in Coconut source)


    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('version', 'kind', 'together', 'tagged')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        version: int  #114 (line in Coconut source)
        kind: Kind  #114 (line in Coconut source)
        together: bool  #114 (line in Coconut source)
        tagged: bool  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (version, kind, together, tagged,) = _coconut.data_field_getters(4)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    def __new__(cls,  #114 (line in Coconut source)
        version: int=0,  #115 (line in Coconut source)
        kind: Kind=base,  #116 (line in Coconut source)
        together: bool=True,  #117 (line in Coconut source)
        tagged: bool=False):  #118 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (version, kind, together, tagged))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #114 (line in Coconut source)
        _field_defaults = {"version": __new__.__defaults__[0], "kind": __new__.__defaults__[1], "together": __new__.__defaults__[2], "tagged": __new__.__defaults__[3]}  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('version', 'kind', 'together', 'tagged'))  #114 (line in Coconut source)

class SafeCopy(T.Protocol):  #127 (line in Coconut source)
    """
    class SafeCopy a where
        version :: Version a
        kind :: Kind a
        getCopy :: Contained (Get a)
        putCopy :: a -> Contained Put
    -- version and kind are what deriveSafeCopy is given, and any type of data
    --  can be written, unless it defines __putCopy__, which returns a Put, and
    --  a static __getCopy__, which is given the type's arguments, and returns a
    --  Get; those shouldn't write or read the version themselves
    """  #138 (line in Coconut source)
    def __putCopy__(self) -> Put:  #139 (line in Coconut source)
        ...  #139 (line in Coconut source)


    @staticmethod  #141 (line in Coconut source)
    def __getCopy__(*args: T.Any) -> Get[T.Any]:  #142 (line in Coconut source)
        ...  #142 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #142 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #142 (line in Coconut source)

_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #145 (line in Coconut source)

def _declaring(declared: _Declared, cls: _coconut_typevar_C_0) -> _coconut_typevar_C_0:  #145 (line in Coconut source)
    setattr(cls, "__safeCopy__", staticmethod(lambda: declared))  #146 (line in Coconut source)
    return cls  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declaring)  #145 (line in Coconut source)


_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #150 (line in Coconut source)

def deriveSafeCopy(version: int, kind: Kind) -> _coconut.typing.Callable[[_coconut_typevar_C_1], _coconut_typevar_C_1]:  #150 (line in Coconut source)
    """
    deriveSafeCopy :: Version a -> Name -> Name -> Q [Dec]
    -- a decorator for a data type, union, or dataclass:

        @deriveSafeCopy(2, extension(Point_v1, old => Point(old.x, old.y, 0)))
        data Point(x: int, y: int, z: int)

    -- each version of a type needs a number of its own. A type with no
    --  decorator is version 0, with the kind base.
    """  #160 (line in Coconut source)
    return _coconut_partial(_declaring, _Declared(version, kind))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveSafeCopy)  #150 (line in Coconut source)


_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #164 (line in Coconut source)

def deriveSafeCopySimple(version: int, kind: Kind) -> _coconut.typing.Callable[[_coconut_typevar_C_2], _coconut_typevar_C_2]:  #164 (line in Coconut source)
    """
    deriveSafeCopySimple :: Version a -> Name -> Name -> Q [Dec]
    -- writes the version of each field just before it, which takes more space
    --  if there are more fields of the same type
    """  #169 (line in Coconut source)
    return _coconut_partial(_declaring, _Declared(version, kind, together=False))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveSafeCopySimple)  #164 (line in Coconut source)


_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #173 (line in Coconut source)

def deriveSafeCopyHappstackData(version: int, kind: Kind) -> _coconut.typing.Callable[[_coconut_typevar_C_3], _coconut_typevar_C_3]:  #173 (line in Coconut source)
    """
    deriveSafeCopyHappstackData :: Version a -> Name -> Name -> Q [Dec]
    -- the format of the happstack-data package, which also writes which
    --  constructor it is if there's only one
    """  #178 (line in Coconut source)
    return _coconut_partial(_declaring, _Declared(version, kind, together=False, tagged=True))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deriveSafeCopyHappstackData)  #173 (line in Coconut source)


class _OldDouble(_coconut.NamedTuple("_OldDouble", [("unOldDouble", 'float')])):  #182 (line in Coconut source)
    """How cereal wrote a Double before version 0.5."""  #183 (line in Coconut source)

    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('unOldDouble',)  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        unOldDouble: float  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unOldDouble,) = _coconut.data_field_getters(1)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)

    @_coconut_tco  #185 (line in Coconut source)
    def __putCopy__(self) -> Put:  #185 (line in Coconut source)
        _coconut_where_m_0, _coconut_where_e_0 = decodeFloat(self.unOldDouble)  #186 (line in Coconut source)

        return _coconut_tail_call_of((_then))(_S.put(_coconut_where_m_0, int), putInt64be(_coconut_where_e_0))  #185 (line in Coconut source)


    @staticmethod  #188 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def __getCopy__() -> Get[_OldDouble]:  #189 (line in Coconut source)
        return _coconut_tail_call_of(_S.get(int).__bind__)(  #190 (line in Coconut source)
            lambda m: getInt64be.__fmap__(lambda e: _OldDouble(encodeFloat(m, e))))  #191 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unOldDouble',))  #190 (line in Coconut source)

_float = _Declared(1, extension(_OldDouble, ((lambda _coconut_obj: _coconut_obj.unOldDouble) if TYPE_CHECKING else _coconut.operator.attrgetter("unOldDouble"))))  #195 (line in Coconut source)


def _origin(tp: T.Any) -> T.Any:  #198 (line in Coconut source)
    return type_parts(tp)[0]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_origin)  #198 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def _declared(tp: T.Any) -> _Declared:  #201 (line in Coconut source)

        _coconut_case_item_0 = tp  #203 (line in Coconut source)
        if _coconut.bool():  #203 (line in Coconut source)
            return _float  #203 (line in Coconut source)
        _coconut_case_tp_0 = tp  #204 (line in Coconut source)
        if (defines)(_origin(_coconut_case_tp_0), "__safeCopy__"):  #204 (line in Coconut source)
            return method(_origin(_coconut_case_tp_0), "__safeCopy__")()  #205 (line in Coconut source)
        return _Declared()  #206 (line in Coconut source)


# How types are written, without their versions:


else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": '_Declared'})  #201 (line in Coconut source)
    def _declared(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #201 (line in Coconut source)
        if not _coconut_match_check_0:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                if _coconut_match_args[0] == float:  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_0 = True  #203 (line in Coconut source)
            if _coconut_match_check_0:  #203 (line in Coconut source)

                return _float  #203 (line in Coconut source)

        if not _coconut_match_check_0:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #204 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_0 = True  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #204 (line in Coconut source)
                if (defines)(_origin(tp), "__safeCopy__"):  #204 (line in Coconut source)

                    return _coconut_tail_call_of(method(_origin(tp), "__safeCopy__"))()  #205 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut_match_check_0 = False  #204 (line in Coconut source)

        if not _coconut_match_check_0:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
            if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_match_check_0:  #206 (line in Coconut source)

                return _Declared()  #206 (line in Coconut source)






        if _coconut_match_check_0 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _declared', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




class _Body(_coconut.NamedTuple("_Body", [("put", '_coconut.typing.Callable[[T.Any], Put]'), ("get", '_coconut.typing.Callable[[], Get[T.Any]]')])):  #212 (line in Coconut source)
    __slots__ = ()  #212 (line in Coconut source)
    _coconut_is_data = True  #212 (line in Coconut source)
    __match_args__ = ('put', 'get')  #212 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #212 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #212 (line in Coconut source)
    def __eq__(self, other):  #212 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #212 (line in Coconut source)
    def __hash__(self):  #212 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #212 (line in Coconut source)
    if not TYPE_CHECKING:  #212 (line in Coconut source)
        put: _coconut.typing.Callable[[T.Any], Put]  #212 (line in Coconut source)
        get: _coconut.typing.Callable[[], Get[T.Any]]  #212 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #212 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #212 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #212 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #212 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #212 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (put, get,) = _coconut.data_field_getters(2)  #212 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #212 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('put', 'get'))  #212 (line in Coconut source)


def _arg(args: _coconut.typing.Sequence[T.Any], i: int) -> T.Any:  #215 (line in Coconut source)
    return args[i] if i < len(args) else T.Any  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arg)  #215 (line in Coconut source)


def _raw(tp: T.Any) -> _Body:  #218 (line in Coconut source)
    """Just as Data.Serialize writes it."""  #219 (line in Coconut source)
    return _Body(_coconut_complex_partial(_S.put, {1: tp}, 2, ()), lambda: _S.get(tp))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw)  #218 (line in Coconut source)


def _via(tp: T.Any, there: _coconut.typing.Callable[[T.Any], T.Any], back: _coconut.typing.Callable[[T.Any], T.Any]) -> _Body:  #223 (line in Coconut source)
    """As a value of another type."""  #224 (line in Coconut source)
    return _Body(  #225 (line in Coconut source)
        lambda x: safePut(there(x), tp),  #226 (line in Coconut source)
        lambda: safeGet(tp).__fmap__(back))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_via)  #223 (line in Coconut source)


def _each(tps: _coconut.typing.Sequence[T.Any], parts: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], back: _coconut.typing.Callable[..., T.Any]) -> _Body:  #231 (line in Coconut source)
    """Some values, one after another."""  #232 (line in Coconut source)
    return _Body(  #233 (line in Coconut source)
        lambda x: _put_all(map(safePut, parts(x), tps)),  #234 (line in Coconut source)
        lambda: _in_turn(map(safeGet, tps)).__fmap__(lambda xs: back(*xs)))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #231 (line in Coconut source)


def _in_turn(ms: _coconut.typing.Iterable[Get[T.Any]]) -> Get[T.List[T.Any]]:  #239 (line in Coconut source)
    return reduce(  #240 (line in Coconut source)
        lambda got, m: got.__bind__(  #241 (line in Coconut source)
            lambda xs: m.__fmap__(lambda x: [*xs, x])),  #242 (line in Coconut source)
        ms,  #244 (line in Coconut source)
        T.cast(Get[T.List[T.Any]], Get.__pure__([])))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_turn)  #239 (line in Coconut source)


def _many(tp: T.Any, items: _coconut.typing.Callable[[T.Any], _coconut.typing.Iterable[T.Any]], back: _coconut.typing.Callable[[T.List[T.Any]], T.Any]) -> _Body:  #249 (line in Coconut source)
    """How many there are, the version of their type, and then each of them."""  #250 (line in Coconut source)
    return _Body(  #251 (line in Coconut source)
        lambda x: _put_many(tp, list(items(x))),  #252 (line in Coconut source)
        lambda: getInt64be.__bind__(  #253 (line in Coconut source)
            lambda n: getSafeGet(tp).__bind__(lambda m: _get_many(n, m, None))  #254 (line in Coconut source)
        ).__fmap__(back))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_many)  #249 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _put_many(tp: T.Any, xs: T.List[T.Any]) -> Put:  #259 (line in Coconut source)
    _coconut_where_elem_0 = _known(tp, xs)  #264 (line in Coconut source)
    _coconut_where_body_0 = _body(_coconut_where_elem_0)  #265 (line in Coconut source)


    return _coconut_tail_call_of((_then))(  #262 (line in Coconut source)
        (_then)(  #261 (line in Coconut source)
        putInt64be(len(xs)),  #260 (line in Coconut source)
        _put_version(_coconut_where_elem_0)),  #261 (line in Coconut source)
        _put_all(map(_coconut_where_body_0.put, xs)))  #262 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_many)  #259 (line in Coconut source)


if TYPE_CHECKING:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    def _known(tp: T.Any, xs: T.List[T.Any]) -> T.Any:  #268 (line in Coconut source)
        """The type of a list's elements."""  #268 (line in Coconut source)

        _coconut_case_tp_1 = tp  #271 (line in Coconut source)
        if _coconut_case_tp_1 not in (T.Any, object):  #271 (line in Coconut source)
            return _coconut_case_tp_1  #271 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((xs,)))  #272 (line in Coconut source)
        if _coconut.isinstance(xs, _coconut.abc.Sequence) and _coconut.len(xs) >= 1:  #272 (line in Coconut source)
            x = xs[0]  # pyright: ignore[reportGeneralTypeIssues]  #272 (line in Coconut source)
            return _type_of(x)  #272 (line in Coconut source)
        raise TypeError(  #274 (line in Coconut source)
            "safePut has to know the type of the elements of an empty list: "  #275 (line in Coconut source)
            + "give it the list's type too")  #276 (line in Coconut source)


else:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    @_coconut_match_params('2 tp, xs', {"tp": 'T.Any', "xs": 'T.List[T.Any]', "return": 'T.Any'})  #268 (line in Coconut source)
    def _known(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)
        """The type of a list's elements."""  #268 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        if not _coconut_match_check_1:  #271 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #271 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_1 = True  #271 (line in Coconut source)
            if _coconut_match_check_1:  #271 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #271 (line in Coconut source)
                if tp not in (T.Any, object):  #271 (line in Coconut source)

                    return tp  #271 (line in Coconut source)
                else:  #271 (line in Coconut source)
                    _coconut_match_check_1 = False  #271 (line in Coconut source)

        if not _coconut_match_check_1:  #272 (line in Coconut source)
            if _coconut_match_args_len == 2:  #272 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #272 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) >= 1):  #272 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #272 (line in Coconut source)
                    if not _coconut_match_kwargs:  #272 (line in Coconut source)
                        _coconut_match_check_1 = True  #272 (line in Coconut source)
            if _coconut_match_check_1:  #272 (line in Coconut source)
                x = _coconut_match_set_name_x  #272 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #272 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [x] + _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #272 (line in Coconut source)

                return _coconut_tail_call_of(_type_of)(x)  #272 (line in Coconut source)

        if not _coconut_match_check_1:  #273 (line in Coconut source)
            if _coconut_match_args_len == 2:  #273 (line in Coconut source)
                if not _coconut_match_kwargs:  #273 (line in Coconut source)
                    _coconut_match_check_1 = True  #273 (line in Coconut source)
            if _coconut_match_check_1:  #273 (line in Coconut source)

                raise TypeError(  #274 (line in Coconut source)
                    "safePut has to know the type of the elements of an empty list: "  #275 (line in Coconut source)
                    + "give it the list's type too")  #276 (line in Coconut source)



        if _coconut_match_check_1 is False:  #268 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _known', _coconut_match_args, _coconut_match_kwargs)  #268 (line in Coconut source)




if TYPE_CHECKING:  #280 (line in Coconut source)
    def _type_of(x: T.Any) -> T.Any:  #280 (line in Coconut source)

        if x is None:  #282 (line in Coconut source)
            return type(None)  #282 (line in Coconut source)
        _coconut_case_x_0 = x  #283 (line in Coconut source)
        if type(_coconut_case_x_0) is tuple:  #283 (line in Coconut source)
            return T.Tuple[(T.Any,) * len(_coconut_case_x_0)] if _coconut_case_x_0 else type(None)  # type: ignore  #284 (line in Coconut source)
        _coconut_case_x_1 = _coconut_sentinel  #285 (line in Coconut source)
        return (type(_coconut_case_x_1) if (__coconut_none_coalesce_0__ := _union_of(type(_coconut_case_x_1))) is None else __coconut_none_coalesce_0__)  #285 (line in Coconut source)


else:  #280 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #280 (line in Coconut source)
    def _type_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #280 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #280 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #280 (line in Coconut source)
        if not _coconut_match_check_2:  #282 (line in Coconut source)
            if _coconut_match_args_len == 1:  #282 (line in Coconut source)
                if _coconut_match_args[0] is None:  #282 (line in Coconut source)
                    if not _coconut_match_kwargs:  #282 (line in Coconut source)
                        _coconut_match_check_2 = True  #282 (line in Coconut source)
            if _coconut_match_check_2:  #282 (line in Coconut source)

                return type(None)  #282 (line in Coconut source)

        if not _coconut_match_check_2:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #283 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #283 (line in Coconut source)
                if not _coconut_match_kwargs:  #283 (line in Coconut source)
                    _coconut_match_check_2 = True  #283 (line in Coconut source)
            if _coconut_match_check_2:  #283 (line in Coconut source)
                x = _coconut_match_set_name_x  #283 (line in Coconut source)
                if type(x) is tuple:  #283 (line in Coconut source)

                    return T.Tuple[(T.Any,) * len(x)] if x else type(None)  # type: ignore  #284 (line in Coconut source)
                else:  #283 (line in Coconut source)
                    _coconut_match_check_2 = False  #283 (line in Coconut source)

        if not _coconut_match_check_2:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #285 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_2 = True  #285 (line in Coconut source)
            if _coconut_match_check_2:  #285 (line in Coconut source)
                x = _coconut_match_set_name_x  #285 (line in Coconut source)

                return (type(x) if (__coconut_none_coalesce_0__ := _union_of(type(x))) is None else __coconut_none_coalesce_0__)  #285 (line in Coconut source)



        if _coconut_match_check_2 is False:  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _type_of', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)




def _is_class(origin: T.Any, classes: T.Any) -> bool:  #288 (line in Coconut source)
    return (_coconut.isinstance)(origin, type) and (issubclass)(origin, classes)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_class)  #288 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def _body(tp: T.Any) -> _Body:  #292 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #294 (line in Coconut source)


    return _coconut_tail_call_of(_body_of)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #293 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body)  #292 (line in Coconut source)


def _fst(pair: T.Any) -> T.Any:  #297 (line in Coconut source)
    return pair[0]  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fst)  #297 (line in Coconut source)


if TYPE_CHECKING:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    def _body_of(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> _Body:  #300 (line in Coconut source)
        """The instance of SafeCopy for a type, given its origin and arguments too."""  #300 (line in Coconut source)

        _coconut_case_origin_0 = origin  #303 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__getCopy__"):  #303 (line in Coconut source)
            return _Body(  #303 (line in Coconut source)
                lambda x: asPutM(method(x, "__putCopy__")()),  #304 (line in Coconut source)
                lambda: method(_coconut_case_origin_0, "__getCopy__")(*args))  #305 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #307 (line in Coconut source)
        if _coconut_case_origin_1 in (T.Any, object):  #307 (line in Coconut source)
            raise TypeError("SafeCopy needs a specific type")  #308 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #309 (line in Coconut source)
        if _coconut_case_origin_2 in (None, type(None), bool, float, bytes):  #309 (line in Coconut source)
            return _raw(_coconut_case_origin_2)  #309 (line in Coconut source)
        _coconut_case_item_1 = origin  #310 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #310 (line in Coconut source)
        _coconut_case_item_2 = args  #310 (line in Coconut source)
        if _coconut.bool():  #310 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #310 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #310 (line in Coconut source)
            return _raw(type(None))  #310 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #311 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_3, (FixedInt, Natural)):  #311 (line in Coconut source)
            return _raw(_coconut_case_origin_3)  #311 (line in Coconut source)
        _coconut_case_origin_4 = _coconut_sentinel  #312 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_4, int):  #312 (line in Coconut source)
            return _raw(int)  #312 (line in Coconut source)
        _coconut_case_item_3 = origin  #313 (line in Coconut source)
        if _coconut.bool():  #313 (line in Coconut source)
            return _via(bytes, ((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")), ((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")))  #313 (line in Coconut source)
        _coconut_case_item_4 = origin  #314 (line in Coconut source)
        if _coconut.bool():  #314 (line in Coconut source)
            return _each(  #314 (line in Coconut source)
                (int, int), lambda x: (x.numerator, x.denominator), _Fraction)  #315 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #317 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_5, Fixed):  #317 (line in Coconut source)
            return _via(  #317 (line in Coconut source)
                _Fraction, toRational, _coconut_case_origin_5.__fromRational__)  #318 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_case_args_0 = _coconut_sentinel  #320 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_6, Maybe):  #320 (line in Coconut source)
            return _Body(  #320 (line in Coconut source)
                _coconut_partial(_put_maybe, _arg(_coconut_case_args_0, 0)),  #321 (line in Coconut source)
                lambda: _S.get(bool).__bind__(lambda there:  #322 (line in Coconut source)
                    safeGet(_arg(_coconut_case_args_0, 0)).__fmap__(Just) if there else Get.__pure__(nothing)))  #323 (line in Coconut source)
        _coconut_case_origin_7 = _coconut_case_args_1 = _coconut_sentinel  #326 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_7, Either):  #326 (line in Coconut source)
            return _Body(  #326 (line in Coconut source)
                _coconut_partial(_put_either, _coconut_case_args_1),  #327 (line in Coconut source)
                lambda: _S.get(bool).__bind__(lambda right:  #328 (line in Coconut source)
                    safeGet(_arg(_coconut_case_args_1, 1)).__fmap__(Right) if right  #329 (line in Coconut source)
                    else safeGet(_arg(_coconut_case_args_1, 0)).__fmap__(Left)))  #330 (line in Coconut source)
        _coconut_case_item_5 = origin  #333 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #333 (line in Coconut source)
        _coconut_case_item_6 = args  #333 (line in Coconut source)
        if _coconut.bool():  #333 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #333 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #333 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #333 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #333 (line in Coconut source)
            return _many(_coconut_case_tp_2, ident, tuple)  #333 (line in Coconut source)
        _coconut_case_item_8 = origin  #334 (line in Coconut source)
        if _coconut.bool():  #334 (line in Coconut source)
            _coconut_case_args_2 = _coconut_sentinel  #334 (line in Coconut source)
            return _each(_coconut_case_args_2, ident, (_coconut_comma_op))  #334 (line in Coconut source)
        _coconut_case_item_9 = origin  #335 (line in Coconut source)
        if _coconut.bool():  #335 (line in Coconut source)
            _coconut_case_args_3 = _coconut_sentinel  #335 (line in Coconut source)
            return _via(  #335 (line in Coconut source)
                T.List[_arg(_coconut_case_args_3, 0)],  #336 (line in Coconut source)
                lambda xs: [xs.head, *xs.tail],  #337 (line in Coconut source)
                lambda xs: NonEmpty(xs[0], xs[1:]))  #338 (line in Coconut source)
        _coconut_case_item_10 = origin  #340 (line in Coconut source)
        if _coconut.bool():  #340 (line in Coconut source)
            _coconut_case_args_4 = _coconut_sentinel  #340 (line in Coconut source)
            return _via(T.List[_arg(_coconut_case_args_4, 0)], list, lambda xs: Seq(*xs))  #340 (line in Coconut source)
        _coconut_case_item_11 = origin  #341 (line in Coconut source)
        if _coconut.bool():  #341 (line in Coconut source)
            _coconut_case_args_5 = _coconut_sentinel  #341 (line in Coconut source)
            _coconut_where_elem_1 = _arg(_coconut_case_args_5, 0)  #344 (line in Coconut source)
            return _each(  #341 (line in Coconut source)
                (_coconut_where_elem_1, T.List[Node[_coconut_where_elem_1]]), lambda x: (x.rootLabel, x.subForest), Node)  #342 (line in Coconut source)

        _coconut_case_item_12 = origin  #345 (line in Coconut source)
        if _coconut.bool():  #345 (line in Coconut source)
            return _via(int, ((lambda _coconut_obj: _coconut_obj.toModifiedJulianDay) if TYPE_CHECKING else _coconut.operator.attrgetter("toModifiedJulianDay")), Day)  #345 (line in Coconut source)
        _coconut_case_item_13 = origin  #346 (line in Coconut source)
        if _coconut.bool():  #346 (line in Coconut source)
            return _via(  #346 (line in Coconut source)
                _Fraction, lambda x: _Fraction(diffTimeToPicoseconds(x), 10**12), secondsToDiffTime)  #347 (line in Coconut source)
        _coconut_case_item_14 = origin  #349 (line in Coconut source)
        if _coconut.bool():  #349 (line in Coconut source)
            return _via(  #349 (line in Coconut source)
                _Fraction, nominalDiffTimeToSeconds, secondsToNominalDiffTime)  #350 (line in Coconut source)
        _coconut_case_item_15 = origin  #352 (line in Coconut source)
        if _coconut.bool():  #352 (line in Coconut source)
            return _via(  #352 (line in Coconut source)
                _Fraction, ((lambda _coconut_obj: _coconut_obj.getModJulianDate) if TYPE_CHECKING else _coconut.operator.attrgetter("getModJulianDate")), UniversalTime)  #353 (line in Coconut source)
        _coconut_case_item_16 = origin  #355 (line in Coconut source)
        if _coconut.bool():  #355 (line in Coconut source)
            return _via(DiffTime, ((lambda _coconut_obj: _coconut_obj.sinceEpoch) if TYPE_CHECKING else _coconut.operator.attrgetter("sinceEpoch")), AbsoluteTime)  #355 (line in Coconut source)
        _coconut_case_item_17 = origin  #356 (line in Coconut source)
        if _coconut.bool():  #356 (line in Coconut source)
            return _each((Day, DiffTime), ident, UTCTime)  #356 (line in Coconut source)
        _coconut_case_item_18 = origin  #357 (line in Coconut source)
        if _coconut.bool():  #357 (line in Coconut source)
            return _each(  #357 (line in Coconut source)
                (Int, Int, Pico),  #358 (line in Coconut source)
                lambda t: (t.todHour, t.todMin, fromRational(toRational(t.todSec))),  #359 (line in Coconut source)
                lambda h, m, s: TimeOfDay(int(h), int(m), s))  #360 (line in Coconut source)
        _coconut_case_item_19 = origin  #362 (line in Coconut source)
        if _coconut.bool():  #362 (line in Coconut source)
            return _each(  #362 (line in Coconut source)
                (Int, bool, str),  #363 (line in Coconut source)
                ident,  #364 (line in Coconut source)
                lambda minutes, summer, name: TimeZone(int(minutes), summer, name))  #365 (line in Coconut source)
        _coconut_case_item_20 = origin  #367 (line in Coconut source)
        if _coconut.bool():  #367 (line in Coconut source)
            return _each((Day, TimeOfDay), ident, LocalTime)  #367 (line in Coconut source)
        _coconut_case_item_21 = origin  #368 (line in Coconut source)
        if _coconut.bool():  #368 (line in Coconut source)
            return _each((LocalTime, TimeZone), ident, ZonedTime)  #368 (line in Coconut source)
        _coconut_case_origin_8 = _coconut_case_args_6 = _coconut_sentinel  #369 (line in Coconut source)
        _coconut_case_tp_3 = tp  #369 (line in Coconut source)
        if (hasattr)(_coconut_case_origin_8, "_fields") or _dataclasses.is_dataclass(_coconut_case_origin_8) or _union_variants(_coconut_case_origin_8):  #373 (line in Coconut source)
            return _data(_coconut_case_origin_8, _coconut_case_args_6, _constructors(_coconut_case_origin_8), _declared(_coconut_case_tp_3))  #376 (line in Coconut source)
        _coconut_case_origin_9 = _coconut_case_args_7 = _coconut_sentinel  #377 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_9, _abc.Mapping):  #377 (line in Coconut source)
            return _via(  #377 (line in Coconut source)
                T.List[T.Tuple[_arg(_coconut_case_args_7, 0), _arg(_coconut_case_args_7, 1)]],  #378 (line in Coconut source)
                lambda x: sorted(x.items(), key=_fst),  #379 (line in Coconut source)
                frozendict)  #380 (line in Coconut source)
        _coconut_case_origin_10 = _coconut_case_args_8 = _coconut_sentinel  #382 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_10, _abc.Set):  #382 (line in Coconut source)
            return _via(T.List[_arg(_coconut_case_args_8, 0)], sorted, frozenset)  #383 (line in Coconut source)
        _coconut_case_origin_11 = _coconut_case_args_9 = _coconut_sentinel  #384 (line in Coconut source)
        if (_is_class)(_coconut_case_origin_11, (list, _abc.Sequence)) or _coconut_case_origin_11 is _abc.Iterable:  #388 (line in Coconut source)
            return _many(_arg(_coconut_case_args_9, 0), ident, ident)  #390 (line in Coconut source)
        _coconut_case_origin_12 = _coconut_sentinel  #391 (line in Coconut source)
        return noInstance("SafeCopy", _coconut_case_origin_12)  #391 (line in Coconut source)


else:  #300 (line in Coconut source)
    @_coconut_tco  #300 (line in Coconut source)
    @_coconut_match_params('0 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": '_Body'})  #300 (line in Coconut source)
    def _body_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)
        """The instance of SafeCopy for a type, given its origin and arguments too."""  #300 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #300 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #300 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #300 (line in Coconut source)
        if not _coconut_match_check_3:  #303 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #303 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #303 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_3 = True  #303 (line in Coconut source)
            if _coconut_match_check_3:  #303 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #303 (line in Coconut source)
                args = _coconut_match_set_name_args  #303 (line in Coconut source)
                if (defines)(origin, "__getCopy__"):  #303 (line in Coconut source)

                    return _Body(  #303 (line in Coconut source)
                        lambda x: asPutM(method(x, "__putCopy__")()),  #304 (line in Coconut source)
                        lambda: method(origin, "__getCopy__")(*args))  #305 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut_match_check_3 = False  #303 (line in Coconut source)

        if not _coconut_match_check_3:  #307 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #307 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #307 (line in Coconut source)
                if not _coconut_match_kwargs:  #307 (line in Coconut source)
                    _coconut_match_check_3 = True  #307 (line in Coconut source)
            if _coconut_match_check_3:  #307 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #307 (line in Coconut source)
                if origin in (T.Any, object):  #307 (line in Coconut source)

                    raise TypeError("SafeCopy needs a specific type")  #308 (line in Coconut source)
                else:  #307 (line in Coconut source)
                    _coconut_match_check_3 = False  #307 (line in Coconut source)

        if not _coconut_match_check_3:  #309 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #309 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #309 (line in Coconut source)
                if not _coconut_match_kwargs:  #309 (line in Coconut source)
                    _coconut_match_check_3 = True  #309 (line in Coconut source)
            if _coconut_match_check_3:  #309 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #309 (line in Coconut source)
                if origin in (None, type(None), bool, float, bytes):  #309 (line in Coconut source)

                    return _coconut_tail_call_of(_raw)(origin)  #309 (line in Coconut source)
                else:  #309 (line in Coconut source)
                    _coconut_match_check_3 = False  #309 (line in Coconut source)

        if not _coconut_match_check_3:  #310 (line in Coconut source)
            if _coconut_match_args_len == 3:  #310 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #310 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #310 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 0):  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_3 = True  #310 (line in Coconut source)
            if _coconut_match_check_3:  #310 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #310 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #310 (line in Coconut source)

                return _coconut_tail_call_of(_raw)(type(None))  #310 (line in Coconut source)

        if not _coconut_match_check_3:  #311 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #311 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #311 (line in Coconut source)
                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                    _coconut_match_check_3 = True  #311 (line in Coconut source)
            if _coconut_match_check_3:  #311 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #311 (line in Coconut source)
                if (_is_class)(origin, (FixedInt, Natural)):  #311 (line in Coconut source)

                    return _coconut_tail_call_of(_raw)(origin)  #311 (line in Coconut source)
                else:  #311 (line in Coconut source)
                    _coconut_match_check_3 = False  #311 (line in Coconut source)

        if not _coconut_match_check_3:  #312 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #312 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #312 (line in Coconut source)
                if not _coconut_match_kwargs:  #312 (line in Coconut source)
                    _coconut_match_check_3 = True  #312 (line in Coconut source)
            if _coconut_match_check_3:  #312 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #312 (line in Coconut source)
                if (_is_class)(origin, int):  #312 (line in Coconut source)

                    return _coconut_tail_call_of(_raw)(int)  #312 (line in Coconut source)
                else:  #312 (line in Coconut source)
                    _coconut_match_check_3 = False  #312 (line in Coconut source)

        if not _coconut_match_check_3:  #313 (line in Coconut source)
            if _coconut_match_args_len == 3:  #313 (line in Coconut source)
                if _coconut_match_args[0] == str:  #313 (line in Coconut source)
                    if not _coconut_match_kwargs:  #313 (line in Coconut source)
                        _coconut_match_check_3 = True  #313 (line in Coconut source)
            if _coconut_match_check_3:  #313 (line in Coconut source)

                return _coconut_tail_call_of(_via)(bytes, ((lambda _coconut_obj: _coconut_obj.encode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("encode", "utf-8")), ((lambda _coconut_obj: _coconut_obj.decode("utf-8")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8")))  #313 (line in Coconut source)

        if not _coconut_match_check_3:  #314 (line in Coconut source)
            if _coconut_match_args_len == 3:  #314 (line in Coconut source)
                if _coconut_match_args[0] == _Fraction:  #314 (line in Coconut source)
                    if not _coconut_match_kwargs:  #314 (line in Coconut source)
                        _coconut_match_check_3 = True  #314 (line in Coconut source)
            if _coconut_match_check_3:  #314 (line in Coconut source)

                return _coconut_tail_call_of(_each)(  #314 (line in Coconut source)
                    (int, int), lambda x: (x.numerator, x.denominator), _Fraction)  #315 (line in Coconut source)

        if not _coconut_match_check_3:  #317 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #317 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #317 (line in Coconut source)
                if not _coconut_match_kwargs:  #317 (line in Coconut source)
                    _coconut_match_check_3 = True  #317 (line in Coconut source)
            if _coconut_match_check_3:  #317 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #317 (line in Coconut source)
                if (_is_class)(origin, Fixed):  #317 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(  #317 (line in Coconut source)
                        _Fraction, toRational, origin.__fromRational__)  #318 (line in Coconut source)
                else:  #317 (line in Coconut source)
                    _coconut_match_check_3 = False  #317 (line in Coconut source)

        if not _coconut_match_check_3:  #320 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #320 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_3 = True  #320 (line in Coconut source)
            if _coconut_match_check_3:  #320 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #320 (line in Coconut source)
                args = _coconut_match_set_name_args  #320 (line in Coconut source)
                if (_is_class)(origin, Maybe):  #320 (line in Coconut source)

                    return _Body(  #320 (line in Coconut source)
                        _coconut_partial(_put_maybe, _arg(args, 0)),  #321 (line in Coconut source)
                        lambda: _S.get(bool).__bind__(lambda there:  #322 (line in Coconut source)
                            safeGet(_arg(args, 0)).__fmap__(Just) if there else Get.__pure__(nothing)))  #323 (line in Coconut source)
                else:  #320 (line in Coconut source)
                    _coconut_match_check_3 = False  #320 (line in Coconut source)

        if not _coconut_match_check_3:  #326 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #326 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #326 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #326 (line in Coconut source)
                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                    _coconut_match_check_3 = True  #326 (line in Coconut source)
            if _coconut_match_check_3:  #326 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #326 (line in Coconut source)
                args = _coconut_match_set_name_args  #326 (line in Coconut source)
                if (_is_class)(origin, Either):  #326 (line in Coconut source)

                    return _Body(  #326 (line in Coconut source)
                        _coconut_partial(_put_either, args),  #327 (line in Coconut source)
                        lambda: _S.get(bool).__bind__(lambda right:  #328 (line in Coconut source)
                            safeGet(_arg(args, 1)).__fmap__(Right) if right  #329 (line in Coconut source)
                            else safeGet(_arg(args, 0)).__fmap__(Left)))  #330 (line in Coconut source)
                else:  #326 (line in Coconut source)
                    _coconut_match_check_3 = False  #326 (line in Coconut source)

        if not _coconut_match_check_3:  #333 (line in Coconut source)
            if _coconut_match_args_len == 3:  #333 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #333 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #333 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2) and (_coconut_match_temp_5[1] == Ellipsis):  #333 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_5[0]  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_3 = True  #333 (line in Coconut source)
            if _coconut_match_check_3:  #333 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #333 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #333 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==tuple, (tp, ==Ellipsis), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #333 (line in Coconut source)

                return _coconut_tail_call_of(_many)(tp, ident, tuple)  #333 (line in Coconut source)

        if not _coconut_match_check_3:  #334 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #334 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #334 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #334 (line in Coconut source)
                    if not _coconut_match_kwargs:  #334 (line in Coconut source)
                        _coconut_match_check_3 = True  #334 (line in Coconut source)
            if _coconut_match_check_3:  #334 (line in Coconut source)
                args = _coconut_match_set_name_args  #334 (line in Coconut source)

                return _coconut_tail_call_of(_each)(args, ident, (_coconut_comma_op))  #334 (line in Coconut source)

        if not _coconut_match_check_3:  #335 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #335 (line in Coconut source)
                if _coconut_match_args[0] == NonEmpty:  #335 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #335 (line in Coconut source)
                    if not _coconut_match_kwargs:  #335 (line in Coconut source)
                        _coconut_match_check_3 = True  #335 (line in Coconut source)
            if _coconut_match_check_3:  #335 (line in Coconut source)
                args = _coconut_match_set_name_args  #335 (line in Coconut source)

                return _coconut_tail_call_of(_via)(  #335 (line in Coconut source)
                    T.List[_arg(args, 0)],  #336 (line in Coconut source)
                    lambda xs: [xs.head, *xs.tail],  #337 (line in Coconut source)
                    lambda xs: NonEmpty(xs[0], xs[1:]))  #338 (line in Coconut source)

        if not _coconut_match_check_3:  #340 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #340 (line in Coconut source)
                if _coconut_match_args[0] == Seq:  #340 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #340 (line in Coconut source)
                    if not _coconut_match_kwargs:  #340 (line in Coconut source)
                        _coconut_match_check_3 = True  #340 (line in Coconut source)
            if _coconut_match_check_3:  #340 (line in Coconut source)
                args = _coconut_match_set_name_args  #340 (line in Coconut source)

                return _coconut_tail_call_of(_via)(T.List[_arg(args, 0)], list, lambda xs: Seq(*xs))  #340 (line in Coconut source)

        if not _coconut_match_check_3:  #341 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #341 (line in Coconut source)
                if _coconut_match_args[0] == Node:  #341 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #341 (line in Coconut source)
                    if not _coconut_match_kwargs:  #341 (line in Coconut source)
                        _coconut_match_check_3 = True  #341 (line in Coconut source)
            if _coconut_match_check_3:  #341 (line in Coconut source)
                args = _coconut_match_set_name_args  #341 (line in Coconut source)

                _coconut_where_elem_1 = _arg(args, 0)  #344 (line in Coconut source)
                return _coconut_tail_call_of(_each)(  #341 (line in Coconut source)
                    (_coconut_where_elem_1, T.List[Node[_coconut_where_elem_1]]), lambda x: (x.rootLabel, x.subForest), Node)  #342 (line in Coconut source)


        if not _coconut_match_check_3:  #345 (line in Coconut source)
            if _coconut_match_args_len == 3:  #345 (line in Coconut source)
                if _coconut_match_args[0] == Day:  #345 (line in Coconut source)
                    if not _coconut_match_kwargs:  #345 (line in Coconut source)
                        _coconut_match_check_3 = True  #345 (line in Coconut source)
            if _coconut_match_check_3:  #345 (line in Coconut source)

                return _coconut_tail_call_of(_via)(int, ((lambda _coconut_obj: _coconut_obj.toModifiedJulianDay) if TYPE_CHECKING else _coconut.operator.attrgetter("toModifiedJulianDay")), Day)  #345 (line in Coconut source)

        if not _coconut_match_check_3:  #346 (line in Coconut source)
            if _coconut_match_args_len == 3:  #346 (line in Coconut source)
                if _coconut_match_args[0] == DiffTime:  #346 (line in Coconut source)
                    if not _coconut_match_kwargs:  #346 (line in Coconut source)
                        _coconut_match_check_3 = True  #346 (line in Coconut source)
            if _coconut_match_check_3:  #346 (line in Coconut source)

                return _coconut_tail_call_of(_via)(  #346 (line in Coconut source)
                    _Fraction, lambda x: _Fraction(diffTimeToPicoseconds(x), 10**12), secondsToDiffTime)  #347 (line in Coconut source)

        if not _coconut_match_check_3:  #349 (line in Coconut source)
            if _coconut_match_args_len == 3:  #349 (line in Coconut source)
                if _coconut_match_args[0] == NominalDiffTime:  #349 (line in Coconut source)
                    if not _coconut_match_kwargs:  #349 (line in Coconut source)
                        _coconut_match_check_3 = True  #349 (line in Coconut source)
            if _coconut_match_check_3:  #349 (line in Coconut source)

                return _coconut_tail_call_of(_via)(  #349 (line in Coconut source)
                    _Fraction, nominalDiffTimeToSeconds, secondsToNominalDiffTime)  #350 (line in Coconut source)

        if not _coconut_match_check_3:  #352 (line in Coconut source)
            if _coconut_match_args_len == 3:  #352 (line in Coconut source)
                if _coconut_match_args[0] == UniversalTime:  #352 (line in Coconut source)
                    if not _coconut_match_kwargs:  #352 (line in Coconut source)
                        _coconut_match_check_3 = True  #352 (line in Coconut source)
            if _coconut_match_check_3:  #352 (line in Coconut source)

                return _coconut_tail_call_of(_via)(  #352 (line in Coconut source)
                    _Fraction, ((lambda _coconut_obj: _coconut_obj.getModJulianDate) if TYPE_CHECKING else _coconut.operator.attrgetter("getModJulianDate")), UniversalTime)  #353 (line in Coconut source)

        if not _coconut_match_check_3:  #355 (line in Coconut source)
            if _coconut_match_args_len == 3:  #355 (line in Coconut source)
                if _coconut_match_args[0] == AbsoluteTime:  #355 (line in Coconut source)
                    if not _coconut_match_kwargs:  #355 (line in Coconut source)
                        _coconut_match_check_3 = True  #355 (line in Coconut source)
            if _coconut_match_check_3:  #355 (line in Coconut source)

                return _coconut_tail_call_of(_via)(DiffTime, ((lambda _coconut_obj: _coconut_obj.sinceEpoch) if TYPE_CHECKING else _coconut.operator.attrgetter("sinceEpoch")), AbsoluteTime)  #355 (line in Coconut source)

        if not _coconut_match_check_3:  #356 (line in Coconut source)
            if _coconut_match_args_len == 3:  #356 (line in Coconut source)
                if _coconut_match_args[0] == UTCTime:  #356 (line in Coconut source)
                    if not _coconut_match_kwargs:  #356 (line in Coconut source)
                        _coconut_match_check_3 = True  #356 (line in Coconut source)
            if _coconut_match_check_3:  #356 (line in Coconut source)

                return _coconut_tail_call_of(_each)((Day, DiffTime), ident, UTCTime)  #356 (line in Coconut source)

        if not _coconut_match_check_3:  #357 (line in Coconut source)
            if _coconut_match_args_len == 3:  #357 (line in Coconut source)
                if _coconut_match_args[0] == TimeOfDay:  #357 (line in Coconut source)
                    if not _coconut_match_kwargs:  #357 (line in Coconut source)
                        _coconut_match_check_3 = True  #357 (line in Coconut source)
            if _coconut_match_check_3:  #357 (line in Coconut source)

                return _coconut_tail_call_of(_each)(  #357 (line in Coconut source)
                    (Int, Int, Pico),  #358 (line in Coconut source)
                    lambda t: (t.todHour, t.todMin, fromRational(toRational(t.todSec))),  #359 (line in Coconut source)
                    lambda h, m, s: TimeOfDay(int(h), int(m), s))  #360 (line in Coconut source)

        if not _coconut_match_check_3:  #362 (line in Coconut source)
            if _coconut_match_args_len == 3:  #362 (line in Coconut source)
                if _coconut_match_args[0] == TimeZone:  #362 (line in Coconut source)
                    if not _coconut_match_kwargs:  #362 (line in Coconut source)
                        _coconut_match_check_3 = True  #362 (line in Coconut source)
            if _coconut_match_check_3:  #362 (line in Coconut source)

                return _coconut_tail_call_of(_each)(  #362 (line in Coconut source)
                    (Int, bool, str),  #363 (line in Coconut source)
                    ident,  #364 (line in Coconut source)
                    lambda minutes, summer, name: TimeZone(int(minutes), summer, name))  #365 (line in Coconut source)

        if not _coconut_match_check_3:  #367 (line in Coconut source)
            if _coconut_match_args_len == 3:  #367 (line in Coconut source)
                if _coconut_match_args[0] == LocalTime:  #367 (line in Coconut source)
                    if not _coconut_match_kwargs:  #367 (line in Coconut source)
                        _coconut_match_check_3 = True  #367 (line in Coconut source)
            if _coconut_match_check_3:  #367 (line in Coconut source)

                return _coconut_tail_call_of(_each)((Day, TimeOfDay), ident, LocalTime)  #367 (line in Coconut source)

        if not _coconut_match_check_3:  #368 (line in Coconut source)
            if _coconut_match_args_len == 3:  #368 (line in Coconut source)
                if _coconut_match_args[0] == ZonedTime:  #368 (line in Coconut source)
                    if not _coconut_match_kwargs:  #368 (line in Coconut source)
                        _coconut_match_check_3 = True  #368 (line in Coconut source)
            if _coconut_match_check_3:  #368 (line in Coconut source)

                return _coconut_tail_call_of(_each)((LocalTime, TimeZone), ident, ZonedTime)  #368 (line in Coconut source)

        if not _coconut_match_check_3:  #369 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #369 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tp" in _coconut_match_kwargs)):  #369 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #369 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #369 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tp")  #369 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_6  #369 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_7  #369 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_8  #369 (line in Coconut source)
                if not _coconut_match_kwargs:  #369 (line in Coconut source)
                    _coconut_match_check_3 = True  #369 (line in Coconut source)
            if _coconut_match_check_3:  #369 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #369 (line in Coconut source)
                args = _coconut_match_set_name_args  #369 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #369 (line in Coconut source)
                if (hasattr)(origin, "_fields") or _dataclasses.is_dataclass(origin) or _union_variants(origin):  #373 (line in Coconut source)

                    return _coconut_tail_call_of(_data)(origin, args, _constructors(origin), _declared(tp))  #376 (line in Coconut source)
                else:  #373 (line in Coconut source)
                    _coconut_match_check_3 = False  #369 (line in Coconut source)

        if not _coconut_match_check_3:  #377 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #377 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #377 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #377 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #377 (line in Coconut source)
                if not _coconut_match_kwargs:  #377 (line in Coconut source)
                    _coconut_match_check_3 = True  #377 (line in Coconut source)
            if _coconut_match_check_3:  #377 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #377 (line in Coconut source)
                args = _coconut_match_set_name_args  #377 (line in Coconut source)
                if (_is_class)(origin, _abc.Mapping):  #377 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(  #377 (line in Coconut source)
                        T.List[T.Tuple[_arg(args, 0), _arg(args, 1)]],  #378 (line in Coconut source)
                        lambda x: sorted(x.items(), key=_fst),  #379 (line in Coconut source)
                        frozendict)  #380 (line in Coconut source)
                else:  #377 (line in Coconut source)
                    _coconut_match_check_3 = False  #377 (line in Coconut source)

        if not _coconut_match_check_3:  #382 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #382 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #382 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #382 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #382 (line in Coconut source)
                if not _coconut_match_kwargs:  #382 (line in Coconut source)
                    _coconut_match_check_3 = True  #382 (line in Coconut source)
            if _coconut_match_check_3:  #382 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #382 (line in Coconut source)
                args = _coconut_match_set_name_args  #382 (line in Coconut source)
                if (_is_class)(origin, _abc.Set):  #382 (line in Coconut source)

                    return _coconut_tail_call_of(_via)(T.List[_arg(args, 0)], sorted, frozenset)  #383 (line in Coconut source)
                else:  #382 (line in Coconut source)
                    _coconut_match_check_3 = False  #382 (line in Coconut source)

        if not _coconut_match_check_3:  #384 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #384 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #384 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #384 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #384 (line in Coconut source)
                if not _coconut_match_kwargs:  #384 (line in Coconut source)
                    _coconut_match_check_3 = True  #384 (line in Coconut source)
            if _coconut_match_check_3:  #384 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #384 (line in Coconut source)
                args = _coconut_match_set_name_args  #384 (line in Coconut source)
                if (_is_class)(origin, (list, _abc.Sequence)) or origin is _abc.Iterable:  #388 (line in Coconut source)

                    return _coconut_tail_call_of(_many)(_arg(args, 0), ident, ident)  #390 (line in Coconut source)
                else:  #388 (line in Coconut source)
                    _coconut_match_check_3 = False  #384 (line in Coconut source)

        if not _coconut_match_check_3:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #391 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #391 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #391 (line in Coconut source)
                if not _coconut_match_kwargs:  #391 (line in Coconut source)
                    _coconut_match_check_3 = True  #391 (line in Coconut source)
            if _coconut_match_check_3:  #391 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #391 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("SafeCopy", origin)  #391 (line in Coconut source)



        if _coconut_match_check_3 is False:  #300 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _body_of', _coconut_match_args, _coconut_match_kwargs)  #300 (line in Coconut source)




if TYPE_CHECKING:  #394 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    def _put_maybe(tp: T.Any, x: Maybe[T.Any]) -> Put:  #394 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #394 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #394 (line in Coconut source)
                pass  #394 (line in Coconut source)
            else:  #394 (line in Coconut source)
                _coconut.match_must_be_total(x)  #394 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #396 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #397 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #396 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #396 (line in Coconut source)
            return _S.put(False)  #396 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #397 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #397 (line in Coconut source)
            return (_then)(_S.put(True), safePut(_coconut_case_x_2, tp))  #397 (line in Coconut source)


        raise _coconut.NotImplementedError  #394 (line in Coconut source)
else:  #394 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    @_coconut_match_params('2 tp, x', {"tp": 'T.Any', "x": 'Maybe[T.Any]', "return": 'Put'})  #394 (line in Coconut source)
    def _put_maybe(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #394 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #394 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #394 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #394 (line in Coconut source)
        if not _coconut_match_check_4:  #396 (line in Coconut source)
            if _coconut_match_args_len == 2:  #396 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #396 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #396 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #396 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_4 = True  #396 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #396 (line in Coconut source)
                        _coconut_match_check_4 = None  #396 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Nothing, 'Nothing', 0, ())  #396 (line in Coconut source)
            if _coconut_match_check_4:  #396 (line in Coconut source)

                return _coconut_tail_call_of(_S.put)(False)  #396 (line in Coconut source)

        if not _coconut_match_check_4:  #397 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #397 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #397 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #397 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #397 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #397 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #397 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12[0]  #397 (line in Coconut source)
                        if not _coconut_match_kwargs:  #397 (line in Coconut source)
                            _coconut_match_check_4 = True  #397 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #397 (line in Coconut source)
                        _coconut_match_check_4 = None  #397 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, Just, 'Just', 1, ())  #397 (line in Coconut source)
            if _coconut_match_check_4:  #397 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #397 (line in Coconut source)
                x = _coconut_match_set_name_x  #397 (line in Coconut source)

                return _coconut_tail_call_of((_then))(_S.put(True), safePut(x, tp))  #397 (line in Coconut source)



        if not _coconut_match_check_4:  #394 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_maybe', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #394 (line in Coconut source)




if TYPE_CHECKING:  #400 (line in Coconut source)
    @_coconut_tco  #400 (line in Coconut source)
    def _put_either(args: _coconut.typing.Sequence[T.Any], x: Either[T.Any, T.Any]) -> Put:  #400 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #400 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #400 (line in Coconut source)
                pass  #400 (line in Coconut source)
            else:  #400 (line in Coconut source)
                _coconut.match_must_be_total(x)  #400 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #402 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #402 (line in Coconut source)
            return (_then)(_S.put(False), safePut(_coconut_case_x_3, _arg(args, 0)))  #402 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #403 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #403 (line in Coconut source)
            return (_then)(_S.put(True), safePut(_coconut_case_x_4, _arg(args, 1)))  #403 (line in Coconut source)


        # Data types:


        raise _coconut.NotImplementedError  #400 (line in Coconut source)
else:  #400 (line in Coconut source)
    @_coconut_tco  #400 (line in Coconut source)
    @_coconut_match_params('2 args, x', {"args": '_coconut.typing.Sequence[T.Any]', "x": 'Either[T.Any, T.Any]', "return": 'Put'})  #400 (line in Coconut source)
    def _put_either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #400 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #400 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #400 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #400 (line in Coconut source)
        if not _coconut_match_check_5:  #402 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("args" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[0]  #402 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #402 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #402 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Left, 'Left', 1)  # type: _coconut_matched_fields  #402 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #402 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #402 (line in Coconut source)
                        if not _coconut_match_kwargs:  #402 (line in Coconut source)
                            _coconut_match_check_5 = True  #402 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #402 (line in Coconut source)
                        _coconut_match_check_5 = None  #402 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, Left, 'Left', 1, ())  #402 (line in Coconut source)
            if _coconut_match_check_5:  #402 (line in Coconut source)
                args = _coconut_match_set_name_args  #402 (line in Coconut source)
                x = _coconut_match_set_name_x  #402 (line in Coconut source)

                return _coconut_tail_call_of((_then))(_S.put(False), safePut(x, _arg(args, 0)))  #402 (line in Coconut source)

        if not _coconut_match_check_5:  #403 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("args" not in _coconut_match_kwargs):  #403 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[0]  #403 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #403 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #403 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, Right, 'Right', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #403 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_16[0]  #403 (line in Coconut source)
                        if not _coconut_match_kwargs:  #403 (line in Coconut source)
                            _coconut_match_check_5 = True  #403 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #403 (line in Coconut source)
                        _coconut_match_check_5 = None  #403 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, Right, 'Right', 1, ())  #403 (line in Coconut source)
            if _coconut_match_check_5:  #403 (line in Coconut source)
                args = _coconut_match_set_name_args  #403 (line in Coconut source)
                x = _coconut_match_set_name_x  #403 (line in Coconut source)

                return _coconut_tail_call_of((_then))(_S.put(True), safePut(x, _arg(args, 1)))  #403 (line in Coconut source)






        if not _coconut_match_check_5:  #400 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _put_either', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_1)  #400 (line in Coconut source)




def _constructors(cls: T.Any) -> T.Tuple[T.Any, ...]:  #409 (line in Coconut source)
    """A union's constructors, given it or one of them, or just the type itself."""  #410 (line in Coconut source)
    return _union_variants((cls if (__coconut_none_coalesce_1__ := _union_of(cls)) is None else __coconut_none_coalesce_1__)) or (cls,)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructors)  #409 (line in Coconut source)


def _data(  #414 (line in Coconut source)
    owner: T.Any,  #415 (line in Coconut source)
    args: T.Tuple[T.Any, ...],  #416 (line in Coconut source)
    cons: _coconut.typing.Sequence[T.Any],  #417 (line in Coconut source)
    declared: _Declared  #418 (line in Coconut source)
    ) -> _Body:  #419 (line in Coconut source)
    _coconut_where_tagged_0 = declared.tagged or len(cons) > 1  #421 (line in Coconut source)

    def _coconut_where_types_of_0(con: T.Any) -> T.Tuple[T.Any, ...]:  #423 (line in Coconut source)
        return tuple(  #423 (line in Coconut source)
            field_types(con, args, owner).values())  #424 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_types_of_0, None, lambda: {"T": lambda: T})  #423 (line in Coconut source)


    @_coconut_tco  #427 (line in Coconut source)
    def _coconut_where_put_0(x: T.Any) -> Put:  #427 (line in Coconut source)
        con = type(x)  #428 (line in Coconut source)
        fields = [getattr(x, name) for name in field_names(con)]  #429 (line in Coconut source)
        tag: Put = putWord8(cons.index(con)) if _coconut_where_tagged_0 else PutM.__mempty__()  #430 (line in Coconut source)
        return _coconut_tail_call_of((_then))(tag, _put_fields(declared.together, _coconut_where_types_of_0(con), fields))  #431 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_put_0, None, lambda: {"T": lambda: T, "Put": lambda: Put})  #427 (line in Coconut source)


    @_coconut_tco  #433 (line in Coconut source)
    def _coconut_where_get_0() -> Get[T.Any]:  #433 (line in Coconut source)
        return _coconut_tail_call_of(label)(  #433 (line in Coconut source)
            f"{errorTypeName(owner)}:",  #434 (line in Coconut source)
            getWord8.__bind__(lambda tag:  #435 (line in Coconut source)
                _get_fields(declared.together, cons[tag], _coconut_where_types_of_0(cons[tag]))  #436 (line in Coconut source)
                if tag < len(cons)  #437 (line in Coconut source)
                else Get.__fail__(  #438 (line in Coconut source)
                    f'Could not identify tag "{tag}" for type "{errorTypeName(owner)}" that has only '  #439 (line in Coconut source)
                    + f"{len(cons)} constructors.  Maybe your data is corrupted?"))  #440 (line in Coconut source)
            if  #443 (line in Coconut source)
            _coconut_where_tagged_0 else _get_fields(declared.together, cons[0], _coconut_where_types_of_0(cons[0])))  #444 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_get_0, None, lambda: {"Get": lambda: Get, "T": lambda: T})  #433 (line in Coconut source)


    return _Body(_coconut_where_put_0, _coconut_where_get_0)  #420 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_data)  #414 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def _put_fields(together: bool, tps: _coconut.typing.Sequence[T.Any], xs: _coconut.typing.Sequence[T.Any]) -> Put:  #448 (line in Coconut source)
    _coconut_where_known_0 = [_known(tp, [x,]) for tp, x in zip(tps, xs)]  #453 (line in Coconut source)


    if not together:  #449 (line in Coconut source)
        return _coconut_tail_call_of(_put_all)(map(safePut, xs, tps))  #449 (line in Coconut source)
    return _coconut_tail_call_of((_then))(_put_all(  #451 (line in Coconut source)
        map(_put_version, _distinct(_coconut_where_known_0))),  #450 (line in Coconut source)
        _put_all((_body(tp).put(x) for tp, x in zip(_coconut_where_known_0, xs))))  #451 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_fields)  #448 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def _get_fields(together: bool, con: T.Any, tps: _coconut.typing.Sequence[T.Any]) -> Get[T.Any]:  #456 (line in Coconut source)
    _coconut_where_distinct_0 = _distinct(tps)  #462 (line in Coconut source)


    if not together:  #457 (line in Coconut source)
        return _coconut_tail_call_of(_in_turn(map(safeGet, tps)).__fmap__)(lambda xs: con(*xs))  #457 (line in Coconut source)
    return _coconut_tail_call_of(_in_turn(map(getSafeGet, _coconut_where_distinct_0))  #458 (line in Coconut source)
        .__bind__(lambda ms: _in_turn((ms[_coconut_where_distinct_0.index(tp)] for tp in tps))).__fmap__)(lambda xs: con(*xs))  #459 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_fields)  #456 (line in Coconut source)


def _distinct(tps: _coconut.typing.Iterable[T.Any]) -> T.List[T.Any]:  #465 (line in Coconut source)
    return list(dict.fromkeys(tps))  #465 (line in Coconut source)


# Versions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_distinct)  #465 (line in Coconut source)


@_coconut_tco  #471 (line in Coconut source)
def errorTypeName(tp: T.Any) -> str:  #471 (line in Coconut source)
    """
    errorTypeName :: SafeCopy a => Proxy a -> String
    -- what a type is called in errors
    """  #475 (line in Coconut source)
    _coconut_where_origin_1 = _origin(tp)  #477 (line in Coconut source)


    return _coconut_tail_call_of(getattr)(_coconut_where_origin_1, "__qualname__", str(_coconut_where_origin_1))  #476 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(errorTypeName)  #471 (line in Coconut source)


def _older(tp: T.Any, source: T.Any) -> T.Any:  #480 (line in Coconut source)
    """The type that a type migrates from, which has the same arguments if it's as generic."""  #481 (line in Coconut source)
    _coconut_where___0, _coconut_where_args_1 = type_parts(tp)  #485 (line in Coconut source)


    return source[_coconut_where_args_1] if (  #482 (line in Coconut source)
        _coconut_where_args_1 and getattr(source, "__parameters__", ()) and T.get_origin(source) is None  #483 (line in Coconut source)
        ) else source  #484 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_older)  #480 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def _versions(tp: T.Any, kind: Kind, forward: bool=True) -> T.List[int]:  #488 (line in Coconut source)
    """The version of a type, and of those that it can migrate from."""  #489 (line in Coconut source)
    while True:  #488 (line in Coconut source)
        _coconut_case_match_to_0 = kind  #489 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #491 (line in Coconut source)
        if TYPE_CHECKING:  #491 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #491 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Primitive):  #491 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Primitive and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, _Primitive, '_Primitive', 0)  #491 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #491 (line in Coconut source)
                _coconut_case_match_check_0 = True  #491 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #491 (line in Coconut source)
            return []  #492 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #493 (line in Coconut source)
            if TYPE_CHECKING:  #493 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #493 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Base):  #493 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Base and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, _Base, '_Base', 0)  #493 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #493 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #493 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #493 (line in Coconut source)
                return [_declared(tp).version,]  #494 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #495 (line in Coconut source)
            if TYPE_CHECKING:  #495 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #495 (line in Coconut source)
                _coconut_match_set_name_source = _coconut.unmatched  #495 (line in Coconut source)
                source = _coconut.unmatched  #495 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Extends):  #495 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Extends and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, _Extends, '_Extends', 2)  #495 (line in Coconut source)
                if _coconut_match_temp_19 is not None:  #495 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_19[0]  #495 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #495 (line in Coconut source)
            if _coconut_case_match_check_0:  #495 (line in Coconut source)
                source = _coconut_match_set_name_source  #495 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #495 (line in Coconut source)
                older = _older(tp, source)  #496 (line in Coconut source)
                return [  #497 (line in Coconut source)
                    _declared(tp).version,  #498 (line in Coconut source)
                    *_versions(older, _declared(older).kind, False)]  #499 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #501 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #501 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #501 (line in Coconut source)
                _coconut_match_set_name_newer = _coconut.unmatched  #501 (line in Coconut source)
                inner = _coconut.unmatched  #501 (line in Coconut source)
                newer = _coconut.unmatched  #501 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Extended):  #501 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Extended and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, _Extended, '_Extended', 3)  #501 (line in Coconut source)
                if _coconut_match_temp_20 is not None:  #501 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_20[0]  #501 (line in Coconut source)
                    _coconut_match_set_name_newer = _coconut_match_temp_20[1]  #501 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #501 (line in Coconut source)
            if _coconut_case_match_check_0:  #501 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #501 (line in Coconut source)
                newer = _coconut_match_set_name_newer  #501 (line in Coconut source)
            if _coconut_case_match_check_0 and not (forward):  #501 (line in Coconut source)
                _coconut_case_match_check_0 = False  #501 (line in Coconut source)

            if _coconut_case_match_check_0 is True:  #501 (line in Coconut source)
                if TYPE_CHECKING:  #501 (line in Coconut source)
                    assert forward  #501 (line in Coconut source)
                later = _older(tp, newer())  #502 (line in Coconut source)
                return [  #503 (line in Coconut source)
                    _declared(later).version,  #504 (line in Coconut source)
                    *_versions(tp, inner, False)]  #505 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #507 (line in Coconut source)
            if TYPE_CHECKING:  #507 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #507 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #507 (line in Coconut source)
                inner = _coconut.unmatched  #507 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Extended):  #507 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Extended and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, _Extended, '_Extended', 3)  #507 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #507 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_21[0]  #507 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #507 (line in Coconut source)
            if _coconut_case_match_check_0:  #507 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #507 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #507 (line in Coconut source)
                try:  #508 (line in Coconut source)
                    _coconut_tre_check_0 = _versions is _coconut_recursive_func_0  #508 (line in Coconut source)
                except _coconut.NameError:  #508 (line in Coconut source)
                    _coconut_tre_check_0 = False  #508 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #508 (line in Coconut source)
                    (tp, kind, forward,) = (tp, inner, False,)  #508 (line in Coconut source)
                    continue  #508 (line in Coconut source)
                else:  #508 (line in Coconut source)
                    return _coconut_tail_call_of(_versions)(tp, inner, False)  #508 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #490 (line in Coconut source)
            if TYPE_CHECKING:  #490 (line in Coconut source)
                inner = _coconut_sentinel  #490 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #490 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _Primitive) or _coconut.isinstance(_coconut_case_match_to_0, _Base) or _coconut.isinstance(_coconut_case_match_to_0, _Extends) or _coconut.isinstance(_coconut_case_match_to_0, _Extended):  #490 (line in Coconut source)
                    _coconut.match_already_handled()  #490 (line in Coconut source)
                else:  #490 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #490 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #490 (line in Coconut source)
                assert not _coconut.isinstance(kind, (_Primitive, _Base, _Extends, _Extended))  #490 (line in Coconut source)
        return None  #488 (line in Coconut source)
_coconut_recursive_func_0 = _versions  #488 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_versions)  #488 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def _extends_primitive(tp: T.Any, kind: Kind) -> bool:  #511 (line in Coconut source)
    while True:  #511 (line in Coconut source)
        _coconut_case_match_to_1 = kind  #512 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #513 (line in Coconut source)
        if TYPE_CHECKING:  #513 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #513 (line in Coconut source)
        _coconut_case_match_check_1 = True  #513 (line in Coconut source)
        if _coconut_case_match_check_1:  #513 (line in Coconut source)
            _coconut_case_match_check_1 = False  #513 (line in Coconut source)
            if not _coconut_case_match_check_1:  #513 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _Primitive):  #513 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Primitive and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _Primitive, '_Primitive', 0)  #513 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #513 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #513 (line in Coconut source)

            if not _coconut_case_match_check_1:  #513 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _Base):  #513 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Base and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _Base, '_Base', 0)  #513 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #513 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #513 (line in Coconut source)

        if _coconut_case_match_check_1 is True:  #513 (line in Coconut source)
            return False  #514 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #515 (line in Coconut source)
            if TYPE_CHECKING:  #515 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #515 (line in Coconut source)
                _coconut_match_set_name_source = _coconut.unmatched  #515 (line in Coconut source)
                source = _coconut.unmatched  #515 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Extends):  #515 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Extends and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Extends, '_Extends', 2)  #515 (line in Coconut source)
                if _coconut_match_temp_24 is not None:  #515 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_24[0]  #515 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #515 (line in Coconut source)
            if _coconut_case_match_check_1:  #515 (line in Coconut source)
                source = _coconut_match_set_name_source  #515 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #515 (line in Coconut source)
                older = _older(tp, source)  #516 (line in Coconut source)
                if TYPE_CHECKING:  #517 (line in Coconut source)
                    return ((_coconut.isinstance)(_declared(older).kind, _Primitive)  #518 (line in Coconut source)
                        or _extends_primitive(older, _declared(older).kind))  #519 (line in Coconut source)
                else:  #518 (line in Coconut source)
                    _coconut_tail_operand_0 = (_coconut.isinstance)(_declared(older).kind, _Primitive)  #518 (line in Coconut source)
                    if _coconut_tail_operand_0:  #519 (line in Coconut source)
                        return _coconut_tail_operand_0  #519 (line in Coconut source)
                    try:  #519 (line in Coconut source)
                        _coconut_tre_check_0 = _extends_primitive is _coconut_recursive_func_1  #519 (line in Coconut source)
                    except _coconut.NameError:  #519 (line in Coconut source)
                        _coconut_tre_check_0 = False  #519 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #519 (line in Coconut source)
                        (tp, kind,) = (older, _declared(older).kind,)  #519 (line in Coconut source)
                        continue  #519 (line in Coconut source)
                    else:  #519 (line in Coconut source)
                        return _coconut_tail_call_of(_extends_primitive)(older, _declared(older).kind)  #519 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #521 (line in Coconut source)
            if TYPE_CHECKING:  #521 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #521 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #521 (line in Coconut source)
                inner = _coconut.unmatched  #521 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Extended):  #521 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Extended and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _Extended, '_Extended', 3)  #521 (line in Coconut source)
                if _coconut_match_temp_25 is not None:  #521 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_25[0]  #521 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #521 (line in Coconut source)
            if _coconut_case_match_check_1:  #521 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #521 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #521 (line in Coconut source)
                try:  #522 (line in Coconut source)
                    _coconut_tre_check_0 = _extends_primitive is _coconut_recursive_func_1  #522 (line in Coconut source)
                except _coconut.NameError:  #522 (line in Coconut source)
                    _coconut_tre_check_0 = False  #522 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #522 (line in Coconut source)
                    (tp, kind,) = (tp, inner,)  #522 (line in Coconut source)
                    continue  #522 (line in Coconut source)
                else:  #522 (line in Coconut source)
                    return _coconut_tail_call_of(_extends_primitive)(tp, inner)  #522 (line in Coconut source)



        if _coconut_case_match_check_1 is False:  #512 (line in Coconut source)
            if TYPE_CHECKING:  #512 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #512 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _Primitive) or _coconut.isinstance(_coconut_case_match_to_1, _Base) or _coconut.isinstance(_coconut_case_match_to_1, _Extends) or _coconut.isinstance(_coconut_case_match_to_1, _Extended):  #512 (line in Coconut source)
                    _coconut.match_already_handled()  #512 (line in Coconut source)
                else:  #512 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #512 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #512 (line in Coconut source)
                assert not _coconut.isinstance(kind, (_Primitive, _Base, _Extends, _Extended))  #512 (line in Coconut source)
        return None  #511 (line in Coconut source)
_coconut_recursive_func_1 = _extends_primitive  #511 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extends_primitive)  #511 (line in Coconut source)


@memoize(1024)  #525 (line in Coconut source)
@_coconut_lazy_annotated  #526 (line in Coconut source)
def _inconsistency(tp: T.Any) -> _coconut.typing.Optional[str]:  #526 (line in Coconut source)
    """What's wrong with the versions of a type, if anything."""  #527 (line in Coconut source)
    kind = _declared(tp).kind  #528 (line in Coconut source)
    if (_coconut.isinstance)(kind, (_Primitive, _Base)):  #529 (line in Coconut source)
        return None  #530 (line in Coconut source)
    versions = _versions(tp, kind)  #531 (line in Coconut source)
    if len(frozenset(versions)) < len(versions):  #532 (line in Coconut source)
        return f"Duplicate version tags for {errorTypeName(tp)}: {versions}"  #533 (line in Coconut source)
    if _extends_primitive(tp, kind):  #534 (line in Coconut source)
        return "Primitive types cannot be extended as they have no version tag."  #535 (line in Coconut source)
    return None  #536 (line in Coconut source)



@_coconut_tco  #539 (line in Coconut source)
def _reader(  #539 (line in Coconut source)
    tp: T.Any,  #540 (line in Coconut source)
    version: int,  #541 (line in Coconut source)
    kind: Kind,  #542 (line in Coconut source)
    forward: bool=False  #543 (line in Coconut source)
    ) -> Either[str, Get[T.Any]]:  #544 (line in Coconut source)
    """What reads a tp from what a version of it wrote."""  #545 (line in Coconut source)
    def _coconut_mock_0(tp, version, kind, forward=_coconut_sentinel):  # type: (...) -> _coconut.typing.Any  #539 (line in Coconut source)
        if forward is _coconut_sentinel: forward = _coconut_recursive_func_2._coconut_tco_func.__defaults__[0]  # type: ignore  #539 (line in Coconut source)
        return (tp,  #540 (line in Coconut source)
            version,  #541 (line in Coconut source)
            kind,  #542 (line in Coconut source)
            forward,)  #543 (line in Coconut source)
    while True:  #539 (line in Coconut source)
        if _declared(tp).version == version:  #546 (line in Coconut source)
            return _coconut_tail_call_of(Right)(_body(tp).get())  #547 (line in Coconut source)
        not_found = Left(  #548 (line in Coconut source)
            f"safecopy: {errorTypeName(tp)}: Cannot find getter associated with this version number: "  #549 (line in Coconut source)
            + f"Version {{unVersion = {version}}}")  #550 (line in Coconut source)
        _coconut_case_match_to_2 = kind  #552 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #553 (line in Coconut source)
        if TYPE_CHECKING:  #553 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #553 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Primitive):  #553 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Primitive and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, _Primitive, '_Primitive', 0)  #553 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #553 (line in Coconut source)
                _coconut_case_match_check_2 = True  #553 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #553 (line in Coconut source)
            return _coconut_tail_call_of(Left)(  #554 (line in Coconut source)
                f"safecopy: {errorTypeName(tp)}: Cannot migrate from primitive types.")  #555 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #557 (line in Coconut source)
            if TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #557 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Base):  #557 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Base and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, _Base, '_Base', 0)  #557 (line in Coconut source)
                if _coconut_match_temp_27 is not None:  #557 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #557 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #557 (line in Coconut source)
                return not_found  #558 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #559 (line in Coconut source)
            if TYPE_CHECKING:  #559 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #559 (line in Coconut source)
                _coconut_match_set_name_source = _coconut.unmatched  #559 (line in Coconut source)
                _coconut_match_set_name_migrate = _coconut.unmatched  #559 (line in Coconut source)
                source = _coconut.unmatched  #559 (line in Coconut source)
                migrate = _coconut.unmatched  #559 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Extends):  #559 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Extends and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, _Extends, '_Extends', 2)  #559 (line in Coconut source)
                if _coconut_match_temp_28 is not None:  #559 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_28[0]  #559 (line in Coconut source)
                    _coconut_match_set_name_migrate = _coconut_match_temp_28[1]  #559 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #559 (line in Coconut source)
            if _coconut_case_match_check_2:  #559 (line in Coconut source)
                source = _coconut_match_set_name_source  #559 (line in Coconut source)
                migrate = _coconut_match_set_name_migrate  #559 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #559 (line in Coconut source)
                older = _older(tp, source)  #560 (line in Coconut source)
                return _coconut_tail_call_of(_reader(older, version, _declared(older).kind, forward).__fmap__)(  #561 (line in Coconut source)
                    _coconut.operator.methodcaller("__fmap__", migrate))  #562 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #564 (line in Coconut source)
            if TYPE_CHECKING:  #564 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #564 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #564 (line in Coconut source)
                _coconut_match_set_name_newer = _coconut.unmatched  #564 (line in Coconut source)
                _coconut_match_set_name_migrate = _coconut.unmatched  #564 (line in Coconut source)
                inner = _coconut.unmatched  #564 (line in Coconut source)
                newer = _coconut.unmatched  #564 (line in Coconut source)
                migrate = _coconut.unmatched  #564 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Extended):  #564 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Extended and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _Extended, '_Extended', 3)  #564 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #564 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_29[0]  #564 (line in Coconut source)
                    _coconut_match_set_name_newer = _coconut_match_temp_29[1]  #564 (line in Coconut source)
                    _coconut_match_set_name_migrate = _coconut_match_temp_29[2]  #564 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #564 (line in Coconut source)
            if _coconut_case_match_check_2:  #564 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #564 (line in Coconut source)
                newer = _coconut_match_set_name_newer  #564 (line in Coconut source)
                migrate = _coconut_match_set_name_migrate  #564 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #564 (line in Coconut source)
                if forward:  #565 (line in Coconut source)
                    return not_found  #566 (line in Coconut source)
                later = _older(tp, newer())  #567 (line in Coconut source)
                found = _reader(later, version, _declared(later).kind, True)  #568 (line in Coconut source)
                if (isinstance)(found, Right):  #571 (line in Coconut source)
                    return _coconut_tail_call_of(found.__fmap__)(_coconut.operator.methodcaller("__fmap__", migrate))  #570 (line in Coconut source)
                try:  #572 (line in Coconut source)
                    _coconut_tre_check_0 = _reader is _coconut_recursive_func_2  #572 (line in Coconut source)
                except _coconut.NameError:  #572 (line in Coconut source)
                    _coconut_tre_check_0 = False  #572 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #572 (line in Coconut source)
                    (tp, version, kind, forward,) = _coconut_mock_0(tp, version, inner)  #572 (line in Coconut source)
                    continue  #572 (line in Coconut source)
                else:  #572 (line in Coconut source)
                    return _coconut_tail_call_of(_reader)(tp, version, inner)  #572 (line in Coconut source)



        if _coconut_case_match_check_2 is False:  #552 (line in Coconut source)
            if TYPE_CHECKING:  #552 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #552 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _Primitive) or _coconut.isinstance(_coconut_case_match_to_2, _Base) or _coconut.isinstance(_coconut_case_match_to_2, _Extends) or _coconut.isinstance(_coconut_case_match_to_2, _Extended):  #552 (line in Coconut source)
                    _coconut.match_already_handled()  #552 (line in Coconut source)
                else:  #552 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #552 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #552 (line in Coconut source)
                assert not _coconut.isinstance(kind, (_Primitive, _Base, _Extends, _Extended))  #552 (line in Coconut source)
        return None  #539 (line in Coconut source)
_coconut_recursive_func_2 = _reader  #539 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reader)  #539 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def _put_version(tp: T.Any) -> Put:  #576 (line in Coconut source)
    problem = _inconsistency(tp)  #577 (line in Coconut source)
    if problem is not None:  #578 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"SafeCopy: {problem}")  #579 (line in Coconut source)
    declared = _declared(tp)  #580 (line in Coconut source)
    if (_coconut.isinstance)(declared.kind, _Primitive):  #583 (line in Coconut source)
        return _coconut_tail_call_of(PutM.__mempty__)()  #582 (line in Coconut source)
    return _coconut_tail_call_of(putInt32be)(declared.version)  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_version)  #576 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def getSafePut(tp: T.Any) -> PutM[_coconut.typing.Callable[[T.Any], Put]]:  #588 (line in Coconut source)
    """
    getSafePut :: SafeCopy a => PutM (a -> Put)
    -- writes the version of a type, and gives what writes the values, for
    --  writing many of them but the version just once
    """  #593 (line in Coconut source)
    return _coconut_tail_call_of(_put_version(tp).__fmap__)(const(_body(tp).put))  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSafePut)  #588 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def safePut(x: T.Any, tp: T.Any=T.Any) -> Put:  #597 (line in Coconut source)
    """
    safePut :: SafeCopy a => a -> Put
    -- writes a value, after the version of its type. The type can be given
    --  if it isn't clear from the value (as an empty list's isn't).
    """  #602 (line in Coconut source)
    _coconut_where_known_1 = _known(tp, [x,])  #604 (line in Coconut source)


    return _coconut_tail_call_of((_then))(_put_version(_coconut_where_known_1), _body(_coconut_where_known_1).put(x))  #603 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(safePut)  #597 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #607 (line in Coconut source)

@_coconut_tco  #611 (line in Coconut source)
def getSafeGet(tp: TypeForm[_coconut_typevar_A_3]) -> Get[Get[_coconut_typevar_A_3]]:  #607 (line in Coconut source)
    """
    getSafeGet :: SafeCopy a => Get (Get a)
    -- reads the version of a type, and gives what reads the values
    """  #611 (line in Coconut source)
    problem = _inconsistency(tp)  #612 (line in Coconut source)
    if problem is not None:  #613 (line in Coconut source)
        return _coconut_tail_call_of(Get.__fail__)(problem)  #614 (line in Coconut source)
    kind = _declared(tp).kind  #615 (line in Coconut source)
    if (_coconut.isinstance)(kind, _Primitive):  #616 (line in Coconut source)
        return _coconut_tail_call_of(Get.__pure__)(_body(tp).get())  #617 (line in Coconut source)
    return _coconut_tail_call_of(getInt32be.__bind__)(  #618 (line in Coconut source)
        lambda version: either(Get.__fail__, Get.__pure__, _reader(tp, version, kind)))  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSafeGet)  #607 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #623 (line in Coconut source)

@_coconut_tco  #628 (line in Coconut source)
def safeGet(tp: TypeForm[_coconut_typevar_A_4]) -> Get[_coconut_typevar_A_4]:  #623 (line in Coconut source)
    """
    safeGet :: SafeCopy a => Get a
    -- reads a tp, from what it or any version of it that it can migrate from
    --  wrote
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(getSafeGet(tp).__bind__)(ident)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(safeGet)  #623 (line in Coconut source)


class _coconut_union_AnyProfile(_coconut.union_base):  #632 (line in Coconut source)
    """data Profile a = PrimitiveProfile | InvalidProfile String | Profile {profileCurrentVersion :: Int32, profileSupportedVersions :: [Int32]}"""  #633 (line in Coconut source)
    __slots__ = ()  #632 (line in Coconut source)
    if TYPE_CHECKING:  #632 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PrimitiveProfile], _coconut.typing.Type[InvalidProfile], _coconut.typing.Type[Profile]], ...]]'  #632 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyProfile]]'  #632 (line in Coconut source)
    else:  #632 (line in Coconut source)
        _coconut_union_variants = ('PrimitiveProfile', 'InvalidProfile', 'Profile')  #632 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyProfile = _coconut.class_named(_coconut_py_str('AnyProfile'))(_coconut_union_AnyProfile)  #632 (line in Coconut source)
class PrimitiveProfile(_coconut_union_AnyProfile, _coconut.collections.namedtuple("PrimitiveProfile", ()), _coconut.union_variant):  #634 (line in Coconut source)
    __slots__ = ()  #634 (line in Coconut source)
    _coconut_is_data = True  #634 (line in Coconut source)
    __match_args__ = ()  #634 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #634 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #634 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #634 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #634 (line in Coconut source)
    def __eq__(self, other):  #634 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #634 (line in Coconut source)
    def __hash__(self):  #634 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #634 (line in Coconut source)
    if not TYPE_CHECKING:  #634 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #634 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #634 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #634 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #634 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #634 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #634 (line in Coconut source)

class InvalidProfile(_coconut_union_AnyProfile, _coconut.NamedTuple("InvalidProfile", [("message", 'str')]), _coconut.union_variant):  #635 (line in Coconut source)
    __slots__ = ()  #635 (line in Coconut source)
    _coconut_is_data = True  #635 (line in Coconut source)
    __match_args__ = ('message',)  #635 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #635 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #635 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #635 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #635 (line in Coconut source)
    def __eq__(self, other):  #635 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #635 (line in Coconut source)
    def __hash__(self):  #635 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #635 (line in Coconut source)
    if not TYPE_CHECKING:  #635 (line in Coconut source)
        message: str  #635 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #635 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #635 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #635 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #635 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #635 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #635 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #635 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #635 (line in Coconut source)

class Profile(_coconut_union_AnyProfile, _coconut.NamedTuple("Profile", [("profileCurrentVersion", 'int'), ("profileSupportedVersions", 'T.List[int]')]), _coconut.union_variant):  #637 (line in Coconut source)
    __slots__ = ()  #637 (line in Coconut source)
    _coconut_is_data = True  #637 (line in Coconut source)
    __match_args__ = ('profileCurrentVersion', 'profileSupportedVersions')  #637 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #637 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #637 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #637 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #637 (line in Coconut source)
    def __eq__(self, other):  #637 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #637 (line in Coconut source)
    def __hash__(self):  #637 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #637 (line in Coconut source)
    if not TYPE_CHECKING:  #637 (line in Coconut source)
        profileCurrentVersion: int  #637 (line in Coconut source)
        profileSupportedVersions: T.List[int]  #637 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #637 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #637 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #637 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #637 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #637 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (profileCurrentVersion, profileSupportedVersions,) = _coconut.data_field_getters(2)  #637 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #637 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('profileCurrentVersion', 'profileSupportedVersions'))  #637 (line in Coconut source)


if TYPE_CHECKING:  #632 (line in Coconut source)
    AnyProfile: _coconut.typing.TypeAlias = PrimitiveProfile | InvalidProfile | Profile  #632 (line in Coconut source)
else:  #632 (line in Coconut source)
    _coconut_union_AnyProfile.__union_variants__ = (PrimitiveProfile, InvalidProfile, Profile)  #632 (line in Coconut source)
    _coconut_union_AnyProfile.__union__ = _coconut_union_AnyProfile  #632 (line in Coconut source)
    AnyProfile = _coconut_union_AnyProfile  #632 (line in Coconut source)

def objectProfile(tp: T.Any) -> AnyProfile:  #643 (line in Coconut source)
    """
    objectProfile :: SafeCopy a => Profile a
    -- the version of a type, and all those that can be read
    """  #647 (line in Coconut source)
    declared = _declared(tp)  #648 (line in Coconut source)
    problem = _inconsistency(tp)  #649 (line in Coconut source)
    return (  #650 (line in Coconut source)
        InvalidProfile(problem)  #651 (line in Coconut source)
        if problem is not None  #652 (line in Coconut source)
        else PrimitiveProfile()  #653 (line in Coconut source)
        if (_coconut.isinstance)(declared.kind, _Primitive)  #654 (line in Coconut source)
        else Profile(declared.version, _versions(tp, declared.kind)))  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(objectProfile)  #643 (line in Coconut source)


__all__ = [  #659 (line in Coconut source)
    "Kind",  #660 (line in Coconut source)
    "base",  #661 (line in Coconut source)
    "primitive",  #662 (line in Coconut source)
    "extension",  #663 (line in Coconut source)
    "extended_base",  #664 (line in Coconut source)
    "extended_extension",  #665 (line in Coconut source)
    "SafeCopy",  #666 (line in Coconut source)
    "deriveSafeCopy",  #667 (line in Coconut source)
    "deriveSafeCopySimple",  #668 (line in Coconut source)
    "deriveSafeCopyHappstackData",  #669 (line in Coconut source)
    "errorTypeName",  #670 (line in Coconut source)
    "getSafePut",  #671 (line in Coconut source)
    "safePut",  #672 (line in Coconut source)
    "getSafeGet",  #673 (line in Coconut source)
    "safeGet",  #674 (line in Coconut source)
    "AnyProfile",  #675 (line in Coconut source)
    "PrimitiveProfile",  #676 (line in Coconut source)
    "InvalidProfile",  #677 (line in Coconut source)
    "Profile",  #678 (line in Coconut source)
    "objectProfile"]  #679 (line in Coconut source)
