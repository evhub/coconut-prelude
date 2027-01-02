#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7a836967

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Codec/Xlsx/Types/Drawing/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Xlsx.Types.Drawing (the xlsx package): pictures and charts on a sheet,
each anchored somewhere.

    Drawing([
        simpleAnchorXY((1, 1), cmSize2D(8, 5), picture(1, FileInfo("cat.png", "image/png", png))),
        simpleAnchorXY((1, 12), cmSize2D(12, 8), graphic(2, chart)),
    ])

Haskell's PicNonVisual and GraphNonVisual are what's in them, a
NonVisualDrawingProperties.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.Codec.Xlsx.Types.Drawing.Chart import ChartSpace  #16 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Drawing.Common import Coordinate  #17 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Drawing.Common import LineProperties  #17 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Drawing.Common import NoFill  #17 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Drawing.Common import Point2D  #17 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Drawing.Common import PositiveSize2D  #17 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Drawing.Common import ShapeProperties  #17 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Drawing.Common import Transform2D  #17 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Drawing.Common import UnqCoordinate  #17 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import NAMESPACES  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Attribute  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Child  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Content  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Element  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Invalid  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import Part  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import attributes_of  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import child  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import children  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import document  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import elements_of  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import in_element  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import is_named  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import in_element_or  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import maybe_in_element  #21 (line in Coconut source)
from prelude.Codec.Xlsx.Types.Internal import tag  #21 (line in Coconut source)


class FileInfo(_coconut.NamedTuple("FileInfo", [("filename", 'str'), ("contentType", 'str'), ("contents", 'bytes')])):  #42 (line in Coconut source)
    """
    data FileInfo
    -- a picture, in PNG or any other format that spreadsheets know
    """  #46 (line in Coconut source)


    # Where things are:


    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('filename', 'contentType', 'contents')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        filename: str  #42 (line in Coconut source)
        contentType: str  #42 (line in Coconut source)
        contents: bytes  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filename, contentType, contents,) = _coconut.data_field_getters(3)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filename', 'contentType', 'contents'))  #42 (line in Coconut source)

class Marker(_coconut.NamedTuple("Marker", [("col", '_coconut.typing.Union[T.Annotated[int, Content("xdr:col")]]'), ("colOff", '_coconut.typing.Union[T.Annotated[Coordinate, Content("xdr:colOff")]]'), ("row", '_coconut.typing.Union[T.Annotated[int, Content("xdr:row")]]'), ("rowOff", '_coconut.typing.Union[T.Annotated[Coordinate, Content("xdr:rowOff")]]')]),  #52 (line in Coconut source)
    Part):  #57 (line in Coconut source)
    """
    data Marker
    -- a place in a cell, whose column and row are counted from 0
    """  #61 (line in Coconut source)


    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('col', 'colOff', 'row', 'rowOff')  #52 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        col: T.Annotated[int, Content("xdr:col")]  #52 (line in Coconut source)
        colOff: T.Annotated[Coordinate, Content("xdr:colOff")]  #52 (line in Coconut source)
        row: T.Annotated[int, Content("xdr:row")]  #52 (line in Coconut source)
        rowOff: T.Annotated[Coordinate, Content("xdr:rowOff")]  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (col, colOff, row, rowOff,) = _coconut.data_field_getters(4)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #52 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #52 (line in Coconut source)
        __iter_getitem__ = None  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('col', 'colOff', 'row', 'rowOff'))  #52 (line in Coconut source)

def unqMarker(col: (_coconut.typing.Tuple[int, int]), row: (_coconut.typing.Tuple[int, int])) -> Marker:  #64 (line in Coconut source)
    """
    unqMarker :: (Int, Int) -> (Int, Int) -> Marker
    -- from a column and how far into it, and a row and how far into it
    """  #68 (line in Coconut source)
    return Marker(col[0], UnqCoordinate(col[1]), row[0], UnqCoordinate(row[1]))  #69 (line in Coconut source)


#: data EditAs = EditAsTwoCell | EditAsOneCell | EditAsAbsolute
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unqMarker)  #64 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    EditAs = _coconut.TypeAliasType("EditAs", 'T.Literal["twoCell", "oneCell", "absolute"]')  # type: _coconut.typing.TypeAlias  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    EditAs = _coconut_type_alias('EditAs', 'T.Literal["twoCell", "oneCell", "absolute"]', _coconut.globals())  #73 (line in Coconut source)



class AbsoluteAnchor(_coconut.NamedTuple("AbsoluteAnchor", [("pos", '_coconut.typing.Union[T.Annotated[Point2D, Child("xdr:pos")]]'), ("ext", '_coconut.typing.Union[T.Annotated[PositiveSize2D, Child("xdr:ext")]]')]),  #76 (line in Coconut source)
    Part):  #79 (line in Coconut source)
    """AbsoluteAnchor :: Point2D -> PositiveSize2D -> Anchoring"""  #80 (line in Coconut source)


    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('pos', 'ext')  #76 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        pos: T.Annotated[Point2D, Child("xdr:pos")]  #76 (line in Coconut source)
        ext: T.Annotated[PositiveSize2D, Child("xdr:ext")]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pos, ext,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #76 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #76 (line in Coconut source)
        __iter_getitem__ = None  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pos', 'ext'))  #76 (line in Coconut source)

class OneCellAnchor(_coconut.NamedTuple("OneCellAnchor", [("from_", '_coconut.typing.Union[T.Annotated[Marker, Child("xdr:from")]]'), ("ext", '_coconut.typing.Union[T.Annotated[PositiveSize2D, Child("xdr:ext")]]')]),  #83 (line in Coconut source)
    Part):  #86 (line in Coconut source)
    """OneCellAnchor :: Marker -> PositiveSize2D -> Anchoring"""  #87 (line in Coconut source)


    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ('from_', 'ext')  #83 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        from_: T.Annotated[Marker, Child("xdr:from")]  #83 (line in Coconut source)
        ext: T.Annotated[PositiveSize2D, Child("xdr:ext")]  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (from_, ext,) = _coconut.data_field_getters(2)  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #83 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #83 (line in Coconut source)
        __iter_getitem__ = None  #83 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('from_', 'ext'))  #83 (line in Coconut source)

class TwoCellAnchor(_coconut.NamedTuple("TwoCellAnchor", [("from_", '_coconut.typing.Union[T.Annotated[Marker, Child("xdr:from")]]'), ("to", '_coconut.typing.Union[T.Annotated[Marker, Child("xdr:to")]]'), ("editAs", '_coconut.typing.Union[T.Annotated[EditAs, Attribute(always=True)]]')]),  #90 (line in Coconut source)
    Part):  #94 (line in Coconut source)
    """TwoCellAnchor :: Marker -> Marker -> EditAs -> Anchoring"""  #95 (line in Coconut source)


    #: data Anchoring = AbsoluteAnchor { .. } | OneCellAnchor { .. } | TwoCellAnchor { .. }
    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('from_', 'to', 'editAs')  #90 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #90 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #90 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        from_: T.Annotated[Marker, Child("xdr:from")]  #90 (line in Coconut source)
        to: T.Annotated[Marker, Child("xdr:to")]  #90 (line in Coconut source)
        editAs: T.Annotated[EditAs, Attribute(always=True)]  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (from_, to, editAs,) = _coconut.data_field_getters(3)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #90 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #90 (line in Coconut source)
        __iter_getitem__ = None  #90 (line in Coconut source)
    def __new__(cls,  #90 (line in Coconut source)
        from_: T.Annotated[Marker, Child("xdr:from")],  #91 (line in Coconut source)
        to: T.Annotated[Marker, Child("xdr:to")],  #92 (line in Coconut source)
        editAs: T.Annotated[EditAs, Attribute(always=True)]="twoCell"):  #93 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (from_, to, editAs))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #90 (line in Coconut source)
        _field_defaults = {"editAs": __new__.__defaults__[0]}  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('from_', 'to', 'editAs'))  #90 (line in Coconut source)

if TYPE_CHECKING:  #99 (line in Coconut source)
    Anchoring = _coconut.TypeAliasType("Anchoring", '_coconut.typing.Union[AbsoluteAnchor, OneCellAnchor, TwoCellAnchor]')  # type: _coconut.typing.TypeAlias  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    Anchoring = _coconut_type_alias('Anchoring', '_coconut.typing.Union[AbsoluteAnchor, OneCellAnchor, TwoCellAnchor]', _coconut.globals())  #99 (line in Coconut source)


_ANCHORINGS: T.Dict[str, T.Any] = {  #101 (line in Coconut source)
    "xdr:absoluteAnchor": AbsoluteAnchor,  #102 (line in Coconut source)
    "xdr:oneCellAnchor": OneCellAnchor,  #103 (line in Coconut source)
    "xdr:twoCellAnchor": TwoCellAnchor}  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


# What's there:


class NonVisualDrawingProperties(_coconut.NamedTuple("NonVisualDrawingProperties", [("id", 'int'), ("name", 'str'), ("description", '_coconut.typing.Union[T.Annotated[_coconut.typing.Optional[str], Attribute("descr")]]'), ("hidden", 'bool'), ("title", '_coconut.typing.Optional[str]')]),  #111 (line in Coconut source)
    Part):  #117 (line in Coconut source)
    """
    data NonVisualDrawingProperties
    -- each thing in a drawing has an id of its own (a DrawingElementId)
    """  #121 (line in Coconut source)


    #: data FillMode = FillTile | FillStretch
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('id', 'name', 'description', 'hidden', 'title')  #111 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        id: int  #111 (line in Coconut source)
        name: str  #111 (line in Coconut source)
        description: T.Annotated[_coconut.typing.Optional[str], Attribute("descr")]  #111 (line in Coconut source)
        hidden: bool  #111 (line in Coconut source)
        title: _coconut.typing.Optional[str]  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (id, name, description, hidden, title,) = _coconut.data_field_getters(5)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #111 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #111 (line in Coconut source)
        __iter_getitem__ = None  #111 (line in Coconut source)
    def __new__(cls,  #111 (line in Coconut source)
        id: int,  #112 (line in Coconut source)
        name: str,  #113 (line in Coconut source)
        description: T.Annotated[_coconut.typing.Optional[str], Attribute("descr")]=None,  #114 (line in Coconut source)
        hidden: bool=False,  #115 (line in Coconut source)
        title: _coconut.typing.Optional[str]=None):  #116 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (id, name, description, hidden, title))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #111 (line in Coconut source)
        _field_defaults = {"description": __new__.__defaults__[0], "hidden": __new__.__defaults__[1], "title": __new__.__defaults__[2]}  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('id', 'name', 'description', 'hidden', 'title'))  #111 (line in Coconut source)

if TYPE_CHECKING:  #125 (line in Coconut source)
    FillMode = _coconut.TypeAliasType("FillMode", 'T.Literal["tile", "stretch"]')  # type: _coconut.typing.TypeAlias  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    FillMode = _coconut_type_alias('FillMode', 'T.Literal["tile", "stretch"]', _coconut.globals())  #125 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #128 (line in Coconut source)
if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_fields_BlipFillProperties(_coconut.typing.Tuple['_coconut.typing.Optional[_coconut_typevar_A_0]', '_coconut.typing.Optional[FillMode]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __match_args__ = ('imageInfo', 'fillMode')  #128 (line in Coconut source)
        def __new__(cls, imageInfo: '_coconut.typing.Optional[_coconut_typevar_A_0]', fillMode: '_coconut.typing.Optional[FillMode]'):  #128 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def imageInfo(self) -> '_coconut.typing.Optional[_coconut_typevar_A_0]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def fillMode(self) -> '_coconut.typing.Optional[FillMode]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields_BlipFillProperties(_coconut.NamedTuple("BlipFillProperties", [("imageInfo", '_coconut.typing.Optional[_coconut_typevar_A_0]'), ("fillMode", '_coconut.typing.Optional[FillMode]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class BlipFillProperties(_coconut_data_fields_BlipFillProperties[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
    """
    data BlipFillProperties a
    """  #131 (line in Coconut source)


    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('imageInfo', 'fillMode')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        imageInfo: _coconut.typing.Optional[_coconut_typevar_A_0]  #128 (line in Coconut source)
        fillMode: _coconut.typing.Optional[FillMode]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (imageInfo, fillMode,) = _coconut.data_field_getters(2)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    def __new__(cls, imageInfo: _coconut.typing.Optional[_coconut_typevar_A_0]=None, fillMode: _coconut.typing.Optional[FillMode]=None):  #128 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (imageInfo, fillMode))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #128 (line in Coconut source)
        _field_defaults = {"imageInfo": __new__.__defaults__[0], "fillMode": __new__.__defaults__[1]}  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('imageInfo', 'fillMode'))  #128 (line in Coconut source)

_coconut_typevar_P_0 = _coconut.typing.TypeVar("_coconut_typevar_P_0", infer_variance=True)  #134 (line in Coconut source)
if TYPE_CHECKING:  #134 (line in Coconut source)
    class _coconut_data_fields_Picture(_coconut.typing.Tuple['NonVisualDrawingProperties', 'BlipFillProperties[_coconut_typevar_P_0]', 'ShapeProperties', '_coconut.typing.Optional[str]', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_0]):  #134 (line in Coconut source)
        __match_args__ = ('nonVisual', 'blipFill', 'shapeProperties', 'macro', 'published')  #134 (line in Coconut source)
        def __new__(cls,  #134 (line in Coconut source)
            nonVisual: 'NonVisualDrawingProperties',  #135 (line in Coconut source)
            blipFill: 'BlipFillProperties[_coconut_typevar_P_0]',  #136 (line in Coconut source)
            shapeProperties: 'ShapeProperties',  #137 (line in Coconut source)
            macro: '_coconut.typing.Optional[str]',  #138 (line in Coconut source)
            published: 'bool'):  #139 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def nonVisual(self) -> 'NonVisualDrawingProperties':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def blipFill(self) -> 'BlipFillProperties[_coconut_typevar_P_0]':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def shapeProperties(self) -> 'ShapeProperties':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def macro(self) -> '_coconut.typing.Optional[str]':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
        @_coconut.property  #134 (line in Coconut source)
        def published(self) -> 'bool':  #134 (line in Coconut source)
            raise _coconut.NotImplementedError()  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    class _coconut_data_fields_Picture(_coconut.NamedTuple("Picture", [("nonVisual", 'NonVisualDrawingProperties'), ("blipFill", 'BlipFillProperties[_coconut_typevar_P_0]'), ("shapeProperties", 'ShapeProperties'), ("macro", '_coconut.typing.Optional[str]'), ("published", 'bool')]), _coconut.typing.Generic[_coconut_typevar_P_0]):  #134 (line in Coconut source)
        __slots__ = ()  #134 (line in Coconut source)
class Picture(_coconut_data_fields_Picture[_coconut_typevar_P_0], _coconut.typing.Generic[_coconut_typevar_P_0]):  #134 (line in Coconut source)
    """Picture :: .. -> DrawingObject p g"""  #141 (line in Coconut source)


    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('nonVisual', 'blipFill', 'shapeProperties', 'macro', 'published')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        nonVisual: NonVisualDrawingProperties  #134 (line in Coconut source)
        blipFill: BlipFillProperties[_coconut_typevar_P_0]  #134 (line in Coconut source)
        shapeProperties: ShapeProperties  #134 (line in Coconut source)
        macro: _coconut.typing.Optional[str]  #134 (line in Coconut source)
        published: bool  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nonVisual, blipFill, shapeProperties, macro, published,) = _coconut.data_field_getters(5)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    def __new__(cls,  #134 (line in Coconut source)
        nonVisual: NonVisualDrawingProperties,  #135 (line in Coconut source)
        blipFill: BlipFillProperties[_coconut_typevar_P_0],  #136 (line in Coconut source)
        shapeProperties: ShapeProperties,  #137 (line in Coconut source)
        macro: _coconut.typing.Optional[str]=None,  #138 (line in Coconut source)
        published: bool=False):  #139 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (nonVisual, blipFill, shapeProperties, macro, published))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1]}  #134 (line in Coconut source)
        _field_defaults = {"macro": __new__.__defaults__[0], "published": __new__.__defaults__[1]}  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nonVisual', 'blipFill', 'shapeProperties', 'macro', 'published'))  #134 (line in Coconut source)

_coconut_typevar_G_0 = _coconut.typing.TypeVar("_coconut_typevar_G_0", infer_variance=True)  #144 (line in Coconut source)
if TYPE_CHECKING:  #144 (line in Coconut source)
    class _coconut_data_fields_Graphic(_coconut.typing.Tuple['NonVisualDrawingProperties', '_coconut_typevar_G_0', 'Transform2D'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_G_0]):  #144 (line in Coconut source)
        __match_args__ = ('nonVisual', 'chartSpace', 'transform')  #144 (line in Coconut source)
        def __new__(cls,  #144 (line in Coconut source)
            nonVisual: 'NonVisualDrawingProperties',  #145 (line in Coconut source)
            chartSpace: '_coconut_typevar_G_0',  #146 (line in Coconut source)
            transform: 'Transform2D'):  #147 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #144 (line in Coconut source)
        @_coconut.property  #144 (line in Coconut source)
        def nonVisual(self) -> 'NonVisualDrawingProperties':  #144 (line in Coconut source)
            raise _coconut.NotImplementedError()  #144 (line in Coconut source)
        @_coconut.property  #144 (line in Coconut source)
        def chartSpace(self) -> '_coconut_typevar_G_0':  #144 (line in Coconut source)
            raise _coconut.NotImplementedError()  #144 (line in Coconut source)
        @_coconut.property  #144 (line in Coconut source)
        def transform(self) -> 'Transform2D':  #144 (line in Coconut source)
            raise _coconut.NotImplementedError()  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    class _coconut_data_fields_Graphic(_coconut.NamedTuple("Graphic", [("nonVisual", 'NonVisualDrawingProperties'), ("chartSpace", '_coconut_typevar_G_0'), ("transform", 'Transform2D')]), _coconut.typing.Generic[_coconut_typevar_G_0]):  #144 (line in Coconut source)
        __slots__ = ()  #144 (line in Coconut source)
class Graphic(_coconut_data_fields_Graphic[_coconut_typevar_G_0], _coconut.typing.Generic[_coconut_typevar_G_0]):  #144 (line in Coconut source)
    """Graphic :: GraphNonVisual -> g -> Transform2D -> DrawingObject p g"""  #149 (line in Coconut source)


    #: data DrawingObject p g = Picture { .. } | Graphic { .. }
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('nonVisual', 'chartSpace', 'transform')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        nonVisual: NonVisualDrawingProperties  #144 (line in Coconut source)
        chartSpace: _coconut_typevar_G_0  #144 (line in Coconut source)
        transform: Transform2D  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nonVisual, chartSpace, transform,) = _coconut.data_field_getters(3)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    def __new__(cls,  #144 (line in Coconut source)
        nonVisual: NonVisualDrawingProperties,  #145 (line in Coconut source)
        chartSpace: _coconut_typevar_G_0,  #146 (line in Coconut source)
        transform: Transform2D=Transform2D()):  #147 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (nonVisual, chartSpace, transform))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #144 (line in Coconut source)
        _field_defaults = {"transform": __new__.__defaults__[0]}  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nonVisual', 'chartSpace', 'transform'))  #144 (line in Coconut source)

_coconut_typevar_P_1 = _coconut.typing.TypeVar("_coconut_typevar_P_1", infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_G_1 = _coconut.typing.TypeVar("_coconut_typevar_G_1", infer_variance=True)  #153 (line in Coconut source)
if TYPE_CHECKING:  #153 (line in Coconut source)
    DrawingObject = _coconut.TypeAliasType("DrawingObject", '_coconut.typing.Union[Picture[_coconut_typevar_P_1], Graphic[_coconut_typevar_G_1]]', type_params=(_coconut_typevar_P_1, _coconut_typevar_G_1,))  # type: _coconut.typing.TypeAlias  #153 (line in Coconut source)
else:  #153 (line in Coconut source)
    DrawingObject = _coconut_type_alias('DrawingObject', '_coconut.typing.Union[Picture[_coconut_typevar_P_1], Graphic[_coconut_typevar_G_1]]', _coconut.globals(), None, None, (_coconut_typevar_P_1, _coconut_typevar_G_1,))  #153 (line in Coconut source)



class ClientData(_coconut.NamedTuple("ClientData", [("locksWithSheet", '_coconut.typing.Union[T.Annotated[bool, Attribute("fLocksWithSheet")]]'), ("printsWithSheet", '_coconut.typing.Union[T.Annotated[bool, Attribute("fPrintsWithSheet")]]')]),  #156 (line in Coconut source)
    Part):  #159 (line in Coconut source)
    """data ClientData"""  #160 (line in Coconut source)


    __slots__ = ()  #156 (line in Coconut source)
    _coconut_is_data = True  #156 (line in Coconut source)
    __match_args__ = ('locksWithSheet', 'printsWithSheet')  #156 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #156 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #156 (line in Coconut source)
    def __eq__(self, other):  #156 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #156 (line in Coconut source)
    def __hash__(self):  #156 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        locksWithSheet: T.Annotated[bool, Attribute("fLocksWithSheet")]  #156 (line in Coconut source)
        printsWithSheet: T.Annotated[bool, Attribute("fPrintsWithSheet")]  #156 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #156 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #156 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #156 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #156 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #156 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (locksWithSheet, printsWithSheet,) = _coconut.data_field_getters(2)  #156 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #156 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #156 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #156 (line in Coconut source)
        __iter_getitem__ = None  #156 (line in Coconut source)
    def __new__(cls,  #156 (line in Coconut source)
        locksWithSheet: T.Annotated[bool, Attribute("fLocksWithSheet")]=True,  #157 (line in Coconut source)
        printsWithSheet: T.Annotated[bool, Attribute("fPrintsWithSheet")]=True):  #158 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (locksWithSheet, printsWithSheet))  #156 (line in Coconut source)
    if not TYPE_CHECKING:  #156 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #156 (line in Coconut source)
        _field_defaults = {"locksWithSheet": __new__.__defaults__[0], "printsWithSheet": __new__.__defaults__[1]}  #156 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('locksWithSheet', 'printsWithSheet'))  #156 (line in Coconut source)

_coconut_typevar_P_2 = _coconut.typing.TypeVar("_coconut_typevar_P_2", infer_variance=True)  #163 (line in Coconut source)
_coconut_typevar_G_2 = _coconut.typing.TypeVar("_coconut_typevar_G_2", infer_variance=True)  #163 (line in Coconut source)
if TYPE_CHECKING:  #163 (line in Coconut source)
    class _coconut_data_fields_Anchor(_coconut.typing.Tuple['Anchoring', 'DrawingObject[_coconut_typevar_P_2, _coconut_typevar_G_2]', 'ClientData'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_2, _coconut_typevar_G_2]):  #163 (line in Coconut source)
        __match_args__ = ('anchoring', 'object', 'clientData')  #163 (line in Coconut source)
        def __new__(cls,  #163 (line in Coconut source)
            anchoring: 'Anchoring',  #164 (line in Coconut source)
            object: 'DrawingObject[_coconut_typevar_P_2, _coconut_typevar_G_2]',  #165 (line in Coconut source)
            clientData: 'ClientData'):  #166 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #163 (line in Coconut source)
        @_coconut.property  #163 (line in Coconut source)
        def anchoring(self) -> 'Anchoring':  #163 (line in Coconut source)
            raise _coconut.NotImplementedError()  #163 (line in Coconut source)
        @_coconut.property  #163 (line in Coconut source)
        def object(self) -> 'DrawingObject[_coconut_typevar_P_2, _coconut_typevar_G_2]':  #163 (line in Coconut source)
            raise _coconut.NotImplementedError()  #163 (line in Coconut source)
        @_coconut.property  #163 (line in Coconut source)
        def clientData(self) -> 'ClientData':  #163 (line in Coconut source)
            raise _coconut.NotImplementedError()  #163 (line in Coconut source)
else:  #163 (line in Coconut source)
    class _coconut_data_fields_Anchor(_coconut.NamedTuple("Anchor", [("anchoring", 'Anchoring'), ("object", 'DrawingObject[_coconut_typevar_P_2, _coconut_typevar_G_2]'), ("clientData", 'ClientData')]), _coconut.typing.Generic[_coconut_typevar_P_2, _coconut_typevar_G_2]):  #163 (line in Coconut source)
        __slots__ = ()  #163 (line in Coconut source)
class Anchor(_coconut_data_fields_Anchor[_coconut_typevar_P_2, _coconut_typevar_G_2], _coconut.typing.Generic[_coconut_typevar_P_2, _coconut_typevar_G_2]):  #163 (line in Coconut source)
    """data Anchor p g"""  #168 (line in Coconut source)


    __slots__ = ()  #163 (line in Coconut source)
    _coconut_is_data = True  #163 (line in Coconut source)
    __match_args__ = ('anchoring', 'object', 'clientData')  #163 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #163 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #163 (line in Coconut source)
    def __eq__(self, other):  #163 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #163 (line in Coconut source)
    def __hash__(self):  #163 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        anchoring: Anchoring  #163 (line in Coconut source)
        object: DrawingObject[_coconut_typevar_P_2, _coconut_typevar_G_2]  #163 (line in Coconut source)
        clientData: ClientData  #163 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #163 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #163 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #163 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #163 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #163 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #163 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anchoring, object, clientData,) = _coconut.data_field_getters(3)  #163 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #163 (line in Coconut source)
    def __new__(cls,  #163 (line in Coconut source)
        anchoring: Anchoring,  #164 (line in Coconut source)
        object: DrawingObject[_coconut_typevar_P_2, _coconut_typevar_G_2],  #165 (line in Coconut source)
        clientData: ClientData=ClientData()):  #166 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (anchoring, object, clientData))  #163 (line in Coconut source)
    if not TYPE_CHECKING:  #163 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #163 (line in Coconut source)
        _field_defaults = {"clientData": __new__.__defaults__[0]}  #163 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anchoring', 'object', 'clientData'))  #163 (line in Coconut source)

_coconut_typevar_P_3 = _coconut.typing.TypeVar("_coconut_typevar_P_3", default='FileInfo', infer_variance=True)  # type: ignore  #171 (line in Coconut source)
_coconut_typevar_G_3 = _coconut.typing.TypeVar("_coconut_typevar_G_3", default='ChartSpace', infer_variance=True)  # type: ignore  #171 (line in Coconut source)
if TYPE_CHECKING:  #171 (line in Coconut source)
    class _coconut_data_fields_Drawing(_coconut.typing.Tuple['_coconut.typing.Sequence[Anchor[_coconut_typevar_P_3, _coconut_typevar_G_3]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_P_3, _coconut_typevar_G_3]):  #171 (line in Coconut source)
        __match_args__ = ('anchors',)  #171 (line in Coconut source)
        def __new__(cls, anchors: '_coconut.typing.Sequence[Anchor[_coconut_typevar_P_3, _coconut_typevar_G_3]]'):  #171 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #171 (line in Coconut source)
        @_coconut.property  #171 (line in Coconut source)
        def anchors(self) -> '_coconut.typing.Sequence[Anchor[_coconut_typevar_P_3, _coconut_typevar_G_3]]':  #171 (line in Coconut source)
            raise _coconut.NotImplementedError()  #171 (line in Coconut source)
else:  #171 (line in Coconut source)
    class _coconut_data_fields_Drawing(_coconut.NamedTuple("Drawing", [("anchors", '_coconut.typing.Sequence[Anchor[_coconut_typevar_P_3, _coconut_typevar_G_3]]')]), _coconut.typing.Generic[_coconut_typevar_P_3, _coconut_typevar_G_3]):  #171 (line in Coconut source)
        __slots__ = ()  #171 (line in Coconut source)
class Drawing(_coconut_data_fields_Drawing[_coconut_typevar_P_3, _coconut_typevar_G_3], _coconut.typing.Generic[_coconut_typevar_P_3, _coconut_typevar_G_3]):  #171 (line in Coconut source)
    """
    data GenericDrawing p g = Drawing { _xdrAnchors :: [Anchor p g] }
    type Drawing = GenericDrawing FileInfo ChartSpace
    """  #175 (line in Coconut source)


    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('anchors',)  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        anchors: _coconut.typing.Sequence[Anchor[_coconut_typevar_P_3, _coconut_typevar_G_3]]  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (anchors,) = _coconut.data_field_getters(1)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('anchors',))  #171 (line in Coconut source)

def picture(i: int, file: FileInfo) -> Picture[FileInfo]:  #178 (line in Coconut source)
    """
    picture :: DrawingElementId -> FileInfo -> DrawingObject FileInfo c
    """  #181 (line in Coconut source)
    return Picture(  #182 (line in Coconut source)
        NonVisualDrawingProperties(i, file.filename),  #183 (line in Coconut source)
        BlipFillProperties(file, "stretch"),  #184 (line in Coconut source)
        ShapeProperties(  #185 (line in Coconut source)
            geometry="rect", fill=NoFill(), outline=LineProperties(NoFill())))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(picture)  #178 (line in Coconut source)


def graphic(i: int, chart: ChartSpace) -> Graphic[ChartSpace]:  #191 (line in Coconut source)
    """A chart's Graphic, with a name made from its number (not in Haskell)."""  #192 (line in Coconut source)
    return Graphic(NonVisualDrawingProperties(i, f"Chart {i}"), chart)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(graphic)  #191 (line in Coconut source)


def extractPictures(drawing: Drawing) -> T.List[(_coconut.typing.Tuple[Anchoring, FileInfo])]:  #196 (line in Coconut source)
    """
    extractPictures :: Drawing -> [(Anchoring, FileInfo)]
    """  #199 (line in Coconut source)
    return [(  #200 (line in Coconut source)
            anchor.anchoring,  #202 (line in Coconut source)
            anchor.object.blipFill.imageInfo  #203 (line in Coconut source)
        ) for anchor in drawing.anchors  #204 (line in Coconut source)
        if (_coconut.isinstance)(anchor.object, Picture)  #205 (line in Coconut source)
        and anchor.object.blipFill.imageInfo is not None]  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extractPictures)  #196 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.TypeVar("_coconut_typevar_P_4", infer_variance=True)  #210 (line in Coconut source)
_coconut_typevar_G_4 = _coconut.typing.TypeVar("_coconut_typevar_G_4", infer_variance=True)  #210 (line in Coconut source)

def simpleAnchorXY(  #210 (line in Coconut source)
    place: (_coconut.typing.Tuple[int, int]),  #211 (line in Coconut source)
    size: PositiveSize2D,  #212 (line in Coconut source)
    obj: DrawingObject[_coconut_typevar_P_4, _coconut_typevar_G_4]  #213 (line in Coconut source)
    ) -> Anchor[_coconut_typevar_P_4, _coconut_typevar_G_4]:  #214 (line in Coconut source)
    """
    simpleAnchorXY :: (Int, Int) -> PositiveSize2D -> DrawingObject p g -> Anchor p g
    -- in the corner of a cell, whose column and row are counted from 0
    """  #218 (line in Coconut source)
    return Anchor(OneCellAnchor(unqMarker((place[0], 0), (place[1], 0)), size), obj)  #219 (line in Coconut source)


# As XML, where pictures and charts are the ids of their files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleAnchorXY)  #210 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _object_element(obj: DrawingObject[str, str]) -> str:  #225 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #225 (line in Coconut source)
            if _coconut.isinstance(obj, Picture) or _coconut.isinstance(obj, Graphic):  #225 (line in Coconut source)
                pass  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(obj)  #225 (line in Coconut source)
        if _coconut.isinstance(obj, Picture):  #227 (line in Coconut source)
            _coconut_case_nonVisual_0 = obj.nonVisual  #227 (line in Coconut source)
            blipFill = obj.blipFill  #227 (line in Coconut source)
            shape = obj.shapeProperties  #227 (line in Coconut source)
            macro = obj.macro  #227 (line in Coconut source)
            published = obj.published  #227 (line in Coconut source)
            return tag(  #227 (line in Coconut source)
                "xdr:pic",  #228 (line in Coconut source)
                {"macro": macro, "fPublished": published or None},  #229 (line in Coconut source)
                tag(  #230 (line in Coconut source)
                    "xdr:nvPicPr", {}, _coconut_case_nonVisual_0.__toXML__("xdr:cNvPr"), tag("xdr:cNvPicPr", {})),  #231 (line in Coconut source)
                tag(  #233 (line in Coconut source)
                    "xdr:blipFill", {},  #234 (line in Coconut source)
                    "" if blipFill.imageInfo is None  #236 (line in Coconut source)
                    else tag("a:blip", {"r:embed": blipFill.imageInfo}),  #237 (line in Coconut source)
                    "" if blipFill.fillMode is None else tag("a:" + blipFill.fillMode, {})),  #238 (line in Coconut source)
                shape.__toXML__("xdr:spPr"))  #240 (line in Coconut source)
        if _coconut.isinstance(obj, Graphic):  #242 (line in Coconut source)
            _coconut_case_nonVisual_1 = obj.nonVisual  #242 (line in Coconut source)
            ref = obj.chartSpace  #242 (line in Coconut source)
            transform = obj.transform  #242 (line in Coconut source)
            return tag(  #242 (line in Coconut source)
                "xdr:graphicFrame", {},  #243 (line in Coconut source)
                tag(  #245 (line in Coconut source)
                    "xdr:nvGraphicFramePr", {},  #246 (line in Coconut source)
                    _coconut_case_nonVisual_1.__toXML__("xdr:cNvPr"),  #248 (line in Coconut source)
                    tag("xdr:cNvGraphicFramePr", {})),  #249 (line in Coconut source)
                transform.__toXML__("xdr:xfrm"),  #251 (line in Coconut source)
                tag(  #252 (line in Coconut source)
                    "a:graphic", {},  #253 (line in Coconut source)
                    tag(  #255 (line in Coconut source)
                        "a:graphicData",  #256 (line in Coconut source)
                        {"uri": NAMESPACES["c"]},  #257 (line in Coconut source)
                        tag("c:chart", {"r:id": ref}))))  #258 (line in Coconut source)


        raise _coconut.NotImplementedError  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('1 obj', {"obj": 'DrawingObject[str, str]', "return": 'str'})  #225 (line in Coconut source)
    def _object_element(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not _coconut_match_check_0:  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Picture):  #227 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Picture and _coconut.len(_coconut_match_temp_0) == 5 else _coconut_match_data_fields(_coconut_match_temp_0, Picture, 'Picture', 5)  #227 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_nonVisual = _coconut_match_temp_1[0]  #227 (line in Coconut source)
                        _coconut_match_set_name_blipFill = _coconut_match_temp_1[1]  #227 (line in Coconut source)
                        _coconut_match_set_name_shape = _coconut_match_temp_1[2]  #227 (line in Coconut source)
                        _coconut_match_set_name_macro = _coconut_match_temp_1[3]  #227 (line in Coconut source)
                        _coconut_match_set_name_published = _coconut_match_temp_1[4]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_0 = True  #227 (line in Coconut source)
            if _coconut_match_check_0:  #227 (line in Coconut source)
                nonVisual = _coconut_match_set_name_nonVisual  #227 (line in Coconut source)
                blipFill = _coconut_match_set_name_blipFill  #227 (line in Coconut source)
                shape = _coconut_match_set_name_shape  #227 (line in Coconut source)
                macro = _coconut_match_set_name_macro  #227 (line in Coconut source)
                published = _coconut_match_set_name_published  #227 (line in Coconut source)

                return _coconut_tail_call_of(tag)(  #227 (line in Coconut source)
                    "xdr:pic",  #228 (line in Coconut source)
                    {"macro": macro, "fPublished": published or None},  #229 (line in Coconut source)
                    tag(  #230 (line in Coconut source)
                        "xdr:nvPicPr", {}, nonVisual.__toXML__("xdr:cNvPr"), tag("xdr:cNvPicPr", {})),  #231 (line in Coconut source)
                    tag(  #233 (line in Coconut source)
                        "xdr:blipFill", {},  #234 (line in Coconut source)
                        "" if blipFill.imageInfo is None  #236 (line in Coconut source)
                        else tag("a:blip", {"r:embed": blipFill.imageInfo}),  #237 (line in Coconut source)
                        "" if blipFill.fillMode is None else tag("a:" + blipFill.fillMode, {})),  #238 (line in Coconut source)
                    shape.__toXML__("xdr:spPr"))  #240 (line in Coconut source)

        if not _coconut_match_check_0:  #242 (line in Coconut source)
            if _coconut_match_args_len == 1:  #242 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #242 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Graphic):  #242 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Graphic and _coconut.len(_coconut_match_temp_2) == 3 else _coconut_match_data_fields(_coconut_match_temp_2, Graphic, 'Graphic', 3)  #242 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #242 (line in Coconut source)
                        _coconut_match_set_name_nonVisual = _coconut_match_temp_3[0]  #242 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_3[1]  #242 (line in Coconut source)
                        _coconut_match_set_name_transform = _coconut_match_temp_3[2]  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_0 = True  #242 (line in Coconut source)
            if _coconut_match_check_0:  #242 (line in Coconut source)
                nonVisual = _coconut_match_set_name_nonVisual  #242 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #242 (line in Coconut source)
                transform = _coconut_match_set_name_transform  #242 (line in Coconut source)

                return _coconut_tail_call_of(tag)(  #242 (line in Coconut source)
                    "xdr:graphicFrame", {},  #243 (line in Coconut source)
                    tag(  #245 (line in Coconut source)
                        "xdr:nvGraphicFramePr", {},  #246 (line in Coconut source)
                        nonVisual.__toXML__("xdr:cNvPr"),  #248 (line in Coconut source)
                        tag("xdr:cNvGraphicFramePr", {})),  #249 (line in Coconut source)
                    transform.__toXML__("xdr:xfrm"),  #251 (line in Coconut source)
                    tag(  #252 (line in Coconut source)
                        "a:graphic", {},  #253 (line in Coconut source)
                        tag(  #255 (line in Coconut source)
                            "a:graphicData",  #256 (line in Coconut source)
                            {"uri": NAMESPACES["c"]},  #257 (line in Coconut source)
                            tag("c:chart", {"r:id": ref}))))  #258 (line in Coconut source)



        if _coconut_match_check_0 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _object_element', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)




@_coconut_tco  #264 (line in Coconut source)
def _anchor_element(anchor: Anchor[str, str]) -> str:  #264 (line in Coconut source)
    return _coconut_tail_call_of(tag)(  #265 (line in Coconut source)
        next(  #266 (line in Coconut source)
            (name for name, tp in _ANCHORINGS.items() if (isinstance)(anchor.anchoring, tp))),  #267 (line in Coconut source)
        attributes_of(anchor.anchoring),  #269 (line in Coconut source)
        elements_of(anchor.anchoring),  #270 (line in Coconut source)
        _object_element(anchor.object),  #271 (line in Coconut source)
        anchor.clientData.__toXML__("xdr:clientData"))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_anchor_element)  #264 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def drawingToDocument(drawing: Drawing[str, str]) -> bytes:  #276 (line in Coconut source)
    """
    toDocument :: UnresolvedDrawing -> Document
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(document)("xdr a r c", "xdr:wsDr", {}, *map(_anchor_element, drawing.anchors))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawingToDocument)  #276 (line in Coconut source)


def _inside(element: Element, *names: str) -> Element:  #283 (line in Coconut source)
    found = children(element, *names)  #284 (line in Coconut source)
    if not found:  #285 (line in Coconut source)
        raise Invalid(f"no {names[-1]}")  #286 (line in Coconut source)
    return found[0]  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #283 (line in Coconut source)


def _read_picture(element: Element) -> Picture[str]:  #290 (line in Coconut source)
    _coconut_where_fill_0 = _inside(element, "xdr:blipFill")  #310 (line in Coconut source)


    return Picture(  #291 (line in Coconut source)
        NonVisualDrawingProperties.__fromXML__(  #292 (line in Coconut source)
            _inside(element, "xdr:nvPicPr", "xdr:cNvPr")),  #293 (line in Coconut source)
        BlipFillProperties(  #295 (line in Coconut source)
            next((  #296 (line in Coconut source)
                found for blip in children(_coconut_where_fill_0, "a:blip")  #297 (line in Coconut source)
                for found in (maybe_in_element(blip, "r:embed", str),) if found)  #298 (line in Coconut source)
            , None), (  #299 (line in Coconut source)
                "stretch" if child(_coconut_where_fill_0, "a:stretch") is not None  #301 (line in Coconut source)
                else "tile" if child(_coconut_where_fill_0, "a:tile") is not None  #302 (line in Coconut source)
                else None)),  #303 (line in Coconut source)
        ShapeProperties.__fromXML__(_inside(element, "xdr:spPr")),  #306 (line in Coconut source)
        maybe_in_element(element, "macro", str),  #307 (line in Coconut source)
        in_element_or(element, "fPublished", bool, False))  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_picture)  #290 (line in Coconut source)


def _read_graphic(element: Element) -> Graphic[str]:  #313 (line in Coconut source)
    return Graphic(  #314 (line in Coconut source)
        NonVisualDrawingProperties.__fromXML__(  #315 (line in Coconut source)
            _inside(element, "xdr:nvGraphicFramePr", "xdr:cNvPr")),  #316 (line in Coconut source)
        in_element(  #318 (line in Coconut source)
            _inside(element, "a:graphic", "a:graphicData", "c:chart"), "r:id", str),  #319 (line in Coconut source)
        Transform2D.__fromXML__(_inside(element, "xdr:xfrm")))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_graphic)  #313 (line in Coconut source)


def _read_anchor(anchoring: T.Any, element: Element) -> _coconut.typing.Iterable[Anchor[str, str]]:  #325 (line in Coconut source)
    # (only one with something that's known here is kept: others are shapes and groups)
    data_element = child(element, "xdr:clientData")  #327 (line in Coconut source)
    client_data = (  #328 (line in Coconut source)
        ClientData() if data_element is None else ClientData.__fromXML__(data_element))  #329 (line in Coconut source)
    return [  #331 (line in Coconut source)
        Anchor(anchoring.__fromXML__(element), read(el), client_data)  #332 (line in Coconut source)
        for el in element  #333 (line in Coconut source)
        for name, read in (  #334 (line in Coconut source)
            ("xdr:pic", _read_picture),  #335 (line in Coconut source)
            ("xdr:graphicFrame", _read_graphic)) if  #336 (line in Coconut source)
        (is_named)(el, name)]  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_anchor)  #325 (line in Coconut source)


def drawingFromElement(element: Element) -> Drawing[str, str]:  #342 (line in Coconut source)
    """
    fromCursor :: Cursor -> [UnresolvedDrawing]
    """  #345 (line in Coconut source)
    return Drawing([  #346 (line in Coconut source)
        anchor for el in element  #347 (line in Coconut source)
        for name, tp in _ANCHORINGS.items() if (is_named)(el, name)  #348 (line in Coconut source)
        for anchor in _read_anchor(tp, el)])  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawingFromElement)  #342 (line in Coconut source)


__all__ = [  #353 (line in Coconut source)
    "FileInfo",  #354 (line in Coconut source)
    "Marker",  #355 (line in Coconut source)
    "unqMarker",  #356 (line in Coconut source)
    "EditAs",  #357 (line in Coconut source)
    "AbsoluteAnchor",  #358 (line in Coconut source)
    "OneCellAnchor",  #359 (line in Coconut source)
    "TwoCellAnchor",  #360 (line in Coconut source)
    "Anchoring",  #361 (line in Coconut source)
    "NonVisualDrawingProperties",  #362 (line in Coconut source)
    "FillMode",  #363 (line in Coconut source)
    "BlipFillProperties",  #364 (line in Coconut source)
    "Picture",  #365 (line in Coconut source)
    "Graphic",  #366 (line in Coconut source)
    "DrawingObject",  #367 (line in Coconut source)
    "ClientData",  #368 (line in Coconut source)
    "Anchor",  #369 (line in Coconut source)
    "Drawing",  #370 (line in Coconut source)
    "picture",  #371 (line in Coconut source)
    "graphic",  #372 (line in Coconut source)
    "extractPictures",  #373 (line in Coconut source)
    "simpleAnchorXY",  #374 (line in Coconut source)
    "drawingToDocument",  #375 (line in Coconut source)
    "drawingFromElement"]  #376 (line in Coconut source)
