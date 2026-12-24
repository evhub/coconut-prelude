#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x896589cb

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from prelude.base.deriving import deriving  #18 (line in Coconut source)
from prelude.base.deriving import Read  #18 (line in Coconut source)


@deriving(Read)  #21 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ColumnAlignment'))  #22 (line in Coconut source)
class _coconut_union_ColumnAlignment(_coconut.union_base):  #22 (line in Coconut source)
    """data ColumnAlignment = AlignLeft | AlignCenter | AlignRight"""  #23 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlignLeft], _coconut.typing.Type[AlignCenter], _coconut.typing.Type[AlignRight]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColumnAlignment]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('AlignLeft', 'AlignCenter', 'AlignRight')  #22 (line in Coconut source)
class AlignLeft(_coconut_union_ColumnAlignment, _coconut.collections.namedtuple("AlignLeft", ()), _coconut.union_variant):  #24 (line in Coconut source)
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

class AlignCenter(_coconut_union_ColumnAlignment, _coconut.collections.namedtuple("AlignCenter", ()), _coconut.union_variant):  #25 (line in Coconut source)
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

class AlignRight(_coconut_union_ColumnAlignment, _coconut.collections.namedtuple("AlignRight", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)



if TYPE_CHECKING:  #22 (line in Coconut source)
    ColumnAlignment = AlignLeft | AlignCenter | AlignRight  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_ColumnAlignment.__union_variants__ = (AlignLeft, AlignCenter, AlignRight)  #22 (line in Coconut source)
    _coconut_union_ColumnAlignment.__union__ = _coconut_union_ColumnAlignment  #22 (line in Coconut source)
    ColumnAlignment = _coconut_union_ColumnAlignment  #22 (line in Coconut source)

@deriving(Read)  #29 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RowAlignment'))  #30 (line in Coconut source)
class _coconut_union_RowAlignment(_coconut.union_base):  #30 (line in Coconut source)
    """data RowAlignment = AlignTop | AlignMiddle | AlignBottom"""  #31 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlignTop], _coconut.typing.Type[AlignMiddle], _coconut.typing.Type[AlignBottom]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RowAlignment]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('AlignTop', 'AlignMiddle', 'AlignBottom')  #30 (line in Coconut source)
class AlignTop(_coconut_union_RowAlignment, _coconut.collections.namedtuple("AlignTop", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class AlignMiddle(_coconut_union_RowAlignment, _coconut.collections.namedtuple("AlignMiddle", ()), _coconut.union_variant):  #33 (line in Coconut source)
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

class AlignBottom(_coconut_union_RowAlignment, _coconut.collections.namedtuple("AlignBottom", ()), _coconut.union_variant):  #34 (line in Coconut source)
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



if TYPE_CHECKING:  #30 (line in Coconut source)
    RowAlignment = AlignTop | AlignMiddle | AlignBottom  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_RowAlignment.__union_variants__ = (AlignTop, AlignMiddle, AlignBottom)  #30 (line in Coconut source)
    _coconut_union_RowAlignment.__union__ = _coconut_union_RowAlignment  #30 (line in Coconut source)
    RowAlignment = _coconut_union_RowAlignment  #30 (line in Coconut source)

class TableException(Exception):  #37 (line in Coconut source)
    """data TableException = TEUnequalRowSizes | TEInvalidCellSizePolicy; instance Exception TableException"""  #38 (line in Coconut source)


def TEUnequalRowSizes() -> TableException:  #41 (line in Coconut source)
    """TEUnequalRowSizes :: TableException"""  #42 (line in Coconut source)
    return TableException("the rows of a table should all have as many cells")  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(TEUnequalRowSizes)  #41 (line in Coconut source)


def TEInvalidCellSizePolicy() -> TableException:  #46 (line in Coconut source)
    """TEInvalidCellSizePolicy :: TableException"""  #47 (line in Coconut source)
    return TableException("the cells of a table should all be Fixed in both directions")  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(TEInvalidCellSizePolicy)  #46 (line in Coconut source)


class BorderConfiguration(_coconut.typing.NamedTuple("BorderConfiguration", [("drawSurroundingBorder", 'bool'), ("drawRowBorders", 'bool'), ("drawColumnBorders", 'bool')])):  #51 (line in Coconut source)
    """
    data BorderConfiguration = BorderConfiguration {drawSurroundingBorder, drawRowBorders, drawColumnBorders :: Bool}
    """  #56 (line in Coconut source)


    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('drawSurroundingBorder', 'drawRowBorders', 'drawColumnBorders')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        drawSurroundingBorder: bool  #51 (line in Coconut source)
        drawRowBorders: bool  #51 (line in Coconut source)
        drawColumnBorders: bool  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (drawSurroundingBorder, drawRowBorders, drawColumnBorders,) = _coconut.data_field_getters(3)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    def __new__(cls,  #51 (line in Coconut source)
        drawSurroundingBorder: bool=True, drawRowBorders: bool=True, drawColumnBorders: bool=True):  #52 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (drawSurroundingBorder, drawRowBorders, drawColumnBorders))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #51 (line in Coconut source)
        _field_defaults = {"drawSurroundingBorder": __new__.__defaults__[0], "drawRowBorders": __new__.__defaults__[1], "drawColumnBorders": __new__.__defaults__[2]}  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('drawSurroundingBorder', 'drawRowBorders', 'drawColumnBorders'))  #51 (line in Coconut source)

_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields_Table(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]', 'T.Any', 'T.Any', 'ColumnAlignment', 'RowAlignment', 'BorderConfiguration'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0]):  #59 (line in Coconut source)
        __match_args__ = ('tableRows', 'columnAlignments', 'rowAlignments', 'defaultColumnAlignment', 'defaultRowAlignment', 'tableBorderConfiguration')  #59 (line in Coconut source)
        def __new__(cls,  #59 (line in Coconut source)
            tableRows: '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]',  #60 (line in Coconut source)
            columnAlignments: 'T.Any',  #61 (line in Coconut source)
            rowAlignments: 'T.Any',  #62 (line in Coconut source)
            defaultColumnAlignment: 'ColumnAlignment',  #63 (line in Coconut source)
            defaultRowAlignment: 'RowAlignment',  #64 (line in Coconut source)
            tableBorderConfiguration: 'BorderConfiguration'):  #65 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def tableRows(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def columnAlignments(self) -> 'T.Any':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def rowAlignments(self) -> 'T.Any':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def defaultColumnAlignment(self) -> 'ColumnAlignment':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def defaultRowAlignment(self) -> 'RowAlignment':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def tableBorderConfiguration(self) -> 'BorderConfiguration':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_Table(_coconut.typing.NamedTuple("Table", [("tableRows", '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]'), ("columnAlignments", 'T.Any'), ("rowAlignments", 'T.Any'), ("defaultColumnAlignment", 'ColumnAlignment'), ("defaultRowAlignment", 'RowAlignment'), ("tableBorderConfiguration", 'BorderConfiguration')]), _coconut.typing.Generic[_coconut_typevar_N_0]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class Table(_coconut_data_fields_Table[_coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_N_0]):  #59 (line in Coconut source)
    """data Table n"""  #67 (line in Coconut source)


    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('tableRows', 'columnAlignments', 'rowAlignments', 'defaultColumnAlignment', 'defaultRowAlignment', 'tableBorderConfiguration')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        tableRows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]  #59 (line in Coconut source)
        columnAlignments: T.Any  #59 (line in Coconut source)
        rowAlignments: T.Any  #59 (line in Coconut source)
        defaultColumnAlignment: ColumnAlignment  #59 (line in Coconut source)
        defaultRowAlignment: RowAlignment  #59 (line in Coconut source)
        tableBorderConfiguration: BorderConfiguration  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tableRows, columnAlignments, rowAlignments, defaultColumnAlignment, defaultRowAlignment, tableBorderConfiguration,) = _coconut.data_field_getters(6)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    def __new__(cls,  #59 (line in Coconut source)
        tableRows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]],  #60 (line in Coconut source)
        columnAlignments: T.Any=frozendict(),  #61 (line in Coconut source)
        rowAlignments: T.Any=frozendict(),  #62 (line in Coconut source)
        defaultColumnAlignment: ColumnAlignment=AlignLeft(),  #63 (line in Coconut source)
        defaultRowAlignment: RowAlignment=AlignTop(),  #64 (line in Coconut source)
        tableBorderConfiguration: BorderConfiguration=BorderConfiguration()):  #65 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tableRows, columnAlignments, rowAlignments, defaultColumnAlignment, defaultRowAlignment, tableBorderConfiguration))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #59 (line in Coconut source)
        _field_defaults = {"columnAlignments": __new__.__defaults__[0], "rowAlignments": __new__.__defaults__[1], "defaultColumnAlignment": __new__.__defaults__[2], "defaultRowAlignment": __new__.__defaults__[3], "tableBorderConfiguration": __new__.__defaults__[4]}  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tableRows', 'columnAlignments', 'rowAlignments', 'defaultColumnAlignment', 'defaultRowAlignment', 'tableBorderConfiguration'))  #59 (line in Coconut source)

_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #70 (line in Coconut source)

def table(rows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_1]]]) -> Table[_coconut_typevar_N_1]:  #70 (line in Coconut source)
    """
    table :: [[Widget n]] -> Table n
    -- each column is as wide as its widest cell, and each row as tall as its
    --  tallest, so the cells have to be Fixed
    """  #75 (line in Coconut source)
    if not all(((isinstance)(size, Fixed) for row in rows for cell in row for size in (cell.hSize, cell.vSize))):  #76 (line in Coconut source)
        raise TEInvalidCellSizePolicy()  #77 (line in Coconut source)
    if len({len(row) for row in rows}) > 1:  #78 (line in Coconut source)
        raise TEUnequalRowSizes()  #79 (line in Coconut source)
    return Table(rows)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #70 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _with_borders(t: Table[T.Any], **changes: bool) -> Table[T.Any]:  #83 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(tableBorderConfiguration=t.tableBorderConfiguration._replace(**changes))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_borders)  #83 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #87 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def surroundingBorder(drawn: bool, t: Table[_coconut_typevar_N_2]) -> Table[_coconut_typevar_N_2]:  #87 (line in Coconut source)
    """surroundingBorder :: Bool -> Table n -> Table n"""  #88 (line in Coconut source)
    return _coconut_tail_call_of(_with_borders)(t, drawSurroundingBorder=drawn)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(surroundingBorder)  #87 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #92 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def rowBorders(drawn: bool, t: Table[_coconut_typevar_N_3]) -> Table[_coconut_typevar_N_3]:  #92 (line in Coconut source)
    """rowBorders :: Bool -> Table n -> Table n"""  #93 (line in Coconut source)
    return _coconut_tail_call_of(_with_borders)(t, drawRowBorders=drawn)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowBorders)  #92 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #97 (line in Coconut source)
def columnBorders(drawn: bool, t: Table[_coconut_typevar_N_4]) -> Table[_coconut_typevar_N_4]:  #97 (line in Coconut source)
    """columnBorders :: Bool -> Table n -> Table n"""  #98 (line in Coconut source)
    return _coconut_tail_call_of(_with_borders)(t, drawColumnBorders=drawn)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnBorders)  #97 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def setColAlignment(alignment: ColumnAlignment, column: int, t: Table[_coconut_typevar_N_5]) -> Table[_coconut_typevar_N_5]:  #102 (line in Coconut source)
    """setColAlignment :: ColumnAlignment -> Int -> Table n -> Table n -- of one column, from 0"""  #103 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(columnAlignments=t.columnAlignments | {column: alignment})  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setColAlignment)  #102 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def setRowAlignment(alignment: RowAlignment, row: int, t: Table[_coconut_typevar_N_6]) -> Table[_coconut_typevar_N_6]:  #107 (line in Coconut source)
    """setRowAlignment :: RowAlignment -> Int -> Table n -> Table n"""  #108 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(rowAlignments=t.rowAlignments | {row: alignment})  #109 (line in Coconut source)


#: alignLeft, alignCenter, alignRight, alignTop, alignMiddle, alignBottom :: Int -> Table n -> Table n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRowAlignment)  #107 (line in Coconut source)


alignLeft = _coconut_partial(setColAlignment, AlignLeft())  #113 (line in Coconut source)
alignCenter = _coconut_partial(setColAlignment, AlignCenter())  #114 (line in Coconut source)
alignRight = _coconut_partial(setColAlignment, AlignRight())  #115 (line in Coconut source)
alignTop = _coconut_partial(setRowAlignment, AlignTop())  #116 (line in Coconut source)
alignMiddle = _coconut_partial(setRowAlignment, AlignMiddle())  #117 (line in Coconut source)
alignBottom = _coconut_partial(setRowAlignment, AlignBottom())  #118 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def setDefaultColAlignment(alignment: ColumnAlignment, t: Table[_coconut_typevar_N_7]) -> Table[_coconut_typevar_N_7]:  #121 (line in Coconut source)
    """setDefaultColAlignment :: ColumnAlignment -> Table n -> Table n"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(defaultColumnAlignment=alignment)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDefaultColAlignment)  #121 (line in Coconut source)


_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def setDefaultRowAlignment(alignment: RowAlignment, t: Table[_coconut_typevar_N_8]) -> Table[_coconut_typevar_N_8]:  #126 (line in Coconut source)
    """setDefaultRowAlignment :: RowAlignment -> Table n -> Table n"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(defaultRowAlignment=alignment)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDefaultRowAlignment)  #126 (line in Coconut source)


_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #131 (line in Coconut source)
if TYPE_CHECKING:  #131 (line in Coconut source)
    class _coconut_data_fields_RenderedTableCells(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]', '_coconut.typing.Sequence[int]', '_coconut.typing.Sequence[int]', 'BorderConfiguration'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_9]):  #131 (line in Coconut source)
        __match_args__ = ('renderedTableRows', 'renderedTableColumnWidths', 'renderedTableRowHeights', 'borderConfiguration')  #131 (line in Coconut source)
        def __new__(cls,  #131 (line in Coconut source)
            renderedTableRows: '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]',  #132 (line in Coconut source)
            renderedTableColumnWidths: '_coconut.typing.Sequence[int]',  #133 (line in Coconut source)
            renderedTableRowHeights: '_coconut.typing.Sequence[int]',  #134 (line in Coconut source)
            borderConfiguration: 'BorderConfiguration'):  #135 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #131 (line in Coconut source)
        @_coconut.property  #131 (line in Coconut source)
        def renderedTableRows(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]':  #131 (line in Coconut source)
            raise _coconut.NotImplementedError()  #131 (line in Coconut source)
        @_coconut.property  #131 (line in Coconut source)
        def renderedTableColumnWidths(self) -> '_coconut.typing.Sequence[int]':  #131 (line in Coconut source)
            raise _coconut.NotImplementedError()  #131 (line in Coconut source)
        @_coconut.property  #131 (line in Coconut source)
        def renderedTableRowHeights(self) -> '_coconut.typing.Sequence[int]':  #131 (line in Coconut source)
            raise _coconut.NotImplementedError()  #131 (line in Coconut source)
        @_coconut.property  #131 (line in Coconut source)
        def borderConfiguration(self) -> 'BorderConfiguration':  #131 (line in Coconut source)
            raise _coconut.NotImplementedError()  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    class _coconut_data_fields_RenderedTableCells(_coconut.typing.NamedTuple("RenderedTableCells", [("renderedTableRows", '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]'), ("renderedTableColumnWidths", '_coconut.typing.Sequence[int]'), ("renderedTableRowHeights", '_coconut.typing.Sequence[int]'), ("borderConfiguration", 'BorderConfiguration')]), _coconut.typing.Generic[_coconut_typevar_N_9]):  #131 (line in Coconut source)
        __slots__ = ()  #131 (line in Coconut source)
class RenderedTableCells(_coconut_data_fields_RenderedTableCells[_coconut_typevar_N_9], _coconut.typing.Generic[_coconut_typevar_N_9]):  #131 (line in Coconut source)
    """
    data RenderedTableCells n = RenderedTableCells {renderedTableRows :: [[Widget n]],
        renderedTableColumnWidths, renderedTableRowHeights :: [Int], borderConfiguration :: BorderConfiguration}
    -- cells of the right sizes, to be put in another layout, or in several
    """  #141 (line in Coconut source)


    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('renderedTableRows', 'renderedTableColumnWidths', 'renderedTableRowHeights', 'borderConfiguration')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        renderedTableRows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]  #131 (line in Coconut source)
        renderedTableColumnWidths: _coconut.typing.Sequence[int]  #131 (line in Coconut source)
        renderedTableRowHeights: _coconut.typing.Sequence[int]  #131 (line in Coconut source)
        borderConfiguration: BorderConfiguration  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (renderedTableRows, renderedTableColumnWidths, renderedTableRowHeights, borderConfiguration,) = _coconut.data_field_getters(4)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('renderedTableRows', 'renderedTableColumnWidths', 'renderedTableRowHeights', 'borderConfiguration'))  #131 (line in Coconut source)

_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def renderTable(t: Table[_coconut_typevar_N_10]) -> Widget[_coconut_typevar_N_10]:  #144 (line in Coconut source)
    """renderTable :: Table n -> Widget n"""  #145 (line in Coconut source)
    return _coconut_tail_call_of(joinBorders)(Widget(Fixed(), Fixed(), tableCellLayout(t).__fmap__(_bordered).__bind__(((lambda _coconut_obj: _coconut_obj.render) if TYPE_CHECKING else _coconut.operator.attrgetter("render")))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTable)  #144 (line in Coconut source)


_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def addBorders(cells: RenderedTableCells[_coconut_typevar_N_11]) -> RenderM[_coconut_typevar_N_11, Widget[_coconut_typevar_N_11]]:  #149 (line in Coconut source)
    """addBorders :: RenderedTableCells n -> RenderM n (Widget n)"""  #150 (line in Coconut source)
    return _coconut_tail_call_of(RenderM.__pure__)(_bordered(cells))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBorders)  #149 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def _bordered(cells: RenderedTableCells[T.Any]) -> Widget[T.Any]:  #154 (line in Coconut source)
    around, between_rows, between_columns = cells.borderConfiguration  #155 (line in Coconut source)
    widths, heights = cells.renderedTableColumnWidths, cells.renderedTableRowHeights  #156 (line in Coconut source)
    across = hLimit(sum(widths) + (max(0, len(widths) - 1) if between_columns else 0), hBorder)  #157 (line in Coconut source)
    down = vLimit(sum(heights) + (max(0, len(heights) - 1) if between_rows else 0), vBorder)  #158 (line in Coconut source)
    rows = [  #159 (line in Coconut source)
        hBox(intersperse(vLimit(height, vBorder), row) if between_columns else row)  #160 (line in Coconut source)
        for height, row in zip(heights, cells.renderedTableRows)]  #161 (line in Coconut source)
    body = vBox(intersperse(across, rows) if between_rows else rows)  #163 (line in Coconut source)
    if around:  #168 (line in Coconut source)
        return _coconut_tail_call_of(hBox)([  #164 (line in Coconut source)
            vBox([_corner(False, True, False, True), down, _corner(True, False, False, True)]),  #165 (line in Coconut source)
            vBox([across, body, across]),  #166 (line in Coconut source)
            vBox([_corner(False, True, True, False), down, _corner(True, False, True, False)])])  #167 (line in Coconut source)
    return body  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bordered)  #154 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def _corner(top: bool, bottom: bool, left: bool, right: bool) -> Widget[T.Any]:  #171 (line in Coconut source)
    return _coconut_tail_call_of(joinableBorder)(Edges(top, bottom, left, right))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_corner)  #171 (line in Coconut source)


_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def tableCellLayout(t: Table[_coconut_typevar_N_12]) -> RenderM[_coconut_typevar_N_12, RenderedTableCells[_coconut_typevar_N_12]]:  #175 (line in Coconut source)
    """tableCellLayout :: Table n -> RenderM n (RenderedTableCells n) -- without borders"""  #176 (line in Coconut source)
    return _coconut_tail_call_of(RenderM)(_coconut_partial(_lay_out, t))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableCellLayout)  #175 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    _DrawnRows = _coconut.TypeAliasType("_DrawnRows", 'T.List[T.List[Result[T.Any]]]')  # type: _coconut.typing.TypeAlias  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    _DrawnRows = _coconut_type_alias('_DrawnRows', 'T.List[T.List[Result[T.Any]]]', _coconut.globals())  #180 (line in Coconut source)



def _lay_out(t: Table[T.Any], context: Context[T.Any], state: RenderState[T.Any]) -> (_coconut.typing.Tuple[RenderedTableCells[T.Any], RenderState[T.Any]]):  #183 (line in Coconut source)
    def draw(before: (_coconut.typing.Tuple[T.List[Result[T.Any]], RenderState[T.Any]]), cell: Widget[T.Any]) -> (_coconut.typing.Tuple[T.List[Result[T.Any]], RenderState[T.Any]]):  #184 (line in Coconut source)
        result, after = cell.render.run(context, before[1])  #185 (line in Coconut source)
        return before[0] + [result,], after  #186 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "Result": lambda: Result, "RenderState": lambda: RenderState, "Widget": lambda: Widget})  #184 (line in Coconut source)


    def draw_row(before: (_coconut.typing.Tuple[_DrawnRows, RenderState[T.Any]]), row: _coconut.typing.Sequence[Widget[T.Any]]) -> (_coconut.typing.Tuple[_DrawnRows, RenderState[T.Any]]):  #188 (line in Coconut source)
        results, after = reduce(draw, row, ([], before[1]))  #189 (line in Coconut source)
        return before[0] + [results,], after  #190 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw_row, None, lambda: {"_coconut": lambda: _coconut, "_DrawnRows": lambda: _DrawnRows, "RenderState": lambda: RenderState, "T": lambda: T, "Widget": lambda: Widget})  #188 (line in Coconut source)


    rows, final = reduce(draw_row, t.tableRows, ([], state))  #192 (line in Coconut source)
    heights = [max((imageHeight(cell.image) for cell in row), default=0) for row in rows]  #193 (line in Coconut source)
    widths = [max((imageWidth(cell.image) for cell in column)) for column in zip(*rows)]  #194 (line in Coconut source)
    alignments = [t.columnAlignments.get(n, t.defaultColumnAlignment) for n in range(len(widths))]  #195 (line in Coconut source)

    @_coconut_tco  #197 (line in Coconut source)
    def filled(width: int, height: int, cell: Result[T.Any]) -> Result[T.Any]:  #197 (line in Coconut source)
        if imageWidth(cell.image) or imageHeight(cell.image):  #198 (line in Coconut source)
            return cell  #198 (line in Coconut source)
        return _coconut_tail_call_of(cell._replace)(  #198 (line in Coconut source)
            image=charFill(context.attr, " ", width, height))  #199 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(filled, None, lambda: {"int": lambda: int, "Result": lambda: Result, "T": lambda: T})  #197 (line in Coconut source)


    return RenderedTableCells([  #202 (line in Coconut source)
            alignColumns(alignments, widths, [  #204 (line in Coconut source)
                _align_row(height, t.rowAlignments.get(n, t.defaultRowAlignment), drawnAs(filled(width, height, cell)))  #205 (line in Coconut source)
                for width, cell in zip(widths, row)])  #206 (line in Coconut source)
            for n, (height, row) in enumerate(zip(heights, rows))],  #208 (line in Coconut source)
        widths,  #210 (line in Coconut source)
        heights,  #211 (line in Coconut source)
        t.tableBorderConfiguration), final  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lay_out)  #183 (line in Coconut source)


_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #216 (line in Coconut source)

def alignColumns(alignments: _coconut.typing.Sequence[ColumnAlignment], widths: _coconut.typing.Sequence[int], cells: _coconut.typing.Sequence[Widget[_coconut_typevar_N_13]]) -> T.List[Widget[_coconut_typevar_N_13]]:  #216 (line in Coconut source)
    """alignColumns :: [ColumnAlignment] -> [Int] -> [Widget n] -> [Widget n] -- the cells of one row"""  #217 (line in Coconut source)
    return [_align_column(width, alignment, cell) for alignment, width, cell in zip(alignments, widths, cells)]  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignColumns)  #216 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _align_column(width: int, alignment: ColumnAlignment, cell: Widget[T.Any]) -> Widget[T.Any]:  #221 (line in Coconut source)
    _coconut_case_match_to_0 = alignment  #222 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #224 (line in Coconut source)
    if TYPE_CHECKING:  #224 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #224 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, AlignLeft):  #224 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, AlignLeft, 'AlignLeft', 0)  #224 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #224 (line in Coconut source)
            _coconut_case_match_check_0 = True  #224 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #224 (line in Coconut source)
            try: assert _coconut.isinstance(alignment, AlignLeft)  #224 (line in Coconut source)
            finally: pass  #224 (line in Coconut source)
        _coconut_where_aligned_0 = padRight(Max(), cell)  #224 (line in Coconut source)
    else:  #225 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #225 (line in Coconut source)
            try: assert not _coconut.isinstance(alignment, AlignLeft)  #225 (line in Coconut source)
            finally: pass  #225 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, AlignCenter):  #225 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, AlignCenter, 'AlignCenter', 0)  #225 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #225 (line in Coconut source)
                _coconut_case_match_check_0 = True  #225 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #225 (line in Coconut source)
            if TYPE_CHECKING:  #225 (line in Coconut source)
                try: assert _coconut.isinstance(alignment, AlignCenter)  #225 (line in Coconut source)
                finally: pass  #225 (line in Coconut source)
            _coconut_where_aligned_0 = hCenter(cell)  #225 (line in Coconut source)
        else:  #226 (line in Coconut source)
            if TYPE_CHECKING:  #226 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #226 (line in Coconut source)
                try: assert not _coconut.isinstance(alignment, AlignCenter)  #226 (line in Coconut source)
                finally: pass  #226 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AlignRight):  #226 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, AlignRight, 'AlignRight', 0)  #226 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #226 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #226 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #226 (line in Coconut source)
                if TYPE_CHECKING:  #226 (line in Coconut source)
                    try: assert _coconut.isinstance(alignment, AlignRight)  #226 (line in Coconut source)
                    finally: pass  #226 (line in Coconut source)
                _coconut_where_aligned_0 = padLeft(Max(), cell)  #226 (line in Coconut source)


            else:  #223 (line in Coconut source)
                if TYPE_CHECKING:  #223 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #223 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, AlignLeft) or _coconut.isinstance(_coconut_case_match_to_0, AlignCenter) or _coconut.isinstance(_coconut_case_match_to_0, AlignRight):  #223 (line in Coconut source)
                        _coconut.match_already_handled()  #223 (line in Coconut source)
                    else:  #223 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #223 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #223 (line in Coconut source)

                if _coconut_case_match_check_0 is False:  #223 (line in Coconut source)
                    raise _coconut_MatchError('aligned = match alignment:', _coconut_case_match_to_0)  #223 (line in Coconut source)

    return _coconut_tail_call_of(hLimit)(width, _coconut_where_aligned_0)  #222 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_align_column)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _align_row(height: int, alignment: RowAlignment, cell: Widget[T.Any]) -> Widget[T.Any]:  #229 (line in Coconut source)
    _coconut_case_match_to_1 = alignment  #230 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #232 (line in Coconut source)
    if TYPE_CHECKING:  #232 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #232 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, AlignTop):  #232 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_1, AlignTop, 'AlignTop', 0)  #232 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #232 (line in Coconut source)
            _coconut_case_match_check_1 = True  #232 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            try: assert _coconut.isinstance(alignment, AlignTop)  #232 (line in Coconut source)
            finally: pass  #232 (line in Coconut source)
        _coconut_where_aligned_1 = padBottom(Max(), cell)  #232 (line in Coconut source)
    else:  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #233 (line in Coconut source)
            try: assert not _coconut.isinstance(alignment, AlignTop)  #233 (line in Coconut source)
            finally: pass  #233 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, AlignMiddle):  #233 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_1, AlignMiddle, 'AlignMiddle', 0)  #233 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #233 (line in Coconut source)
                _coconut_case_match_check_1 = True  #233 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                try: assert _coconut.isinstance(alignment, AlignMiddle)  #233 (line in Coconut source)
                finally: pass  #233 (line in Coconut source)
            _coconut_where_aligned_1 = vCenter(cell)  #233 (line in Coconut source)
        else:  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #234 (line in Coconut source)
                try: assert not _coconut.isinstance(alignment, AlignMiddle)  #234 (line in Coconut source)
                finally: pass  #234 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AlignBottom):  #234 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_1, AlignBottom, 'AlignBottom', 0)  #234 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #234 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #234 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #234 (line in Coconut source)
                if TYPE_CHECKING:  #234 (line in Coconut source)
                    try: assert _coconut.isinstance(alignment, AlignBottom)  #234 (line in Coconut source)
                    finally: pass  #234 (line in Coconut source)
                _coconut_where_aligned_1 = padTop(Max(), cell)  #234 (line in Coconut source)


            else:  #231 (line in Coconut source)
                if TYPE_CHECKING:  #231 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #231 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, AlignTop) or _coconut.isinstance(_coconut_case_match_to_1, AlignMiddle) or _coconut.isinstance(_coconut_case_match_to_1, AlignBottom):  #231 (line in Coconut source)
                        _coconut.match_already_handled()  #231 (line in Coconut source)
                    else:  #231 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #231 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #231 (line in Coconut source)

                if _coconut_case_match_check_1 is False:  #231 (line in Coconut source)
                    raise _coconut_MatchError('aligned = match alignment:', _coconut_case_match_to_1)  #231 (line in Coconut source)

    return _coconut_tail_call_of(vLimit)(height, _coconut_where_aligned_1)  #230 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_align_row)  #229 (line in Coconut source)


__all__ = [  #237 (line in Coconut source)
    "ColumnAlignment",  #238 (line in Coconut source)
    "RowAlignment",  #239 (line in Coconut source)
    "TableException",  #240 (line in Coconut source)
    "TEUnequalRowSizes",  #241 (line in Coconut source)
    "TEInvalidCellSizePolicy",  #242 (line in Coconut source)
    "BorderConfiguration",  #243 (line in Coconut source)
    "Table",  #244 (line in Coconut source)
    "table",  #245 (line in Coconut source)
    "surroundingBorder",  #246 (line in Coconut source)
    "rowBorders",  #247 (line in Coconut source)
    "columnBorders",  #248 (line in Coconut source)
    "setColAlignment",  #249 (line in Coconut source)
    "setRowAlignment",  #250 (line in Coconut source)
    "alignLeft",  #251 (line in Coconut source)
    "alignCenter",  #252 (line in Coconut source)
    "alignRight",  #253 (line in Coconut source)
    "alignTop",  #254 (line in Coconut source)
    "alignMiddle",  #255 (line in Coconut source)
    "alignBottom",  #256 (line in Coconut source)
    "setDefaultColAlignment",  #257 (line in Coconut source)
    "setDefaultRowAlignment",  #258 (line in Coconut source)
    "RenderedTableCells",  #259 (line in Coconut source)
    "renderTable",  #260 (line in Coconut source)
    "addBorders",  #261 (line in Coconut source)
    "tableCellLayout",  #262 (line in Coconut source)
    "alignColumns",  #263 (line in Coconut source)
    "AlignLeft",  #264 (line in Coconut source)
    "AlignCenter",  #265 (line in Coconut source)
    "AlignRight",  #266 (line in Coconut source)
    "AlignTop",  #267 (line in Coconut source)
    "AlignMiddle",  #268 (line in Coconut source)
    "AlignBottom"]  #269 (line in Coconut source)
