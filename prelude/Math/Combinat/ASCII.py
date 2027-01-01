#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14a04a09

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Math/Combinat/ASCII.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.Combinat.ASCII: rectangles of text, to draw combinatorial objects with.

    print(hCatTop([ascii(Partition((3, 1))), transparentBox((2, 0)), asciiBox((4, 3))]))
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
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import putStrLn  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Data.List import transpose  #14 (line in Coconut source)


class ASCII(_coconut.NamedTuple("ASCII", [("asciiSize", '(_coconut.typing.Tuple[int, int])'), ("asciiLines", 'T.List[str]')])):  #17 (line in Coconut source)
    """
    data ASCII = ASCII {asciiSize :: (Int, Int), asciiLines :: [String]}
    -- some lines that are all of the same width
    """  #21 (line in Coconut source)

    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('asciiSize', 'asciiLines')  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        asciiSize: (_coconut.typing.Tuple[int, int])  #17 (line in Coconut source)
        asciiLines: T.List[str]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (asciiSize, asciiLines,) = _coconut.data_field_getters(2)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

    @_coconut_tco  #23 (line in Coconut source)
    def __show__(self) -> str:  #23 (line in Coconut source)
        return _coconut_tail_call_of(asciiString)(self)  #23 (line in Coconut source)

    def __str__(self) -> str:  #24 (line in Coconut source)
        return "\n".join(self.asciiLines)  #24 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('asciiSize', 'asciiLines'))  #24 (line in Coconut source)

@_coconut_tco  #27 (line in Coconut source)
def ascii(x: T.Any) -> ASCII:  #27 (line in Coconut source)
    """
    ascii :: DrawASCII a => a -> ASCII
    -- a type defines this with a method named __ascii__
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(method(x, "__ascii__"))()  #32 (line in Coconut source)


# emptyRect :: ASCII
if not TYPE_CHECKING: _coconut_lazy_annotate_def(ascii)  #27 (line in Coconut source)


emptyRect = ASCII((0, 0), [])  #36 (line in Coconut source)


def asciiXSize(picture: ASCII) -> int:  #39 (line in Coconut source)
    """
    asciiXSize :: ASCII -> Int
    """  #42 (line in Coconut source)
    return picture.asciiSize[0]  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiXSize)  #39 (line in Coconut source)


def asciiYSize(picture: ASCII) -> int:  #46 (line in Coconut source)
    """
    asciiYSize :: ASCII -> Int
    """  #49 (line in Coconut source)
    return picture.asciiSize[1]  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiYSize)  #46 (line in Coconut source)


def asciiString(picture: ASCII) -> str:  #53 (line in Coconut source)
    """
    asciiString :: ASCII -> String
    """  #56 (line in Coconut source)
    return "".join([line + "\n" for line in picture.asciiLines])  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiString)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def printASCII(picture: ASCII) -> IO[Unit]:  #60 (line in Coconut source)
    """
    printASCII :: ASCII -> IO ()
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(asciiString(picture))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printASCII)  #60 (line in Coconut source)


def asciiFromLines(lines: _coconut.typing.Iterable[str]) -> ASCII:  #67 (line in Coconut source)
    """
    asciiFromLines :: [String] -> ASCII
    """  #70 (line in Coconut source)
    _coconut_where_found_0 = list(lines)  #72 (line in Coconut source)
    _coconut_where_width_0 = max(_coconut.map(len, _coconut_where_found_0), default=0)  #73 (line in Coconut source)


    return ASCII((_coconut_where_width_0, len(_coconut_where_found_0)), [line.ljust(_coconut_where_width_0) for line in _coconut_where_found_0])  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiFromLines)  #67 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def asciiFromString(s: str) -> ASCII:  #76 (line in Coconut source)
    """
    asciiFromString :: String -> ASCII
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(asciiFromLines)(s.splitlines())  #80 (line in Coconut source)


# Alignment:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiFromString)  #76 (line in Coconut source)


@deriving(Ord, Read)  #86 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('HAlign'))  #87 (line in Coconut source)
class _coconut_union_HAlign(_coconut.union_base):  #87 (line in Coconut source)
    """
    data HAlign = HLeft | HCenter | HRight
    """  #90 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    if TYPE_CHECKING:  #87 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HLeft], _coconut.typing.Type[HCenter], _coconut.typing.Type[HRight]], ...]]'  #87 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HAlign]]'  #87 (line in Coconut source)
    else:  #87 (line in Coconut source)
        _coconut_union_variants = ('HLeft', 'HCenter', 'HRight')  #87 (line in Coconut source)
class HLeft(_coconut_union_HAlign, _coconut.collections.namedtuple("HLeft", ()), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ()  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

class HCenter(_coconut_union_HAlign, _coconut.collections.namedtuple("HCenter", ()), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ()  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)

class HRight(_coconut_union_HAlign, _coconut.collections.namedtuple("HRight", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)



if TYPE_CHECKING:  #87 (line in Coconut source)
    HAlign: _coconut.typing.TypeAlias = HLeft | HCenter | HRight  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    _coconut_union_HAlign.__union_variants__ = (HLeft, HCenter, HRight)  #87 (line in Coconut source)
    _coconut_union_HAlign.__union__ = _coconut_union_HAlign  #87 (line in Coconut source)
    HAlign = _coconut_union_HAlign  #87 (line in Coconut source)

@deriving(Ord, Read)  #96 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('VAlign'))  #97 (line in Coconut source)
class _coconut_union_VAlign(_coconut.union_base):  #97 (line in Coconut source)
    """
    data VAlign = VTop | VCenter | VBottom
    """  #100 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    if TYPE_CHECKING:  #97 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VTop], _coconut.typing.Type[VCenter], _coconut.typing.Type[VBottom]], ...]]'  #97 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VAlign]]'  #97 (line in Coconut source)
    else:  #97 (line in Coconut source)
        _coconut_union_variants = ('VTop', 'VCenter', 'VBottom')  #97 (line in Coconut source)
class VTop(_coconut_union_VAlign, _coconut.collections.namedtuple("VTop", ()), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ()  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)

class VCenter(_coconut_union_VAlign, _coconut.collections.namedtuple("VCenter", ()), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ()  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)

class VBottom(_coconut_union_VAlign, _coconut.collections.namedtuple("VBottom", ()), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ()  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)



if TYPE_CHECKING:  #97 (line in Coconut source)
    VAlign: _coconut.typing.TypeAlias = VTop | VCenter | VBottom  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    _coconut_union_VAlign.__union_variants__ = (VTop, VCenter, VBottom)  #97 (line in Coconut source)
    _coconut_union_VAlign.__union__ = _coconut_union_VAlign  #97 (line in Coconut source)
    VAlign = _coconut_union_VAlign  #97 (line in Coconut source)

class _coconut_union_HSep(_coconut.union_base):  #106 (line in Coconut source)
    """
    data HSep = HSepEmpty | HSepSpaces Int | HSepString String
    -- what's between things side by side
    """  #110 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HSepEmpty], _coconut.typing.Type[HSepSpaces], _coconut.typing.Type[HSepString]], ...]]'  #106 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_HSep]]'  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        _coconut_union_variants = ('HSepEmpty', 'HSepSpaces', 'HSepString')  #106 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_HSep = _coconut.class_named(_coconut_py_str('HSep'))(_coconut_union_HSep)  #106 (line in Coconut source)
class HSepEmpty(_coconut_union_HSep, _coconut.collections.namedtuple("HSepEmpty", ()), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ()  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

class HSepSpaces(_coconut_union_HSep, _coconut.NamedTuple("HSepSpaces", [("number", 'int')]), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('number',)  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        number: int  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #112 (line in Coconut source)
class HSepString(_coconut_union_HSep, _coconut.NamedTuple("HSepString", [("string", 'str')]), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('string',)  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        string: str  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (string,) = _coconut.data_field_getters(1)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('string',))  #113 (line in Coconut source)


if TYPE_CHECKING:  #106 (line in Coconut source)
    HSep: _coconut.typing.TypeAlias = HSepEmpty | HSepSpaces | HSepString  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    _coconut_union_HSep.__union_variants__ = (HSepEmpty, HSepSpaces, HSepString)  #106 (line in Coconut source)
    _coconut_union_HSep.__union__ = _coconut_union_HSep  #106 (line in Coconut source)
    HSep = _coconut_union_HSep  #106 (line in Coconut source)

class _coconut_union_VSep(_coconut.union_base):  #116 (line in Coconut source)
    """
    data VSep = VSepEmpty | VSepSpaces Int | VSepString [Char]
    -- what's between things above each other. The characters of a VSepString are too
    """  #120 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    if TYPE_CHECKING:  #116 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[VSepEmpty], _coconut.typing.Type[VSepSpaces], _coconut.typing.Type[VSepString]], ...]]'  #116 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_VSep]]'  #116 (line in Coconut source)
    else:  #116 (line in Coconut source)
        _coconut_union_variants = ('VSepEmpty', 'VSepSpaces', 'VSepString')  #116 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_VSep = _coconut.class_named(_coconut_py_str('VSep'))(_coconut_union_VSep)  #116 (line in Coconut source)
class VSepEmpty(_coconut_union_VSep, _coconut.collections.namedtuple("VSepEmpty", ()), _coconut.union_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ()  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)

class VSepSpaces(_coconut_union_VSep, _coconut.NamedTuple("VSepSpaces", [("number", 'int')]), _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('number',)  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        number: int  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #122 (line in Coconut source)
class VSepString(_coconut_union_VSep, _coconut.NamedTuple("VSepString", [("string", 'str')]), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('string',)  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        string: str  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (string,) = _coconut.data_field_getters(1)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('string',))  #123 (line in Coconut source)


if TYPE_CHECKING:  #116 (line in Coconut source)
    VSep: _coconut.typing.TypeAlias = VSepEmpty | VSepSpaces | VSepString  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    _coconut_union_VSep.__union_variants__ = (VSepEmpty, VSepSpaces, VSepString)  #116 (line in Coconut source)
    _coconut_union_VSep.__union__ = _coconut_union_VSep  #116 (line in Coconut source)
    VSep = _coconut_union_VSep  #116 (line in Coconut source)

if TYPE_CHECKING:  #126 (line in Coconut source)
    def hSepString(sep: HSep) -> str:  #126 (line in Coconut source)
        """
    hSepString :: HSep -> String
    """  #126 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #126 (line in Coconut source)
            if _coconut.isinstance(sep, HSepEmpty) or _coconut.isinstance(sep, HSepSpaces) or _coconut.isinstance(sep, HSepString):  #126 (line in Coconut source)
                pass  #126 (line in Coconut source)
            else:  #126 (line in Coconut source)
                _coconut.match_must_be_total(sep)  #126 (line in Coconut source)
        if _coconut.isinstance(sep, HSepEmpty):  #131 (line in Coconut source)
            return ""  #131 (line in Coconut source)
        if _coconut.isinstance(sep, HSepSpaces):  #132 (line in Coconut source)
            n = sep.number  #132 (line in Coconut source)
            return " " * n  #132 (line in Coconut source)
        if _coconut.isinstance(sep, HSepString):  #133 (line in Coconut source)
            s = sep.string  #133 (line in Coconut source)
            return s  #133 (line in Coconut source)


        raise _coconut.NotImplementedError  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    @_coconut_match_params('1 sep', {"sep": 'HSep', "return": 'str'})  #126 (line in Coconut source)
    def hSepString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #126 (line in Coconut source)
        """
    hSepString :: HSep -> String
    """  #126 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #126 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #126 (line in Coconut source)
        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, HSepEmpty):  #131 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is HSepEmpty and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, HSepEmpty, 'HSepEmpty', 0)  #131 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)

                return ""  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, HSepSpaces):  #132 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is HSepSpaces and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, HSepSpaces, 'HSepSpaces', 1)  #132 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                n = _coconut_match_set_name_n  #132 (line in Coconut source)

                return " " * n  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, HSepString):  #133 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is HSepString and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, HSepString, 'HSepString', 1)  #133 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_5[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                s = _coconut_match_set_name_s  #133 (line in Coconut source)

                return s  #133 (line in Coconut source)



        if _coconut_match_check_0 is False:  #126 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hSepString', _coconut_match_args, _coconut_match_kwargs)  #126 (line in Coconut source)




def hSepSize(sep: HSep) -> int:  #136 (line in Coconut source)
    """
    hSepSize :: HSep -> Int
    """  #139 (line in Coconut source)
    return (  #140 (line in Coconut source)
        (len)(  #143 (line in Coconut source)
        (hSepString)(sep)))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hSepSize)  #136 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    def vSepString(sep: VSep) -> str:  #147 (line in Coconut source)
        """
    vSepString :: VSep -> [Char]
    """  #147 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #147 (line in Coconut source)
            if _coconut.isinstance(sep, VSepEmpty) or _coconut.isinstance(sep, VSepSpaces) or _coconut.isinstance(sep, VSepString):  #147 (line in Coconut source)
                pass  #147 (line in Coconut source)
            else:  #147 (line in Coconut source)
                _coconut.match_must_be_total(sep)  #147 (line in Coconut source)
        if _coconut.isinstance(sep, VSepEmpty):  #152 (line in Coconut source)
            return ""  #152 (line in Coconut source)
        if _coconut.isinstance(sep, VSepSpaces):  #153 (line in Coconut source)
            n = sep.number  #153 (line in Coconut source)
            return " " * n  #153 (line in Coconut source)
        if _coconut.isinstance(sep, VSepString):  #154 (line in Coconut source)
            s = sep.string  #154 (line in Coconut source)
            return s  #154 (line in Coconut source)


        raise _coconut.NotImplementedError  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    @_coconut_match_params('1 sep', {"sep": 'VSep', "return": 'str'})  #147 (line in Coconut source)
    def vSepString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
        """
    vSepString :: VSep -> [Char]
    """  #147 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        if not _coconut_match_check_1:  #152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, VSepEmpty):  #152 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is VSepEmpty and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, VSepEmpty, 'VSepEmpty', 0)  #152 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)

                return ""  #152 (line in Coconut source)

        if not _coconut_match_check_1:  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, VSepSpaces):  #153 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is VSepSpaces and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, VSepSpaces, 'VSepSpaces', 1)  #153 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_9[0]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_1 = True  #153 (line in Coconut source)
            if _coconut_match_check_1:  #153 (line in Coconut source)
                n = _coconut_match_set_name_n  #153 (line in Coconut source)

                return " " * n  #153 (line in Coconut source)

        if not _coconut_match_check_1:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, VSepString):  #154 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is VSepString and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, VSepString, 'VSepString', 1)  #154 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_11[0]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_1 = True  #154 (line in Coconut source)
            if _coconut_match_check_1:  #154 (line in Coconut source)
                s = _coconut_match_set_name_s  #154 (line in Coconut source)

                return s  #154 (line in Coconut source)



        if _coconut_match_check_1 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def vSepString', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)




def vSepSize(sep: VSep) -> int:  #157 (line in Coconut source)
    """
    vSepSize :: VSep -> Int
    """  #160 (line in Coconut source)
    return (  #161 (line in Coconut source)
        (len)(  #164 (line in Coconut source)
        (vSepString)(sep)))  #163 (line in Coconut source)


# Concatenation:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vSepSize)  #157 (line in Coconut source)


def hCatWith(align: VAlign, sep: HSep, pictures: _coconut.typing.Iterable[ASCII]) -> ASCII:  #171 (line in Coconut source)
    """
    hCatWith :: VAlign -> HSep -> [ASCII] -> ASCII
    -- side by side
    """  #175 (line in Coconut source)
    _coconut_where_found_1 = list(pictures)  #180 (line in Coconut source)
    _coconut_where_between_0 = hSepString(sep)  #181 (line in Coconut source)
    _coconut_where_height_0 = max(map(asciiYSize, _coconut_where_found_1), default=0)  #182 (line in Coconut source)
    _coconut_where_columns_0 = [vExtendTo(align, _coconut_where_height_0, picture).asciiLines for picture in _coconut_where_found_1]  #183 (line in Coconut source)
    _coconut_where_rows_0 = [_coconut_where_between_0.join(row) for row in zip(*_coconut_where_columns_0)]  #184 (line in Coconut source)


    return ASCII(  #176 (line in Coconut source)
        (sum(map(asciiXSize, _coconut_where_found_1)) + max(len(_coconut_where_found_1) - 1, 0) * len(_coconut_where_between_0), _coconut_where_height_0), _coconut_where_rows_0)  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCatWith)  #171 (line in Coconut source)


def vCatWith(align: HAlign, sep: VSep, pictures: _coconut.typing.Iterable[ASCII]) -> ASCII:  #187 (line in Coconut source)
    """
    vCatWith :: HAlign -> VSep -> [ASCII] -> ASCII
    -- above each other
    """  #191 (line in Coconut source)
    _coconut_where_found_2 = list(pictures)  #193 (line in Coconut source)
    _coconut_where_width_1 = max(map(asciiXSize, _coconut_where_found_2), default=0)  #194 (line in Coconut source)
    _coconut_where_between_1 = [c * _coconut_where_width_1 for c in vSepString(sep)]  #195 (line in Coconut source)
    _coconut_where_rows_1 = [  #196 (line in Coconut source)
        line  #197 (line in Coconut source)
        for i, picture in enumerate(_coconut_where_found_2)  #198 (line in Coconut source)
        for line in (  #199 (line in Coconut source)
            (_coconut_where_between_1 if i else []) + hExtendTo(align, _coconut_where_width_1, picture).asciiLines)]  #200 (line in Coconut source)




    return ASCII((_coconut_where_width_1, len(_coconut_where_rows_1)), _coconut_where_rows_1)  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(vCatWith)  #187 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _coconut_op_U7c_U7c_U7c(x: ASCII, y: ASCII) -> ASCII:  #209 (line in Coconut source)
    return _coconut_tail_call_of(hCatWith)(VCenter(), HSepEmpty(), [x, y])  #209 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7c_U7c_U7c)  #209 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x: ASCII, y: ASCII) -> ASCII:  #210 (line in Coconut source)
    return _coconut_tail_call_of(vCatWith)(HCenter(), VSepEmpty(), [x, y])  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #210 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def hCatTop(pictures: _coconut.typing.Iterable[ASCII]) -> ASCII:  #213 (line in Coconut source)
    """
    hCatTop :: [ASCII] -> ASCII
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(hCatWith)(VTop(), HSepEmpty(), pictures)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCatTop)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def hCatBot(pictures: _coconut.typing.Iterable[ASCII]) -> ASCII:  #220 (line in Coconut source)
    """
    hCatBot :: [ASCII] -> ASCII
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(hCatWith)(VBottom(), HSepEmpty(), pictures)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCatBot)  #220 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def vCatLeft(pictures: _coconut.typing.Iterable[ASCII]) -> ASCII:  #227 (line in Coconut source)
    """
    vCatLeft :: [ASCII] -> ASCII
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(vCatWith)(HLeft(), VSepEmpty(), pictures)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vCatLeft)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def vCatRight(pictures: _coconut.typing.Iterable[ASCII]) -> ASCII:  #234 (line in Coconut source)
    """
    vCatRight :: [ASCII] -> ASCII
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(vCatWith)(HRight(), VSepEmpty(), pictures)  #238 (line in Coconut source)


# Padding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vCatRight)  #234 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    def _before(align: _coconut.typing.Union[HAlign, VAlign], n: int) -> int:  #244 (line in Coconut source)
        """How much of n goes before something (to the left of it, or above it)."""  #244 (line in Coconut source)

        if _coconut.isinstance(align, HLeft):  #247 (line in Coconut source)
            return 0  #247 (line in Coconut source)
        if _coconut.isinstance(align, VTop):  #248 (line in Coconut source)
            return 0  #248 (line in Coconut source)
        if _coconut.isinstance(align, HCenter):  #249 (line in Coconut source)
            return n // 2  #249 (line in Coconut source)
        if _coconut.isinstance(align, VCenter):  #250 (line in Coconut source)
            return n // 2  #250 (line in Coconut source)
        return n  #251 (line in Coconut source)


else:  #244 (line in Coconut source)
    @_coconut_match_params('1 align, n', {"align": '_coconut.typing.Union[HAlign, VAlign]', "n": 'int', "return": 'int'})  #244 (line in Coconut source)
    def _before(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
        """How much of n goes before something (to the left of it, or above it)."""  #244 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #244 (line in Coconut source)
        if not _coconut_match_check_2:  #247 (line in Coconut source)
            if _coconut_match_args_len == 2:  #247 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, HLeft):  #247 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, HLeft, 'HLeft', 0)  #247 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_2 = True  #247 (line in Coconut source)
            if _coconut_match_check_2:  #247 (line in Coconut source)

                return 0  #247 (line in Coconut source)

        if not _coconut_match_check_2:  #248 (line in Coconut source)
            if _coconut_match_args_len == 2:  #248 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, VTop):  #248 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, VTop, 'VTop', 0)  #248 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_2 = True  #248 (line in Coconut source)
            if _coconut_match_check_2:  #248 (line in Coconut source)

                return 0  #248 (line in Coconut source)

        if not _coconut_match_check_2:  #249 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #249 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #249 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #249 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #249 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, HCenter):  #249 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_16, HCenter, 'HCenter', 0)  #249 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_17  #249 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #249 (line in Coconut source)
                        if not _coconut_match_kwargs:  #249 (line in Coconut source)
                            _coconut_match_check_2 = True  #249 (line in Coconut source)
            if _coconut_match_check_2:  #249 (line in Coconut source)
                n = _coconut_match_set_name_n  #249 (line in Coconut source)

                return n // 2  #249 (line in Coconut source)

        if not _coconut_match_check_2:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #250 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, VCenter):  #250 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_19, VCenter, 'VCenter', 0)  #250 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_20  #250 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #250 (line in Coconut source)
                        if not _coconut_match_kwargs:  #250 (line in Coconut source)
                            _coconut_match_check_2 = True  #250 (line in Coconut source)
            if _coconut_match_check_2:  #250 (line in Coconut source)
                n = _coconut_match_set_name_n  #250 (line in Coconut source)

                return n // 2  #250 (line in Coconut source)

        if not _coconut_match_check_2:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #251 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_22  #251 (line in Coconut source)
                if not _coconut_match_kwargs:  #251 (line in Coconut source)
                    _coconut_match_check_2 = True  #251 (line in Coconut source)
            if _coconut_match_check_2:  #251 (line in Coconut source)
                n = _coconut_match_set_name_n  #251 (line in Coconut source)

                return n  #251 (line in Coconut source)



        if _coconut_match_check_2 is False:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _before', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)




def hExtendWith(align: HAlign, n: int, picture: ASCII) -> ASCII:  #254 (line in Coconut source)
    """
    hExtendWith :: HAlign -> Int -> ASCII -> ASCII
    -- n more columns, which go where a picture that's aligned this way leaves space
    """  #258 (line in Coconut source)
    _coconut_where_x_0, _coconut_where_y_0 = picture.asciiSize  #260 (line in Coconut source)
    _coconut_where_left_0 = " " * _before(align, n)  #261 (line in Coconut source)
    _coconut_where_right_0 = " " * (n - _before(align, n))  #262 (line in Coconut source)


    return ASCII((_coconut_where_x_0 + n, _coconut_where_y_0), [_coconut_where_left_0 + line + _coconut_where_right_0 for line in picture.asciiLines])  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hExtendWith)  #254 (line in Coconut source)


def vExtendWith(align: VAlign, n: int, picture: ASCII) -> ASCII:  #265 (line in Coconut source)
    """
    vExtendWith :: VAlign -> Int -> ASCII -> ASCII
    """  #268 (line in Coconut source)
    _coconut_where_x_1, _coconut_where_y_1 = picture.asciiSize  #272 (line in Coconut source)
    _coconut_where_blank_0 = " " * _coconut_where_x_1  #273 (line in Coconut source)
    _coconut_where_above_0 = _before(align, n)  #274 (line in Coconut source)


    return ASCII(  #269 (line in Coconut source)
        (_coconut_where_x_1, _coconut_where_y_1 + n), [_coconut_where_blank_0,] * _coconut_where_above_0 + picture.asciiLines + [_coconut_where_blank_0,] * (n - _coconut_where_above_0))  #270 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(vExtendWith)  #265 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def hExtendTo(align: HAlign, n: int, picture: ASCII) -> ASCII:  #277 (line in Coconut source)
    """
    hExtendTo :: HAlign -> Int -> ASCII -> ASCII
    -- at least n columns
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(hExtendWith)(align, max(n - asciiXSize(picture), 0), picture)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hExtendTo)  #277 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def vExtendTo(align: VAlign, n: int, picture: ASCII) -> ASCII:  #285 (line in Coconut source)
    """
    vExtendTo :: VAlign -> Int -> ASCII -> ASCII
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(vExtendWith)(align, max(n - asciiYSize(picture), 0), picture)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vExtendTo)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def hIndent(n: int, picture: ASCII) -> ASCII:  #292 (line in Coconut source)
    """
    hIndent :: Int -> ASCII -> ASCII
    -- n columns to the left
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(hExtendWith)(HRight(), n, picture)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hIndent)  #292 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def vIndent(n: int, picture: ASCII) -> ASCII:  #300 (line in Coconut source)
    """
    vIndent :: Int -> ASCII -> ASCII
    -- n lines above
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(vExtendWith)(VBottom(), n, picture)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vIndent)  #300 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def hPad(n: int, picture: ASCII) -> ASCII:  #308 (line in Coconut source)
    """
    hPad :: Int -> ASCII -> ASCII
    -- n columns on both sides
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(hExtendWith)(HCenter(), 2 * n, picture)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPad)  #308 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def vPad(n: int, picture: ASCII) -> ASCII:  #316 (line in Coconut source)
    """
    vPad :: Int -> ASCII -> ASCII
    -- n lines above and below
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(vExtendWith)(VCenter(), 2 * n, picture)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vPad)  #316 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def pad(picture: ASCII) -> ASCII:  #324 (line in Coconut source)
    """
    pad :: ASCII -> ASCII
    -- one line above and below, and two columns on both sides
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of((vPad))(1,  #329 (line in Coconut source)
        (hPad)(2, picture))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pad)  #324 (line in Coconut source)


def hCut(align: HAlign, n: int, picture: ASCII) -> ASCII:  #336 (line in Coconut source)
    """
    hCut :: HAlign -> Int -> ASCII -> ASCII
    -- n columns fewer, the opposite of hExtendWith
    """  #340 (line in Coconut source)
    _coconut_where_x_2, _coconut_where_y_2 = picture.asciiSize  #342 (line in Coconut source)
    _coconut_where_left_1, _coconut_where_start_0 = max(_coconut_where_x_2 - n, 0), _before(align, n)  #343 (line in Coconut source)


    return ASCII((_coconut_where_left_1, _coconut_where_y_2), [line[_coconut_where_start_0:_coconut_where_start_0 + _coconut_where_left_1] for line in picture.asciiLines])  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hCut)  #336 (line in Coconut source)


def vCut(align: VAlign, n: int, picture: ASCII) -> ASCII:  #346 (line in Coconut source)
    """
    vCut :: VAlign -> Int -> ASCII -> ASCII
    """  #349 (line in Coconut source)
    _coconut_where_x_3, _coconut_where_y_3 = picture.asciiSize  #351 (line in Coconut source)
    _coconut_where_left_2, _coconut_where_start_1 = max(_coconut_where_y_3 - n, 0), _before(align, n)  #352 (line in Coconut source)


    # Pasting:


    return ASCII((_coconut_where_x_3, _coconut_where_left_2), picture.asciiLines[_coconut_where_start_1:_coconut_where_start_1 + _coconut_where_left_2])  #350 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(vCut)  #346 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def pasteOnto(offset: (_coconut.typing.Tuple[int, int]), small: ASCII, big: ASCII) -> ASCII:  #358 (line in Coconut source)
    """
    pasteOnto :: (Int, Int) -> ASCII -> ASCII -> ASCII
    -- the first picture on top of the second, whose top left corner is (0, 0). Spaces are
    -- transparent, and what's outside of the second picture is cut off
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(pasteOnto_)(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")), offset, small, big)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasteOnto)  #358 (line in Coconut source)


def pasteOnto_(  #367 (line in Coconut source)
    transparent: _coconut.typing.Callable[[str], bool],  #368 (line in Coconut source)
    offset: (_coconut.typing.Tuple[int, int]),  #369 (line in Coconut source)
    small: ASCII,  #370 (line in Coconut source)
    big: ASCII  #371 (line in Coconut source)
    ) -> ASCII:  #372 (line in Coconut source)
    """
    pasteOnto' :: (Char -> Bool) -> (Int, Int) -> ASCII -> ASCII -> ASCII
    """  #375 (line in Coconut source)
    _coconut_where_x_4, _coconut_where_y_4 = offset  #385 (line in Coconut source)
    _coconut_where_across_0 = hIndent(_coconut_where_x_4, small) if _coconut_where_x_4 >= 0 else hCut(HRight(), -_coconut_where_x_4, small)  #386 (line in Coconut source)
    _coconut_where_moved_0 = vIndent(_coconut_where_y_4, _coconut_where_across_0) if _coconut_where_y_4 >= 0 else vCut(VBottom(), -_coconut_where_y_4, _coconut_where_across_0)  #387 (line in Coconut source)


    return ASCII(big.asciiSize, [  #376 (line in Coconut source)
        "".join(  #377 (line in Coconut source)
            [below if not over or transparent(over) else over  #378 (line in Coconut source)
            for below, over in zip_longest(line, onto[:len(line)], fillvalue="")])  #379 (line in Coconut source)
        for line, onto in zip_longest(  #381 (line in Coconut source)
            big.asciiLines, _coconut_where_moved_0.asciiLines[:asciiYSize(big)], fillvalue="")])  #382 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasteOnto_)  #367 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def pasteOntoRel(  #390 (line in Coconut source)
    align: (_coconut.typing.Tuple[HAlign, VAlign]),  #391 (line in Coconut source)
    offset: (_coconut.typing.Tuple[int, int]),  #392 (line in Coconut source)
    small: ASCII,  #393 (line in Coconut source)
    big: ASCII  #394 (line in Coconut source)
    ) -> ASCII:  #395 (line in Coconut source)
    """
    pasteOntoRel :: (HAlign, VAlign) -> (Int, Int) -> ASCII -> ASCII -> ASCII
    -- pasteOnto with an offset from the second picture's corner, middle, or side
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(pasteOntoRel_)(((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace")), align, offset, small, big)  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasteOntoRel)  #390 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def pasteOntoRel_(  #403 (line in Coconut source)
    transparent: _coconut.typing.Callable[[str], bool],  #404 (line in Coconut source)
    align: (_coconut.typing.Tuple[HAlign, VAlign]),  #405 (line in Coconut source)
    offset: (_coconut.typing.Tuple[int, int]),  #406 (line in Coconut source)
    small: ASCII,  #407 (line in Coconut source)
    big: ASCII  #408 (line in Coconut source)
    ) -> ASCII:  #409 (line in Coconut source)
    """
    pasteOntoRel' ::
        (Char -> Bool) -> (HAlign, VAlign) -> (Int, Int) -> ASCII -> ASCII -> ASCII
    """  #413 (line in Coconut source)
    (_coconut_where_h_0, _coconut_where_v_0), (_coconut_where_x_5, _coconut_where_y_5), (_coconut_where_width_2, _coconut_where_height_1) = align, offset, big.asciiSize  #417 (line in Coconut source)


    # Tables:


    return _coconut_tail_call_of(pasteOnto_)(  #414 (line in Coconut source)
        transparent, (_coconut_where_x_5 + _before(_coconut_where_h_0, _coconut_where_width_2), _coconut_where_y_5 + _before(_coconut_where_v_0, _coconut_where_height_1)), small, big)  #415 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pasteOntoRel_)  #403 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def tabulate(  #423 (line in Coconut source)
    align: (_coconut.typing.Tuple[HAlign, VAlign]),  #424 (line in Coconut source)
    seps: (_coconut.typing.Tuple[HSep, VSep]),  #425 (line in Coconut source)
    rows: _coconut.typing.Iterable[_coconut.typing.Iterable[ASCII]]  #426 (line in Coconut source)
    ) -> ASCII:  #427 (line in Coconut source)
    """
    tabulate :: (HAlign, VAlign) -> (HSep, VSep) -> [[ASCII]] -> ASCII
    -- a table, from its rows
    """  #431 (line in Coconut source)
    # (a row that's shorter than others is filled up)
    _coconut_where_table_0 = list(zip(*zip_longest(*map(list, rows), fillvalue=emptyRect)))  #441 (line in Coconut source)
    _coconut_where_widths_0 = [max(map(asciiXSize, column)) for column in zip(*_coconut_where_table_0)]  #442 (line in Coconut source)


    return _coconut_tail_call_of(vCatWith)(HLeft(), seps[1], [  #432 (line in Coconut source)
        hCatWith(VTop(), seps[0], [  #433 (line in Coconut source)
            vExtendTo(align[1], height, hExtendTo(align[0], width, cell))  #434 (line in Coconut source)
            for width, cell in zip(_coconut_where_widths_0, row)])  #435 (line in Coconut source)
        for row in  #437 (line in Coconut source)
        _coconut_where_table_0 for height in (max(map(asciiYSize, row), default=0),)])  #438 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tabulate)  #423 (line in Coconut source)


@deriving(Ord, Read)  #445 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('MatrixOrder'))  #446 (line in Coconut source)
class _coconut_union_MatrixOrder(_coconut.union_base):  #446 (line in Coconut source)
    """
    data MatrixOrder = RowMajor | ColMajor
    """  #449 (line in Coconut source)
    __slots__ = ()  #446 (line in Coconut source)
    if TYPE_CHECKING:  #446 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[RowMajor], _coconut.typing.Type[ColMajor]], ...]]'  #446 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MatrixOrder]]'  #446 (line in Coconut source)
    else:  #446 (line in Coconut source)
        _coconut_union_variants = ('RowMajor', 'ColMajor')  #446 (line in Coconut source)
class RowMajor(_coconut_union_MatrixOrder, _coconut.collections.namedtuple("RowMajor", ()), _coconut.union_variant):  #450 (line in Coconut source)
    __slots__ = ()  #450 (line in Coconut source)
    _coconut_is_data = True  #450 (line in Coconut source)
    __match_args__ = ()  #450 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #450 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #450 (line in Coconut source)
    def __eq__(self, other):  #450 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #450 (line in Coconut source)
    def __hash__(self):  #450 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #450 (line in Coconut source)
    if not TYPE_CHECKING:  #450 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #450 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #450 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #450 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #450 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #450 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #450 (line in Coconut source)

class ColMajor(_coconut_union_MatrixOrder, _coconut.collections.namedtuple("ColMajor", ()), _coconut.union_variant):  #451 (line in Coconut source)
    __slots__ = ()  #451 (line in Coconut source)
    _coconut_is_data = True  #451 (line in Coconut source)
    __match_args__ = ()  #451 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #451 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #451 (line in Coconut source)
    def __eq__(self, other):  #451 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #451 (line in Coconut source)
    def __hash__(self):  #451 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #451 (line in Coconut source)
    if not TYPE_CHECKING:  #451 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #451 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #451 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #451 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #451 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #451 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #451 (line in Coconut source)



if TYPE_CHECKING:  #446 (line in Coconut source)
    MatrixOrder: _coconut.typing.TypeAlias = RowMajor | ColMajor  #446 (line in Coconut source)
else:  #446 (line in Coconut source)
    _coconut_union_MatrixOrder.__union_variants__ = (RowMajor, ColMajor)  #446 (line in Coconut source)
    _coconut_union_MatrixOrder.__union__ = _coconut_union_MatrixOrder  #446 (line in Coconut source)
    MatrixOrder = _coconut_union_MatrixOrder  #446 (line in Coconut source)

@_coconut_tco  #454 (line in Coconut source)
def autoTabulate(  #454 (line in Coconut source)
    order: MatrixOrder,  #455 (line in Coconut source)
    size: Either[int, int],  #456 (line in Coconut source)
    pictures: _coconut.typing.Iterable[ASCII]  #457 (line in Coconut source)
    ) -> ASCII:  #458 (line in Coconut source)
    """
    autoTabulate :: MatrixOrder -> Either Int Int -> [ASCII] -> ASCII
    -- a table with a number of columns, Right(x), or of rows, Left(y)
    """  #462 (line in Coconut source)
    return _coconut_tail_call_of(tabulate)(  #463 (line in Coconut source)
        (HLeft(), VBottom()),  #464 (line in Coconut source)
        (HSepSpaces(2), VSepSpaces(1)),  #465 (line in Coconut source)
        _arranged(order, size, list(pictures)))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(autoTabulate)  #454 (line in Coconut source)


if TYPE_CHECKING:  #470 (line in Coconut source)
    @_coconut_tco  #470 (line in Coconut source)
    def _arranged(order: MatrixOrder, size: Either[int, int], xs: T.List[T.Any]) -> T.List[T.List[T.Any]]:  #470 (line in Coconut source)
        """The rows of a table. When its order is along its other lines, they're turned around."""  #470 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #470 (line in Coconut source)
            if _coconut.isinstance(order, RowMajor):  #470 (line in Coconut source)
                if _coconut.isinstance(size, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(size, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #470 (line in Coconut source)
                    pass  #470 (line in Coconut source)
                else:  #470 (line in Coconut source)
                    _coconut.match_must_be_total(size)  #470 (line in Coconut source)
            elif _coconut.isinstance(order, ColMajor):  #470 (line in Coconut source)
                _coconut.match_unhandled(order)  #470 (line in Coconut source)
                if _coconut.isinstance(size, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(size, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #470 (line in Coconut source)
                    pass  #470 (line in Coconut source)
                else:  #470 (line in Coconut source)
                    _coconut.match_must_be_total(size)  #470 (line in Coconut source)
            else:  #470 (line in Coconut source)
                _coconut.match_must_be_total(order)  #470 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #477 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #484 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #485 (line in Coconut source)
        if _coconut.isinstance(order, RowMajor) and _coconut.isinstance(size, Right):  #477 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(size))[0]  #477 (line in Coconut source)
            return ((list)(  #481 (line in Coconut source)
                (_coconut.map)(list,  #480 (line in Coconut source)
                (groupsof)(_coconut_case_x_0, xs))))  #479 (line in Coconut source)
        if _coconut.isinstance(order, RowMajor) and _coconut.isinstance(size, Left):  #483 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(size))[0]  #483 (line in Coconut source)
            return _split_into(_coconut_case_y_0, xs)  #483 (line in Coconut source)
        if _coconut.isinstance(order, ColMajor) and _coconut.isinstance(size, Right):  #484 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(size))[0]  #484 (line in Coconut source)
            return (_turned_around)(_split_into(_coconut_case_x_1, xs))  #484 (line in Coconut source)
        if _coconut.isinstance(order, ColMajor) and _coconut.isinstance(size, Left):  #485 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(size))[0]  #485 (line in Coconut source)
            return ((_turned_around)(  #489 (line in Coconut source)
                (map)(list,  #488 (line in Coconut source)
                (groupsof)(_coconut_case_y_1, xs))))  #487 (line in Coconut source)


        raise _coconut.NotImplementedError  #470 (line in Coconut source)
else:  #470 (line in Coconut source)
    @_coconut_tco  #470 (line in Coconut source)
    @_coconut_match_params('2 order, size, xs', {"order": 'MatrixOrder', "size": 'Either[int, int]', "xs": 'T.List[T.Any]', "return": 'T.List[T.List[T.Any]]'})  #470 (line in Coconut source)
    def _arranged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #470 (line in Coconut source)
        """The rows of a table. When its order is along its other lines, they're turned around."""  #470 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #470 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #470 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #470 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #470 (line in Coconut source)
        if not TYPE_CHECKING:  #470 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_temp_24 = _coconut_sentinel  #470 (line in Coconut source)
        if not _coconut_match_check_3:  #477 (line in Coconut source)
            if not TYPE_CHECKING:  #477 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], RowMajor)) if 2 <= _coconut_match_args_len <= 3 else False  #477 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #477 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #477 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #477 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #477 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #477 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #477 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_25, RowMajor))) and (_coconut.isinstance(_coconut_match_temp_26, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #477 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_25, RowMajor, 'RowMajor', 0)  #477 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_26, Right, 'Right', 1)  # type: _coconut_matched_fields  #477 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_27  #477 (line in Coconut source)
                        if (_coconut_match_temp_28 is not None) and (_coconut_match_temp_23 is not None):  #477 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_23[0]  #477 (line in Coconut source)
                            if not _coconut_match_kwargs:  #477 (line in Coconut source)
                                _coconut_match_check_3 = True  #477 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #477 (line in Coconut source)
                            _coconut_match_check_3 = None  #477 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_26, Right, 'Right', 1, ())  #477 (line in Coconut source)
                if _coconut_match_check_3:  #477 (line in Coconut source)
                    x = _coconut_match_set_name_x  #477 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #477 (line in Coconut source)

                    return ((list)(  #481 (line in Coconut source)
                        (_coconut.map)(list,  #480 (line in Coconut source)
                        (groupsof)(x, xs))))  #479 (line in Coconut source)

        if not _coconut_match_check_3:  #483 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #483 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #483 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #483 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #483 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #483 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #483 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_29, RowMajor))) and (_coconut.isinstance(_coconut_match_temp_30, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #483 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_29, RowMajor, 'RowMajor', 0)  #483 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_30, Left, 'Left', 1)  # type: _coconut_matched_fields  #483 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_31  #483 (line in Coconut source)
                        if (_coconut_match_temp_32 is not None) and (_coconut_match_temp_24 is not None):  #483 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_24[0]  #483 (line in Coconut source)
                            if not _coconut_match_kwargs:  #483 (line in Coconut source)
                                _coconut_match_check_3 = True  #483 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #483 (line in Coconut source)
                            _coconut_match_check_3 = None  #483 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_30, Left, 'Left', 1, ())  #483 (line in Coconut source)
                if _coconut_match_check_3:  #483 (line in Coconut source)
                    y = _coconut_match_set_name_y  #483 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #483 (line in Coconut source)

                    return _coconut_tail_call_of(_split_into)(y, xs)  #483 (line in Coconut source)

        if not _coconut_match_check_3:  #484 (line in Coconut source)
            if not TYPE_CHECKING:  #484 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], ColMajor)) if 2 <= _coconut_match_args_len <= 3 else False  #484 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #484 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #484 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #484 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #484 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[1]  #484 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #484 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_33, ColMajor))) and ((not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_match_temp_34 or _coconut.isinstance(_coconut_match_temp_34, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)))):  #484 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_match_temp_33, ColMajor, 'ColMajor', 0)  #484 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_34, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_23 is not _coconut_match_temp_34 else _coconut_match_temp_34  # type: _coconut_matched_fields  #484 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_35  #484 (line in Coconut source)
                        if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_37 is not None):  #484 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_37[0]  #484 (line in Coconut source)
                            if not _coconut_match_kwargs:  #484 (line in Coconut source)
                                _coconut_match_check_3 = True  #484 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #484 (line in Coconut source)
                            _coconut_match_check_3 = None  #484 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_34, Right, 'Right', 1, ())  #484 (line in Coconut source)
                if _coconut_match_check_3:  #484 (line in Coconut source)
                    x = _coconut_match_set_name_x  #484 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #484 (line in Coconut source)

                    return _coconut_tail_call_of((_turned_around))(_split_into(x, xs))  #484 (line in Coconut source)

        if not _coconut_match_check_3:  #485 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #485 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #485 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("xs" in _coconut_match_kwargs)):  #485 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #485 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[1]  #485 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("xs")  #485 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_38, ColMajor))) and ((not TYPE_CHECKING and _coconut_match_temp_24 is _coconut_match_temp_39 or _coconut.isinstance(_coconut_match_temp_39, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))):  #485 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_match_temp_38, ColMajor, 'ColMajor', 0)  #485 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_39, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_24 is not _coconut_match_temp_39 else _coconut_match_temp_39  # type: _coconut_matched_fields  #485 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_40  #485 (line in Coconut source)
                        if (_coconut_match_temp_41 is not None) and (_coconut_match_temp_42 is not None):  #485 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_42[0]  #485 (line in Coconut source)
                            if not _coconut_match_kwargs:  #485 (line in Coconut source)
                                _coconut_match_check_3 = True  #485 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #485 (line in Coconut source)
                            _coconut_match_check_3 = None  #485 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_39, Left, 'Left', 1, ())  #485 (line in Coconut source)
                if _coconut_match_check_3:  #485 (line in Coconut source)
                    y = _coconut_match_set_name_y  #485 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #485 (line in Coconut source)

                    return _coconut_tail_call_of((_turned_around))(  #489 (line in Coconut source)
                        (map)(list,  #488 (line in Coconut source)
                        (groupsof)(y, xs)))  #487 (line in Coconut source)



        if not _coconut_match_check_3:  #470 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arranged', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #470 (line in Coconut source)




def _turned_around(rows: _coconut.typing.Iterable[T.Any]) -> T.List[T.List[T.Any]]:  #493 (line in Coconut source)
    return ((list)(  #498 (line in Coconut source)
        (_coconut.map)(list,  #497 (line in Coconut source)
        (transpose)(  #496 (line in Coconut source)
        (list)(rows)))))  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_turned_around)  #493 (line in Coconut source)


def _split_into(size: int, xs: T.List[T.Any]) -> T.List[T.List[T.Any]]:  #502 (line in Coconut source)
    """A number of pieces, of which the first ones can be longer by one."""  #503 (line in Coconut source)
    _coconut_where_each_0, _coconut_where_more_0 = divmod(len(xs), size)  #507 (line in Coconut source)
    def _coconut_where_start_2(i):  #508 (line in Coconut source)
        return i * _coconut_where_each_0 + min(i, _coconut_where_more_0)  #508 (line in Coconut source)



    return [  #504 (line in Coconut source)
        piece for i in range(size) for piece in (xs[_coconut_where_start_2(i):_coconut_where_start_2(i + 1)],) if piece]  #505 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_into)  #502 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def caption(text: str, picture: ASCII) -> ASCII:  #511 (line in Coconut source)
    """
    caption :: String -> ASCII -> ASCII
    -- with text below it
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(caption_)(False, HLeft(), text, picture)  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(caption)  #511 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def caption_(space: bool, align: HAlign, text: str, picture: ASCII) -> ASCII:  #519 (line in Coconut source)
    """
    caption' :: Bool -> HAlign -> String -> ASCII -> ASCII
    -- with an empty line in between, or not
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(vCatWith)(  #524 (line in Coconut source)
        align, VSepSpaces(1) if space else VSepEmpty(), [picture, asciiFromString(text)])  #525 (line in Coconut source)


# Boxes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(caption_)  #519 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def _box(corners: str, size: (_coconut.typing.Tuple[int, int])) -> ASCII:  #532 (line in Coconut source)
    _coconut_where_x_6, _coconut_where_y_6 = max(size[0], 2), max(size[1], 2)  #538 (line in Coconut source)


    return _coconut_tail_call_of(asciiFromLines)([  #533 (line in Coconut source)
        corners[0] + "-" * (_coconut_where_x_6 - 2) + corners[1],  #534 (line in Coconut source)
        *["|" + " " * (_coconut_where_x_6 - 2) + "|",] * (_coconut_where_y_6 - 2),  #535 (line in Coconut source)
        corners[2] + "-" * (_coconut_where_x_6 - 2) + corners[3]])  #536 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_box)  #532 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def asciiBox(size: (_coconut.typing.Tuple[int, int])) -> ASCII:  #541 (line in Coconut source)
    """
    asciiBox :: (Int, Int) -> ASCII
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(_box)("++++", size)  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiBox)  #541 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def roundedAsciiBox(size: (_coconut.typing.Tuple[int, int])) -> ASCII:  #548 (line in Coconut source)
    """
    roundedAsciiBox :: (Int, Int) -> ASCII
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of(_box)("/\\\\/", size)  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(roundedAsciiBox)  #548 (line in Coconut source)


def filledBox(c: str, size: (_coconut.typing.Tuple[int, int])) -> ASCII:  #555 (line in Coconut source)
    """
    filledBox :: Char -> (Int, Int) -> ASCII
    """  #558 (line in Coconut source)
    _coconut_where_x_7, _coconut_where_y_7 = max(size[0], 0), max(size[1], 0)  #560 (line in Coconut source)


    return ASCII((_coconut_where_x_7, _coconut_where_y_7), [c * _coconut_where_x_7,] * _coconut_where_y_7)  #559 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(filledBox)  #555 (line in Coconut source)


@_coconut_tco  #563 (line in Coconut source)
def transparentBox(size: (_coconut.typing.Tuple[int, int])) -> ASCII:  #563 (line in Coconut source)
    """
    transparentBox :: (Int, Int) -> ASCII
    """  #566 (line in Coconut source)
    return _coconut_tail_call_of(filledBox)(" ", size)  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transparentBox)  #563 (line in Coconut source)


@_coconut_tco  #570 (line in Coconut source)
def asciiShow(x: T.Any) -> ASCII:  #570 (line in Coconut source)
    """
    asciiShow :: Show a => a -> ASCII
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of(asciiFromLines)([show(x),])  #574 (line in Coconut source)


# asciiNumber :: Int -> ASCII
if not TYPE_CHECKING: _coconut_lazy_annotate_def(asciiShow)  #570 (line in Coconut source)


asciiNumber = asciiShow  #578 (line in Coconut source)


__all__ = ["_coconut_op_U7c_U7c_U7c", "_coconut_op_U3d_U3d_U3d",  #581 (line in Coconut source)
    "ASCII",  #584 (line in Coconut source)
    "ascii",  #585 (line in Coconut source)
    "emptyRect",  #586 (line in Coconut source)
    "asciiXSize",  #587 (line in Coconut source)
    "asciiYSize",  #588 (line in Coconut source)
    "asciiString",  #589 (line in Coconut source)
    "printASCII",  #590 (line in Coconut source)
    "asciiFromLines",  #591 (line in Coconut source)
    "asciiFromString",  #592 (line in Coconut source)
    "HAlign",  #593 (line in Coconut source)
    "HLeft",  #594 (line in Coconut source)
    "HCenter",  #595 (line in Coconut source)
    "HRight",  #596 (line in Coconut source)
    "VAlign",  #597 (line in Coconut source)
    "VTop",  #598 (line in Coconut source)
    "VCenter",  #599 (line in Coconut source)
    "VBottom",  #600 (line in Coconut source)
    "HSep",  #601 (line in Coconut source)
    "HSepEmpty",  #602 (line in Coconut source)
    "HSepSpaces",  #603 (line in Coconut source)
    "HSepString",  #604 (line in Coconut source)
    "VSep",  #605 (line in Coconut source)
    "VSepEmpty",  #606 (line in Coconut source)
    "VSepSpaces",  #607 (line in Coconut source)
    "VSepString",  #608 (line in Coconut source)
    "hSepString",  #609 (line in Coconut source)
    "hSepSize",  #610 (line in Coconut source)
    "vSepString",  #611 (line in Coconut source)
    "vSepSize",  #612 (line in Coconut source)
    "hCatWith",  #613 (line in Coconut source)
    "vCatWith",  #614 (line in Coconut source)
    "hCatTop",  #615 (line in Coconut source)
    "hCatBot",  #616 (line in Coconut source)
    "vCatLeft",  #617 (line in Coconut source)
    "vCatRight",  #618 (line in Coconut source)
    "hExtendWith",  #619 (line in Coconut source)
    "vExtendWith",  #620 (line in Coconut source)
    "hExtendTo",  #621 (line in Coconut source)
    "vExtendTo",  #622 (line in Coconut source)
    "hIndent",  #623 (line in Coconut source)
    "vIndent",  #624 (line in Coconut source)
    "hPad",  #625 (line in Coconut source)
    "vPad",  #626 (line in Coconut source)
    "pad",  #627 (line in Coconut source)
    "hCut",  #628 (line in Coconut source)
    "vCut",  #629 (line in Coconut source)
    "pasteOnto",  #630 (line in Coconut source)
    "pasteOnto_",  #631 (line in Coconut source)
    "pasteOntoRel",  #632 (line in Coconut source)
    "pasteOntoRel_",  #633 (line in Coconut source)
    "tabulate",  #634 (line in Coconut source)
    "MatrixOrder",  #635 (line in Coconut source)
    "RowMajor",  #636 (line in Coconut source)
    "ColMajor",  #637 (line in Coconut source)
    "autoTabulate",  #638 (line in Coconut source)
    "caption",  #639 (line in Coconut source)
    "caption_",  #640 (line in Coconut source)
    "asciiBox",  #641 (line in Coconut source)
    "roundedAsciiBox",  #642 (line in Coconut source)
    "filledBox",  #643 (line in Coconut source)
    "transparentBox",  #644 (line in Coconut source)
    "asciiShow",  #645 (line in Coconut source)
    "asciiNumber"]  #646 (line in Coconut source)
