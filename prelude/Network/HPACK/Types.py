#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x92ae7b22

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/HPACK/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HPACK.Types: what the rest of HPACK is about.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.deriving import deriving  #7 (line in Coconut source)
from prelude.base.deriving import Ord  #7 (line in Coconut source)


#: type Index = Int
if TYPE_CHECKING:  #11 (line in Coconut source)
    Index = _coconut.TypeAliasType("Index", 'int')  # type: _coconut.typing.TypeAlias  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    Index = _coconut_type_alias('Index', 'int', _coconut.globals())  #11 (line in Coconut source)

#: type Size = Int
if TYPE_CHECKING:  #13 (line in Coconut source)
    Size = _coconut.TypeAliasType("Size", 'int')  # type: _coconut.typing.TypeAlias  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    Size = _coconut_type_alias('Size', 'int', _coconut.globals())  #13 (line in Coconut source)



@deriving(Ord)  #16 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('HIndex'))  #17 (line in Coconut source)
class _coconut_union_HIndex(_coconut.union_base):  #17 (line in Coconut source)
    """
    data HIndex = SIndex Int | DIndex Int
    -- a place in the static table, or in the dynamic one
    """  #21 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SIndex], _coconut.typing.Type[DIndex]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HIndex]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('SIndex', 'DIndex')  #17 (line in Coconut source)
class SIndex(_coconut_union_HIndex, _coconut.NamedTuple("SIndex", [("index", 'int')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('index',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        index: int  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #22 (line in Coconut source)
class DIndex(_coconut_union_HIndex, _coconut.NamedTuple("DIndex", [("index", 'int')]), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('index',)  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        index: int  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index,) = _coconut.data_field_getters(1)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index',))  #23 (line in Coconut source)


if TYPE_CHECKING:  #17 (line in Coconut source)
    HIndex: _coconut.typing.TypeAlias = SIndex | DIndex  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_HIndex.__union_variants__ = (SIndex, DIndex)  #17 (line in Coconut source)
    _coconut_union_HIndex.__union__ = _coconut_union_HIndex  #17 (line in Coconut source)
    HIndex = _coconut_union_HIndex  #17 (line in Coconut source)

class _coconut_union_CompressionAlgo(_coconut.union_base):  #26 (line in Coconut source)
    """
    data CompressionAlgo = Naive | Static | Linear
    -- by no table, by the static one, or by both
    """  #30 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Naive], _coconut.typing.Type[Static], _coconut.typing.Type[Linear]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CompressionAlgo]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('Naive', 'Static', 'Linear')  #26 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CompressionAlgo = _coconut.class_named(_coconut_py_str('CompressionAlgo'))(_coconut_union_CompressionAlgo)  #26 (line in Coconut source)
class Naive(_coconut_union_CompressionAlgo, _coconut.collections.namedtuple("Naive", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class Static(_coconut_union_CompressionAlgo, _coconut.collections.namedtuple("Static", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class Linear(_coconut_union_CompressionAlgo, _coconut.collections.namedtuple("Linear", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)



if TYPE_CHECKING:  #26 (line in Coconut source)
    CompressionAlgo: _coconut.typing.TypeAlias = Naive | Static | Linear  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_CompressionAlgo.__union_variants__ = (Naive, Static, Linear)  #26 (line in Coconut source)
    _coconut_union_CompressionAlgo.__union__ = _coconut_union_CompressionAlgo  #26 (line in Coconut source)
    CompressionAlgo = _coconut_union_CompressionAlgo  #26 (line in Coconut source)

class EncodeStrategy(_coconut.NamedTuple("EncodeStrategy", [("compressionAlgo", 'CompressionAlgo'), ("useHuffman", 'bool')])):  #36 (line in Coconut source)
    """
    data EncodeStrategy = EncodeStrategy {compressionAlgo :: CompressionAlgo, useHuffman :: Bool}
    """  #39 (line in Coconut source)


    #: defaultEncodeStrategy :: EncodeStrategy
    #: -- EncodeStrategy(Linear(), False)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('compressionAlgo', 'useHuffman')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        compressionAlgo: CompressionAlgo  #36 (line in Coconut source)
        useHuffman: bool  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (compressionAlgo, useHuffman,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('compressionAlgo', 'useHuffman'))  #36 (line in Coconut source)

defaultEncodeStrategy: EncodeStrategy = EncodeStrategy(Linear(), False)  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


class DecodeError(Exception):  #47 (line in Coconut source)
    """
    data DecodeError = IndexOverrun Index | EosInTheMiddle | IllegalEos | TooLongEos
                     | TooLargeInteger | TooSmallTableSize | TooLargeTableSize
                     | IllegalTableSizeUpdate | HeaderBlockTruncated | IllegalHeaderName
                     | TooLargeHeader
    -- an exception
    """  #54 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #56 (line in Coconut source)
        return (type(self) is type(other) and self.args == T.cast(DecodeError, other).args)  #57 (line in Coconut source)


    def __hash__(self) -> int:  #60 (line in Coconut source)
        return hash((type(self), self.args))  #60 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #60 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #60 (line in Coconut source)

class IndexOverrun(DecodeError):  #63 (line in Coconut source)
    """IndexOverrun :: Index -> DecodeError -- there's nothing in the tables there"""  #64 (line in Coconut source)


class EosInTheMiddle(DecodeError):  #67 (line in Coconut source)
    """EosInTheMiddle :: DecodeError"""  #68 (line in Coconut source)


class IllegalEos(DecodeError):  #71 (line in Coconut source)
    """IllegalEos :: DecodeError -- a string that doesn't end in ones"""  #72 (line in Coconut source)


class TooLongEos(DecodeError):  #75 (line in Coconut source)
    """TooLongEos :: DecodeError -- a string that ends in more than 7 bits of padding"""  #76 (line in Coconut source)


class TooLargeInteger(DecodeError):  #79 (line in Coconut source)
    """TooLargeInteger :: DecodeError"""  #80 (line in Coconut source)


class TooSmallTableSize(DecodeError):  #83 (line in Coconut source)
    """TooSmallTableSize :: DecodeError"""  #84 (line in Coconut source)


class TooLargeTableSize(DecodeError):  #87 (line in Coconut source)
    """TooLargeTableSize :: DecodeError -- larger than this side allowed"""  #88 (line in Coconut source)


class IllegalTableSizeUpdate(DecodeError):  #91 (line in Coconut source)
    """IllegalTableSizeUpdate :: DecodeError -- one that isn't at the start"""  #92 (line in Coconut source)


class HeaderBlockTruncated(DecodeError):  #95 (line in Coconut source)
    """HeaderBlockTruncated :: DecodeError"""  #96 (line in Coconut source)


class IllegalHeaderName(DecodeError):  #99 (line in Coconut source)
    """IllegalHeaderName :: DecodeError"""  #100 (line in Coconut source)


class TooLargeHeader(DecodeError):  #103 (line in Coconut source)
    """TooLargeHeader :: DecodeError -- too many fields, or too large a list"""  #104 (line in Coconut source)


__all__ = [  #107 (line in Coconut source)
    "CompressionAlgo",  #108 (line in Coconut source)
    "DecodeError",  #109 (line in Coconut source)
    "defaultEncodeStrategy",  #110 (line in Coconut source)
    "DIndex",  #111 (line in Coconut source)
    "EncodeStrategy",  #112 (line in Coconut source)
    "EosInTheMiddle",  #113 (line in Coconut source)
    "HeaderBlockTruncated",  #114 (line in Coconut source)
    "HIndex",  #115 (line in Coconut source)
    "IllegalEos",  #116 (line in Coconut source)
    "IllegalHeaderName",  #117 (line in Coconut source)
    "IllegalTableSizeUpdate",  #118 (line in Coconut source)
    "Index",  #119 (line in Coconut source)
    "IndexOverrun",  #120 (line in Coconut source)
    "Linear",  #121 (line in Coconut source)
    "Naive",  #122 (line in Coconut source)
    "SIndex",  #123 (line in Coconut source)
    "Size",  #124 (line in Coconut source)
    "Static",  #125 (line in Coconut source)
    "TooLargeHeader",  #126 (line in Coconut source)
    "TooLargeInteger",  #127 (line in Coconut source)
    "TooLargeTableSize",  #128 (line in Coconut source)
    "TooLongEos",  #129 (line in Coconut source)
    "TooSmallTableSize"]  #130 (line in Coconut source)
