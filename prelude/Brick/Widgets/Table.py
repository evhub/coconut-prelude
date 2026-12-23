#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4a90e6cf

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Brick/Widgets/Table.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Brick.Widgets.Table: rows and columns of widgets, with borders between them.

    table([[str_("a"), str_("long")], [str_("b"), str_("c")]]) |> alignRight$(1) |> renderTable
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.Brick.Types.Common import Edges  #9 (line in Coconut source)
from prelude.Brick.Types.Internal import Context  #10 (line in Coconut source)
from prelude.Brick.Types.Internal import Fixed  #10 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderM  #10 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #10 (line in Coconut source)
from prelude.Brick.Types.Internal import Result  #10 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #10 (line in Coconut source)
from prelude.Brick.Widgets.Border import hBorder  #11 (line in Coconut source)
from prelude.Brick.Widgets.Border import joinableBorder  #11 (line in Coconut source)
from prelude.Brick.Widgets.Border import vBorder  #11 (line in Coconut source)
from prelude.Brick.Widgets.Center import hCenter  #12 (line in Coconut source)
from prelude.Brick.Widgets.Center import vCenter  #12 (line in Coconut source)
from prelude.Brick.Widgets.Core import Max  #13 (line in Coconut source)
from prelude.Brick.Widgets.Core import drawnAs  #13 (line in Coconut source)
from prelude.Brick.Widgets.Core import hBox  #13 (line in Coconut source)
from prelude.Brick.Widgets.Core import hLimit  #13 (line in Coconut source)
from prelude.Brick.Widgets.Core import joinBorders  #13 (line in Coconut source)
from prelude.Brick.Widgets.Core import padBottom  #13 (line in Coconut source)
from prelude.Brick.Widgets.Core import padLeft  #13 (line in Coconut source)
from prelude.Brick.Widgets.Core import padRight  #13 (line in Coconut source)
from prelude.Brick.Widgets.Core import padTop  #13 (line in Coconut source)
from prelude.Brick.Widgets.Core import vBox  #13 (line in Coconut source)
from prelude.Brick.Widgets.Core import vLimit  #13 (line in Coconut source)
from prelude.Data.List import intersperse  #16 (line in Coconut source)
from prelude.Graphics.Vty.Image import charFill  #17 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageHeight  #17 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageWidth  #17 (line in Coconut source)
from prelude.util import deriving  #18 (line in Coconut source)


class _coconut_union_ColumnAlignment(_coconut.union_base):  #21 (line in Coconut source)
    """data ColumnAlignment = AlignLeft | AlignCenter | AlignRight"""  #22 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlignLeft], _coconut.typing.Type[AlignCenter], _coconut.typing.Type[AlignRight]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColumnAlignment]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('AlignLeft', 'AlignCenter', 'AlignRight')  #21 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ColumnAlignment'))(_coconut_union_ColumnAlignment)  #21 (line in Coconut source)
class AlignLeft(_coconut_union_ColumnAlignment, _coconut.collections.namedtuple("AlignLeft", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

class AlignCenter(_coconut_union_ColumnAlignment, _coconut.collections.namedtuple("AlignCenter", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

class AlignRight(_coconut_union_ColumnAlignment, _coconut.collections.namedtuple("AlignRight", ()), _coconut.union_variant):  #25 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ()  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)



if TYPE_CHECKING:  #21 (line in Coconut source)
    ColumnAlignment = AlignLeft | AlignCenter | AlignRight  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_ColumnAlignment.__union_variants__ = (AlignLeft, AlignCenter, AlignRight)  #21 (line in Coconut source)
    _coconut_union_ColumnAlignment.__union__ = _coconut_union_ColumnAlignment  #21 (line in Coconut source)
    ColumnAlignment = _coconut_union_ColumnAlignment  #21 (line in Coconut source)

deriving("Read")(ColumnAlignment)  #28 (line in Coconut source)


class _coconut_union_RowAlignment(_coconut.union_base):  #31 (line in Coconut source)
    """data RowAlignment = AlignTop | AlignMiddle | AlignBottom"""  #32 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlignTop], _coconut.typing.Type[AlignMiddle], _coconut.typing.Type[AlignBottom]], ...]]'  #31 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RowAlignment]]'  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        _coconut_union_variants = ('AlignTop', 'AlignMiddle', 'AlignBottom')  #31 (line in Coconut source)
_coconut.class_named(_coconut_py_str('RowAlignment'))(_coconut_union_RowAlignment)  #31 (line in Coconut source)
class AlignTop(_coconut_union_RowAlignment, _coconut.collections.namedtuple("AlignTop", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class AlignMiddle(_coconut_union_RowAlignment, _coconut.collections.namedtuple("AlignMiddle", ()), _coconut.union_variant):  #34 (line in Coconut source)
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

class AlignBottom(_coconut_union_RowAlignment, _coconut.collections.namedtuple("AlignBottom", ()), _coconut.union_variant):  #35 (line in Coconut source)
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



if TYPE_CHECKING:  #31 (line in Coconut source)
    RowAlignment = AlignTop | AlignMiddle | AlignBottom  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _coconut_union_RowAlignment.__union_variants__ = (AlignTop, AlignMiddle, AlignBottom)  #31 (line in Coconut source)
    _coconut_union_RowAlignment.__union__ = _coconut_union_RowAlignment  #31 (line in Coconut source)
    RowAlignment = _coconut_union_RowAlignment  #31 (line in Coconut source)

deriving("Read")(RowAlignment)  #38 (line in Coconut source)


class TableException(Exception):  #41 (line in Coconut source)
    """data TableException = TEUnequalRowSizes | TEInvalidCellSizePolicy; instance Exception TableException"""  #42 (line in Coconut source)


def TEUnequalRowSizes() -> TableException:  #45 (line in Coconut source)
    """TEUnequalRowSizes :: TableException"""  #46 (line in Coconut source)
    return TableException("the rows of a table should all have as many cells")  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(TEUnequalRowSizes)  #45 (line in Coconut source)


def TEInvalidCellSizePolicy() -> TableException:  #50 (line in Coconut source)
    """TEInvalidCellSizePolicy :: TableException"""  #51 (line in Coconut source)
    return TableException("the cells of a table should all be Fixed in both directions")  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(TEInvalidCellSizePolicy)  #50 (line in Coconut source)


class BorderConfiguration(_coconut.typing.NamedTuple("BorderConfiguration", [("drawSurroundingBorder", 'bool'), ("drawRowBorders", 'bool'), ("drawColumnBorders", 'bool')])):  #55 (line in Coconut source)
    """
    data BorderConfiguration = BorderConfiguration {drawSurroundingBorder, drawRowBorders, drawColumnBorders :: Bool}
    """  #60 (line in Coconut source)


    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('drawSurroundingBorder', 'drawRowBorders', 'drawColumnBorders')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        drawSurroundingBorder: bool  #55 (line in Coconut source)
        drawRowBorders: bool  #55 (line in Coconut source)
        drawColumnBorders: bool  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (drawSurroundingBorder, drawRowBorders, drawColumnBorders,) = _coconut.data_field_getters(3)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    def __new__(cls,  #55 (line in Coconut source)
        drawSurroundingBorder: bool=True, drawRowBorders: bool=True, drawColumnBorders: bool=True):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (drawSurroundingBorder, drawRowBorders, drawColumnBorders))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #55 (line in Coconut source)
        _field_defaults = {"drawSurroundingBorder": __new__.__defaults__[0], "drawRowBorders": __new__.__defaults__[1], "drawColumnBorders": __new__.__defaults__[2]}  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('drawSurroundingBorder', 'drawRowBorders', 'drawColumnBorders'))  #55 (line in Coconut source)

_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    class _coconut_data_fields_Table(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]', 'T.Any', 'T.Any', 'ColumnAlignment', 'RowAlignment', 'BorderConfiguration'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0]):  #63 (line in Coconut source)
        __match_args__ = ('tableRows', 'columnAlignments', 'rowAlignments', 'defaultColumnAlignment', 'defaultRowAlignment', 'tableBorderConfiguration')  #63 (line in Coconut source)
        def __new__(cls,  #63 (line in Coconut source)
            tableRows: '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]',  #64 (line in Coconut source)
            columnAlignments: 'T.Any',  #65 (line in Coconut source)
            rowAlignments: 'T.Any',  #66 (line in Coconut source)
            defaultColumnAlignment: 'ColumnAlignment',  #67 (line in Coconut source)
            defaultRowAlignment: 'RowAlignment',  #68 (line in Coconut source)
            tableBorderConfiguration: 'BorderConfiguration'):  #69 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def tableRows(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def columnAlignments(self) -> 'T.Any':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def rowAlignments(self) -> 'T.Any':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def defaultColumnAlignment(self) -> 'ColumnAlignment':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def defaultRowAlignment(self) -> 'RowAlignment':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def tableBorderConfiguration(self) -> 'BorderConfiguration':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    class _coconut_data_fields_Table(_coconut.typing.NamedTuple("Table", [("tableRows", '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]'), ("columnAlignments", 'T.Any'), ("rowAlignments", 'T.Any'), ("defaultColumnAlignment", 'ColumnAlignment'), ("defaultRowAlignment", 'RowAlignment'), ("tableBorderConfiguration", 'BorderConfiguration')]), _coconut.typing.Generic[_coconut_typevar_N_0]):  #63 (line in Coconut source)
        __slots__ = ()  #63 (line in Coconut source)
class Table(_coconut_data_fields_Table[_coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_N_0]):  #63 (line in Coconut source)
    """data Table n"""  #71 (line in Coconut source)


    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('tableRows', 'columnAlignments', 'rowAlignments', 'defaultColumnAlignment', 'defaultRowAlignment', 'tableBorderConfiguration')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        tableRows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]  #63 (line in Coconut source)
        columnAlignments: T.Any  #63 (line in Coconut source)
        rowAlignments: T.Any  #63 (line in Coconut source)
        defaultColumnAlignment: ColumnAlignment  #63 (line in Coconut source)
        defaultRowAlignment: RowAlignment  #63 (line in Coconut source)
        tableBorderConfiguration: BorderConfiguration  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tableRows, columnAlignments, rowAlignments, defaultColumnAlignment, defaultRowAlignment, tableBorderConfiguration,) = _coconut.data_field_getters(6)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    def __new__(cls,  #63 (line in Coconut source)
        tableRows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]],  #64 (line in Coconut source)
        columnAlignments: T.Any=frozendict(),  #65 (line in Coconut source)
        rowAlignments: T.Any=frozendict(),  #66 (line in Coconut source)
        defaultColumnAlignment: ColumnAlignment=AlignLeft(),  #67 (line in Coconut source)
        defaultRowAlignment: RowAlignment=AlignTop(),  #68 (line in Coconut source)
        tableBorderConfiguration: BorderConfiguration=BorderConfiguration()):  #69 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tableRows, columnAlignments, rowAlignments, defaultColumnAlignment, defaultRowAlignment, tableBorderConfiguration))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #63 (line in Coconut source)
        _field_defaults = {"columnAlignments": __new__.__defaults__[0], "rowAlignments": __new__.__defaults__[1], "defaultColumnAlignment": __new__.__defaults__[2], "defaultRowAlignment": __new__.__defaults__[3], "tableBorderConfiguration": __new__.__defaults__[4]}  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tableRows', 'columnAlignments', 'rowAlignments', 'defaultColumnAlignment', 'defaultRowAlignment', 'tableBorderConfiguration'))  #63 (line in Coconut source)

_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #74 (line in Coconut source)

def table(rows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_1]]]) -> Table[_coconut_typevar_N_1]:  #74 (line in Coconut source)
    """
    table :: [[Widget n]] -> Table n
    -- each column is as wide as its widest cell, and each row as tall as its
    --  tallest, so the cells have to be Fixed
    """  #79 (line in Coconut source)
    if not all(((isinstance)(size, Fixed) for row in rows for cell in row for size in (cell.hSize, cell.vSize))):  #80 (line in Coconut source)
        raise TEInvalidCellSizePolicy()  #81 (line in Coconut source)
    if len({len(row) for row in rows}) > 1:  #82 (line in Coconut source)
        raise TEUnequalRowSizes()  #83 (line in Coconut source)
    return Table(rows)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #74 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _with_borders(t: Table[T.Any], **changes: bool) -> Table[T.Any]:  #87 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(tableBorderConfiguration=t.tableBorderConfiguration._replace(**changes))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_borders)  #87 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def surroundingBorder(drawn: bool, t: Table[_coconut_typevar_N_2]) -> Table[_coconut_typevar_N_2]:  #91 (line in Coconut source)
    """surroundingBorder :: Bool -> Table n -> Table n"""  #92 (line in Coconut source)
    return _coconut_tail_call_of(_with_borders)(t, drawSurroundingBorder=drawn)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(surroundingBorder)  #91 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #96 (line in Coconut source)
def rowBorders(drawn: bool, t: Table[_coconut_typevar_N_3]) -> Table[_coconut_typevar_N_3]:  #96 (line in Coconut source)
    """rowBorders :: Bool -> Table n -> Table n"""  #97 (line in Coconut source)
    return _coconut_tail_call_of(_with_borders)(t, drawRowBorders=drawn)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowBorders)  #96 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def columnBorders(drawn: bool, t: Table[_coconut_typevar_N_4]) -> Table[_coconut_typevar_N_4]:  #101 (line in Coconut source)
    """columnBorders :: Bool -> Table n -> Table n"""  #102 (line in Coconut source)
    return _coconut_tail_call_of(_with_borders)(t, drawColumnBorders=drawn)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnBorders)  #101 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def setColAlignment(alignment: ColumnAlignment, column: int, t: Table[_coconut_typevar_N_5]) -> Table[_coconut_typevar_N_5]:  #106 (line in Coconut source)
    """setColAlignment :: ColumnAlignment -> Int -> Table n -> Table n -- of one column, from 0"""  #107 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(columnAlignments=t.columnAlignments | {column: alignment})  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setColAlignment)  #106 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def setRowAlignment(alignment: RowAlignment, row: int, t: Table[_coconut_typevar_N_6]) -> Table[_coconut_typevar_N_6]:  #111 (line in Coconut source)
    """setRowAlignment :: RowAlignment -> Int -> Table n -> Table n"""  #112 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(rowAlignments=t.rowAlignments | {row: alignment})  #113 (line in Coconut source)


#: alignLeft, alignCenter, alignRight, alignTop, alignMiddle, alignBottom :: Int -> Table n -> Table n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRowAlignment)  #111 (line in Coconut source)


alignLeft = _coconut_partial(setColAlignment, AlignLeft())  #117 (line in Coconut source)
alignCenter = _coconut_partial(setColAlignment, AlignCenter())  #118 (line in Coconut source)
alignRight = _coconut_partial(setColAlignment, AlignRight())  #119 (line in Coconut source)
alignTop = _coconut_partial(setRowAlignment, AlignTop())  #120 (line in Coconut source)
alignMiddle = _coconut_partial(setRowAlignment, AlignMiddle())  #121 (line in Coconut source)
alignBottom = _coconut_partial(setRowAlignment, AlignBottom())  #122 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #125 (line in Coconut source)

@_coconut_tco  #125 (line in Coconut source)
def setDefaultColAlignment(alignment: ColumnAlignment, t: Table[_coconut_typevar_N_7]) -> Table[_coconut_typevar_N_7]:  #125 (line in Coconut source)
    """setDefaultColAlignment :: ColumnAlignment -> Table n -> Table n"""  #126 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(defaultColumnAlignment=alignment)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDefaultColAlignment)  #125 (line in Coconut source)


_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def setDefaultRowAlignment(alignment: RowAlignment, t: Table[_coconut_typevar_N_8]) -> Table[_coconut_typevar_N_8]:  #130 (line in Coconut source)
    """setDefaultRowAlignment :: RowAlignment -> Table n -> Table n"""  #131 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(defaultRowAlignment=alignment)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDefaultRowAlignment)  #130 (line in Coconut source)


_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #135 (line in Coconut source)
if TYPE_CHECKING:  #135 (line in Coconut source)
    class _coconut_data_fields_RenderedTableCells(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]', '_coconut.typing.Sequence[int]', '_coconut.typing.Sequence[int]', 'BorderConfiguration'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_9]):  #135 (line in Coconut source)
        __match_args__ = ('renderedTableRows', 'renderedTableColumnWidths', 'renderedTableRowHeights', 'borderConfiguration')  #135 (line in Coconut source)
        def __new__(cls,  #135 (line in Coconut source)
            renderedTableRows: '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]',  #136 (line in Coconut source)
            renderedTableColumnWidths: '_coconut.typing.Sequence[int]',  #137 (line in Coconut source)
            renderedTableRowHeights: '_coconut.typing.Sequence[int]',  #138 (line in Coconut source)
            borderConfiguration: 'BorderConfiguration'):  #139 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def renderedTableRows(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def renderedTableColumnWidths(self) -> '_coconut.typing.Sequence[int]':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def renderedTableRowHeights(self) -> '_coconut.typing.Sequence[int]':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
        @_coconut.property  #135 (line in Coconut source)
        def borderConfiguration(self) -> 'BorderConfiguration':  #135 (line in Coconut source)
            raise _coconut.NotImplementedError()  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    class _coconut_data_fields_RenderedTableCells(_coconut.typing.NamedTuple("RenderedTableCells", [("renderedTableRows", '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]'), ("renderedTableColumnWidths", '_coconut.typing.Sequence[int]'), ("renderedTableRowHeights", '_coconut.typing.Sequence[int]'), ("borderConfiguration", 'BorderConfiguration')]), _coconut.typing.Generic[_coconut_typevar_N_9]):  #135 (line in Coconut source)
        __slots__ = ()  #135 (line in Coconut source)
class RenderedTableCells(_coconut_data_fields_RenderedTableCells[_coconut_typevar_N_9], _coconut.typing.Generic[_coconut_typevar_N_9]):  #135 (line in Coconut source)
    """
    data RenderedTableCells n = RenderedTableCells {renderedTableRows :: [[Widget n]],
        renderedTableColumnWidths, renderedTableRowHeights :: [Int], borderConfiguration :: BorderConfiguration}
    -- cells of the right sizes, to be put in another layout, or in several
    """  #145 (line in Coconut source)


    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('renderedTableRows', 'renderedTableColumnWidths', 'renderedTableRowHeights', 'borderConfiguration')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        renderedTableRows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]  #135 (line in Coconut source)
        renderedTableColumnWidths: _coconut.typing.Sequence[int]  #135 (line in Coconut source)
        renderedTableRowHeights: _coconut.typing.Sequence[int]  #135 (line in Coconut source)
        borderConfiguration: BorderConfiguration  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (renderedTableRows, renderedTableColumnWidths, renderedTableRowHeights, borderConfiguration,) = _coconut.data_field_getters(4)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('renderedTableRows', 'renderedTableColumnWidths', 'renderedTableRowHeights', 'borderConfiguration'))  #135 (line in Coconut source)

_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def renderTable(t: Table[_coconut_typevar_N_10]) -> Widget[_coconut_typevar_N_10]:  #148 (line in Coconut source)
    """renderTable :: Table n -> Widget n"""  #149 (line in Coconut source)
    return _coconut_tail_call_of(joinBorders)(Widget(Fixed(), Fixed(), tableCellLayout(t).__fmap__(_bordered).__bind__(((lambda _coconut_obj: _coconut_obj.render) if TYPE_CHECKING else _coconut.operator.attrgetter("render")))))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTable)  #148 (line in Coconut source)


_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #153 (line in Coconut source)
def addBorders(cells: RenderedTableCells[_coconut_typevar_N_11]) -> RenderM[_coconut_typevar_N_11, Widget[_coconut_typevar_N_11]]:  #153 (line in Coconut source)
    """addBorders :: RenderedTableCells n -> RenderM n (Widget n)"""  #154 (line in Coconut source)
    return _coconut_tail_call_of(RenderM.__pure__)(_bordered(cells))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBorders)  #153 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _bordered(cells: RenderedTableCells[T.Any]) -> Widget[T.Any]:  #158 (line in Coconut source)
    around, between_rows, between_columns = cells.borderConfiguration  #159 (line in Coconut source)
    widths, heights = cells.renderedTableColumnWidths, cells.renderedTableRowHeights  #160 (line in Coconut source)
    across = hLimit(sum(widths) + (max(0, len(widths) - 1) if between_columns else 0), hBorder)  #161 (line in Coconut source)
    down = vLimit(sum(heights) + (max(0, len(heights) - 1) if between_rows else 0), vBorder)  #162 (line in Coconut source)
    rows = [  #163 (line in Coconut source)
        hBox(intersperse(vLimit(height, vBorder), row) if between_columns else row)  #164 (line in Coconut source)
        for height, row in zip(heights, cells.renderedTableRows)]  #165 (line in Coconut source)
    body = vBox(intersperse(across, rows) if between_rows else rows)  #167 (line in Coconut source)
    if around:  #172 (line in Coconut source)
        return _coconut_tail_call_of(hBox)([  #168 (line in Coconut source)
            vBox([_corner(False, True, False, True), down, _corner(True, False, False, True)]),  #169 (line in Coconut source)
            vBox([across, body, across]),  #170 (line in Coconut source)
            vBox([_corner(False, True, True, False), down, _corner(True, False, True, False)])])  #171 (line in Coconut source)
    return body  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bordered)  #158 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _corner(top: bool, bottom: bool, left: bool, right: bool) -> Widget[T.Any]:  #175 (line in Coconut source)
    return _coconut_tail_call_of(joinableBorder)(Edges(top, bottom, left, right))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_corner)  #175 (line in Coconut source)


_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def tableCellLayout(t: Table[_coconut_typevar_N_12]) -> RenderM[_coconut_typevar_N_12, RenderedTableCells[_coconut_typevar_N_12]]:  #179 (line in Coconut source)
    """tableCellLayout :: Table n -> RenderM n (RenderedTableCells n) -- without borders"""  #180 (line in Coconut source)
    return _coconut_tail_call_of(RenderM)(_coconut_partial(_lay_out, t))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableCellLayout)  #179 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    _DrawnRows = _coconut.TypeAliasType("_DrawnRows", 'T.List[T.List[Result[T.Any]]]')  # type: _coconut.typing.TypeAlias  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    _DrawnRows = _coconut_type_alias('_DrawnRows', 'T.List[T.List[Result[T.Any]]]', _coconut.globals())  #184 (line in Coconut source)



def _lay_out(t: Table[T.Any], context: Context[T.Any], state: RenderState[T.Any]) -> (_coconut.typing.Tuple[RenderedTableCells[T.Any], RenderState[T.Any]]):  #187 (line in Coconut source)
    def draw(before: (_coconut.typing.Tuple[T.List[Result[T.Any]], RenderState[T.Any]]), cell: Widget[T.Any]) -> (_coconut.typing.Tuple[T.List[Result[T.Any]], RenderState[T.Any]]):  #188 (line in Coconut source)
        result, after = cell.render.run(context, before[1])  #189 (line in Coconut source)
        return before[0] + [result,], after  #190 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "Result": lambda: Result, "RenderState": lambda: RenderState, "Widget": lambda: Widget})  #188 (line in Coconut source)


    def draw_row(before: (_coconut.typing.Tuple[_DrawnRows, RenderState[T.Any]]), row: _coconut.typing.Sequence[Widget[T.Any]]) -> (_coconut.typing.Tuple[_DrawnRows, RenderState[T.Any]]):  #192 (line in Coconut source)
        results, after = reduce(draw, row, ([], before[1]))  #193 (line in Coconut source)
        return before[0] + [results,], after  #194 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw_row, None, lambda: {"_coconut": lambda: _coconut, "_DrawnRows": lambda: _DrawnRows, "RenderState": lambda: RenderState, "T": lambda: T, "Widget": lambda: Widget})  #192 (line in Coconut source)


    rows, final = reduce(draw_row, t.tableRows, ([], state))  #196 (line in Coconut source)
    heights = [max((imageHeight(cell.image) for cell in row), default=0) for row in rows]  #197 (line in Coconut source)
    widths = [max((imageWidth(cell.image) for cell in column)) for column in zip(*rows)]  #198 (line in Coconut source)
    alignments = [t.columnAlignments.get(n, t.defaultColumnAlignment) for n in range(len(widths))]  #199 (line in Coconut source)

    @_coconut_tco  #201 (line in Coconut source)
    def filled(width: int, height: int, cell: Result[T.Any]) -> Result[T.Any]:  #201 (line in Coconut source)
        if imageWidth(cell.image) or imageHeight(cell.image):  #202 (line in Coconut source)
            return cell  #202 (line in Coconut source)
        return _coconut_tail_call_of(cell._replace)(  #202 (line in Coconut source)
            image=charFill(context.attr, " ", width, height))  #203 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(filled, None, lambda: {"int": lambda: int, "Result": lambda: Result, "T": lambda: T})  #201 (line in Coconut source)


    return RenderedTableCells([  #206 (line in Coconut source)
            alignColumns(alignments, widths, [  #208 (line in Coconut source)
                _align_row(height, t.rowAlignments.get(n, t.defaultRowAlignment), drawnAs(filled(width, height, cell)))  #209 (line in Coconut source)
                for width, cell in zip(widths, row)])  #210 (line in Coconut source)
            for n, (height, row) in enumerate(zip(heights, rows))],  #212 (line in Coconut source)
        widths,  #214 (line in Coconut source)
        heights,  #215 (line in Coconut source)
        t.tableBorderConfiguration), final  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lay_out)  #187 (line in Coconut source)


_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #220 (line in Coconut source)

def alignColumns(alignments: _coconut.typing.Sequence[ColumnAlignment], widths: _coconut.typing.Sequence[int], cells: _coconut.typing.Sequence[Widget[_coconut_typevar_N_13]]) -> T.List[Widget[_coconut_typevar_N_13]]:  #220 (line in Coconut source)
    """alignColumns :: [ColumnAlignment] -> [Int] -> [Widget n] -> [Widget n] -- the cells of one row"""  #221 (line in Coconut source)
    return [_align_column(width, alignment, cell) for alignment, width, cell in zip(alignments, widths, cells)]  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignColumns)  #220 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _align_column(width: int, alignment: ColumnAlignment, cell: Widget[T.Any]) -> Widget[T.Any]:  #225 (line in Coconut source)
    _coconut_case_match_to_0 = alignment  #226 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #228 (line in Coconut source)
    if TYPE_CHECKING:  #228 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #228 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, AlignLeft):  #228 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is AlignLeft and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, AlignLeft, 'AlignLeft', 0)  #228 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #228 (line in Coconut source)
            _coconut_case_match_check_0 = True  #228 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #228 (line in Coconut source)
        if TYPE_CHECKING:  #228 (line in Coconut source)
            try: assert _coconut.isinstance(alignment, AlignLeft)  #228 (line in Coconut source)
            finally: pass  #228 (line in Coconut source)
        _coconut_where_aligned_0 = padRight(Max(), cell)  #228 (line in Coconut source)
    else:  #229 (line in Coconut source)
        if TYPE_CHECKING:  #229 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #229 (line in Coconut source)
            try: assert not _coconut.isinstance(alignment, AlignLeft)  #229 (line in Coconut source)
            finally: pass  #229 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, AlignCenter):  #229 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is AlignCenter and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, AlignCenter, 'AlignCenter', 0)  #229 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #229 (line in Coconut source)
                _coconut_case_match_check_0 = True  #229 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                try: assert _coconut.isinstance(alignment, AlignCenter)  #229 (line in Coconut source)
                finally: pass  #229 (line in Coconut source)
            _coconut_where_aligned_0 = hCenter(cell)  #229 (line in Coconut source)
        else:  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #230 (line in Coconut source)
                try: assert not _coconut.isinstance(alignment, AlignCenter)  #230 (line in Coconut source)
                finally: pass  #230 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AlignRight):  #230 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is AlignRight and _coconut.len(_coconut_case_match_to_0) == 0 else _coconut_match_data_fields(_coconut_case_match_to_0, AlignRight, 'AlignRight', 0)  #230 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #230 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #230 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #230 (line in Coconut source)
                if TYPE_CHECKING:  #230 (line in Coconut source)
                    try: assert _coconut.isinstance(alignment, AlignRight)  #230 (line in Coconut source)
                    finally: pass  #230 (line in Coconut source)
                _coconut_where_aligned_0 = padLeft(Max(), cell)  #230 (line in Coconut source)


            else:  #227 (line in Coconut source)
                if TYPE_CHECKING:  #227 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #227 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, AlignLeft) or _coconut.isinstance(_coconut_case_match_to_0, AlignCenter) or _coconut.isinstance(_coconut_case_match_to_0, AlignRight):  #227 (line in Coconut source)
                        _coconut.match_already_handled()  #227 (line in Coconut source)
                    else:  #227 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #227 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #227 (line in Coconut source)

                if _coconut_case_match_check_0 is False:  #227 (line in Coconut source)
                    raise _coconut_MatchError('aligned = match alignment:', _coconut_case_match_to_0)  #227 (line in Coconut source)

    return _coconut_tail_call_of(hLimit)(width, _coconut_where_aligned_0)  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_align_column)  #225 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _align_row(height: int, alignment: RowAlignment, cell: Widget[T.Any]) -> Widget[T.Any]:  #233 (line in Coconut source)
    _coconut_case_match_to_1 = alignment  #234 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #236 (line in Coconut source)
    if TYPE_CHECKING:  #236 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #236 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, AlignTop):  #236 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AlignTop and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AlignTop, 'AlignTop', 0)  #236 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #236 (line in Coconut source)
            _coconut_case_match_check_1 = True  #236 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #236 (line in Coconut source)
        if TYPE_CHECKING:  #236 (line in Coconut source)
            try: assert _coconut.isinstance(alignment, AlignTop)  #236 (line in Coconut source)
            finally: pass  #236 (line in Coconut source)
        _coconut_where_aligned_1 = padBottom(Max(), cell)  #236 (line in Coconut source)
    else:  #237 (line in Coconut source)
        if TYPE_CHECKING:  #237 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #237 (line in Coconut source)
            try: assert not _coconut.isinstance(alignment, AlignTop)  #237 (line in Coconut source)
            finally: pass  #237 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, AlignMiddle):  #237 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AlignMiddle and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AlignMiddle, 'AlignMiddle', 0)  #237 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #237 (line in Coconut source)
                _coconut_case_match_check_1 = True  #237 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                try: assert _coconut.isinstance(alignment, AlignMiddle)  #237 (line in Coconut source)
                finally: pass  #237 (line in Coconut source)
            _coconut_where_aligned_1 = vCenter(cell)  #237 (line in Coconut source)
        else:  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #238 (line in Coconut source)
                try: assert not _coconut.isinstance(alignment, AlignMiddle)  #238 (line in Coconut source)
                finally: pass  #238 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AlignBottom):  #238 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is AlignBottom and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, AlignBottom, 'AlignBottom', 0)  #238 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #238 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #238 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #238 (line in Coconut source)
                if TYPE_CHECKING:  #238 (line in Coconut source)
                    try: assert _coconut.isinstance(alignment, AlignBottom)  #238 (line in Coconut source)
                    finally: pass  #238 (line in Coconut source)
                _coconut_where_aligned_1 = padTop(Max(), cell)  #238 (line in Coconut source)


            else:  #235 (line in Coconut source)
                if TYPE_CHECKING:  #235 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #235 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, AlignTop) or _coconut.isinstance(_coconut_case_match_to_1, AlignMiddle) or _coconut.isinstance(_coconut_case_match_to_1, AlignBottom):  #235 (line in Coconut source)
                        _coconut.match_already_handled()  #235 (line in Coconut source)
                    else:  #235 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #235 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #235 (line in Coconut source)

                if _coconut_case_match_check_1 is False:  #235 (line in Coconut source)
                    raise _coconut_MatchError('aligned = match alignment:', _coconut_case_match_to_1)  #235 (line in Coconut source)

    return _coconut_tail_call_of(vLimit)(height, _coconut_where_aligned_1)  #234 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_align_row)  #233 (line in Coconut source)


__all__ = [  #241 (line in Coconut source)
    "ColumnAlignment",  #242 (line in Coconut source)
    "RowAlignment",  #243 (line in Coconut source)
    "TableException",  #244 (line in Coconut source)
    "TEUnequalRowSizes",  #245 (line in Coconut source)
    "TEInvalidCellSizePolicy",  #246 (line in Coconut source)
    "BorderConfiguration",  #247 (line in Coconut source)
    "Table",  #248 (line in Coconut source)
    "table",  #249 (line in Coconut source)
    "surroundingBorder",  #250 (line in Coconut source)
    "rowBorders",  #251 (line in Coconut source)
    "columnBorders",  #252 (line in Coconut source)
    "setColAlignment",  #253 (line in Coconut source)
    "setRowAlignment",  #254 (line in Coconut source)
    "alignLeft",  #255 (line in Coconut source)
    "alignCenter",  #256 (line in Coconut source)
    "alignRight",  #257 (line in Coconut source)
    "alignTop",  #258 (line in Coconut source)
    "alignMiddle",  #259 (line in Coconut source)
    "alignBottom",  #260 (line in Coconut source)
    "setDefaultColAlignment",  #261 (line in Coconut source)
    "setDefaultRowAlignment",  #262 (line in Coconut source)
    "RenderedTableCells",  #263 (line in Coconut source)
    "renderTable",  #264 (line in Coconut source)
    "addBorders",  #265 (line in Coconut source)
    "tableCellLayout",  #266 (line in Coconut source)
    "alignColumns",  #267 (line in Coconut source)
    "AlignLeft",  #268 (line in Coconut source)
    "AlignCenter",  #269 (line in Coconut source)
    "AlignRight",  #270 (line in Coconut source)
    "AlignTop",  #271 (line in Coconut source)
    "AlignMiddle",  #272 (line in Coconut source)
    "AlignBottom"]  #273 (line in Coconut source)
