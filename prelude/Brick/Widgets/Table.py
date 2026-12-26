#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2abaa707

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.Brick.Types.Common import Edges  #9 (line in Coconut source)
from prelude.Brick.Types.Internal import Context  #10 (line in Coconut source)
from prelude.Brick.Types.Internal import Fixed  #10 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderM  #10 (line in Coconut source)
from prelude.Brick.Types.Internal import RenderState  #10 (line in Coconut source)
from prelude.Brick.Types.Internal import Result  #10 (line in Coconut source)
from prelude.Brick.Types.Internal import Widget  #10 (line in Coconut source)
from prelude.Brick.Widgets.Border import hBorder  #18 (line in Coconut source)
from prelude.Brick.Widgets.Border import joinableBorder  #18 (line in Coconut source)
from prelude.Brick.Widgets.Border import vBorder  #18 (line in Coconut source)
from prelude.Brick.Widgets.Center import hCenter  #19 (line in Coconut source)
from prelude.Brick.Widgets.Center import vCenter  #19 (line in Coconut source)
from prelude.Brick.Widgets.Core import Max  #20 (line in Coconut source)
from prelude.Brick.Widgets.Core import drawnAs  #20 (line in Coconut source)
from prelude.Brick.Widgets.Core import hBox  #20 (line in Coconut source)
from prelude.Brick.Widgets.Core import hLimit  #20 (line in Coconut source)
from prelude.Brick.Widgets.Core import joinBorders  #20 (line in Coconut source)
from prelude.Brick.Widgets.Core import padBottom  #20 (line in Coconut source)
from prelude.Brick.Widgets.Core import padLeft  #20 (line in Coconut source)
from prelude.Brick.Widgets.Core import padRight  #20 (line in Coconut source)
from prelude.Brick.Widgets.Core import padTop  #20 (line in Coconut source)
from prelude.Brick.Widgets.Core import vBox  #20 (line in Coconut source)
from prelude.Brick.Widgets.Core import vLimit  #20 (line in Coconut source)
from prelude.Data.List import intersperse  #33 (line in Coconut source)
from prelude.Graphics.Vty.Image import charFill  #34 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageHeight  #34 (line in Coconut source)
from prelude.Graphics.Vty.Image import imageWidth  #34 (line in Coconut source)
from prelude.base.deriving import deriving  #35 (line in Coconut source)
from prelude.base.deriving import Read  #35 (line in Coconut source)


@deriving(Read)  #38 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ColumnAlignment'))  #39 (line in Coconut source)
class _coconut_union_ColumnAlignment(_coconut.union_base):  #39 (line in Coconut source)
    """data ColumnAlignment = AlignLeft | AlignCenter | AlignRight"""  #40 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlignLeft], _coconut.typing.Type[AlignCenter], _coconut.typing.Type[AlignRight]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ColumnAlignment]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('AlignLeft', 'AlignCenter', 'AlignRight')  #39 (line in Coconut source)
class AlignLeft(_coconut_union_ColumnAlignment, _coconut.collections.namedtuple("AlignLeft", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

class AlignCenter(_coconut_union_ColumnAlignment, _coconut.collections.namedtuple("AlignCenter", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class AlignRight(_coconut_union_ColumnAlignment, _coconut.collections.namedtuple("AlignRight", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)



if TYPE_CHECKING:  #39 (line in Coconut source)
    ColumnAlignment = AlignLeft | AlignCenter | AlignRight  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_ColumnAlignment.__union_variants__ = (AlignLeft, AlignCenter, AlignRight)  #39 (line in Coconut source)
    _coconut_union_ColumnAlignment.__union__ = _coconut_union_ColumnAlignment  #39 (line in Coconut source)
    ColumnAlignment = _coconut_union_ColumnAlignment  #39 (line in Coconut source)

@deriving(Read)  #46 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RowAlignment'))  #47 (line in Coconut source)
class _coconut_union_RowAlignment(_coconut.union_base):  #47 (line in Coconut source)
    """data RowAlignment = AlignTop | AlignMiddle | AlignBottom"""  #48 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AlignTop], _coconut.typing.Type[AlignMiddle], _coconut.typing.Type[AlignBottom]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RowAlignment]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('AlignTop', 'AlignMiddle', 'AlignBottom')  #47 (line in Coconut source)
class AlignTop(_coconut_union_RowAlignment, _coconut.collections.namedtuple("AlignTop", ()), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

class AlignMiddle(_coconut_union_RowAlignment, _coconut.collections.namedtuple("AlignMiddle", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class AlignBottom(_coconut_union_RowAlignment, _coconut.collections.namedtuple("AlignBottom", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)



if TYPE_CHECKING:  #47 (line in Coconut source)
    RowAlignment = AlignTop | AlignMiddle | AlignBottom  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_RowAlignment.__union_variants__ = (AlignTop, AlignMiddle, AlignBottom)  #47 (line in Coconut source)
    _coconut_union_RowAlignment.__union__ = _coconut_union_RowAlignment  #47 (line in Coconut source)
    RowAlignment = _coconut_union_RowAlignment  #47 (line in Coconut source)

class TableException(Exception):  #54 (line in Coconut source)
    """data TableException = TEUnequalRowSizes | TEInvalidCellSizePolicy; instance Exception TableException"""  #55 (line in Coconut source)


def TEUnequalRowSizes() -> TableException:  #58 (line in Coconut source)
    """TEUnequalRowSizes :: TableException"""  #59 (line in Coconut source)
    return TableException("the rows of a table should all have as many cells")  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(TEUnequalRowSizes)  #58 (line in Coconut source)


def TEInvalidCellSizePolicy() -> TableException:  #63 (line in Coconut source)
    """TEInvalidCellSizePolicy :: TableException"""  #64 (line in Coconut source)
    return TableException("the cells of a table should all be Fixed in both directions")  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(TEInvalidCellSizePolicy)  #63 (line in Coconut source)


class BorderConfiguration(_coconut.NamedTuple("BorderConfiguration", [("drawSurroundingBorder", 'bool'), ("drawRowBorders", 'bool'), ("drawColumnBorders", 'bool')])):  #68 (line in Coconut source)
    """
    data BorderConfiguration = BorderConfiguration {drawSurroundingBorder, drawRowBorders, drawColumnBorders :: Bool}
    """  #75 (line in Coconut source)


    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('drawSurroundingBorder', 'drawRowBorders', 'drawColumnBorders')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        drawSurroundingBorder: bool  #68 (line in Coconut source)
        drawRowBorders: bool  #68 (line in Coconut source)
        drawColumnBorders: bool  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (drawSurroundingBorder, drawRowBorders, drawColumnBorders,) = _coconut.data_field_getters(3)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    def __new__(cls,  #68 (line in Coconut source)
        drawSurroundingBorder: bool=True,  #69 (line in Coconut source)
        drawRowBorders: bool=True,  #70 (line in Coconut source)
        drawColumnBorders: bool=True):  #71 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (drawSurroundingBorder, drawRowBorders, drawColumnBorders))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #68 (line in Coconut source)
        _field_defaults = {"drawSurroundingBorder": __new__.__defaults__[0], "drawRowBorders": __new__.__defaults__[1], "drawColumnBorders": __new__.__defaults__[2]}  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('drawSurroundingBorder', 'drawRowBorders', 'drawColumnBorders'))  #68 (line in Coconut source)

_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #78 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_Table(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]', 'T.Any', 'T.Any', 'ColumnAlignment', 'RowAlignment', 'BorderConfiguration'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0]):  #78 (line in Coconut source)
        __match_args__ = ('tableRows', 'columnAlignments', 'rowAlignments', 'defaultColumnAlignment', 'defaultRowAlignment', 'tableBorderConfiguration')  #78 (line in Coconut source)
        def __new__(cls,  #78 (line in Coconut source)
            tableRows: '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]',  #79 (line in Coconut source)
            columnAlignments: 'T.Any',  #80 (line in Coconut source)
            rowAlignments: 'T.Any',  #81 (line in Coconut source)
            defaultColumnAlignment: 'ColumnAlignment',  #82 (line in Coconut source)
            defaultRowAlignment: 'RowAlignment',  #83 (line in Coconut source)
            tableBorderConfiguration: 'BorderConfiguration'):  #84 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def tableRows(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def columnAlignments(self) -> 'T.Any':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def rowAlignments(self) -> 'T.Any':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def defaultColumnAlignment(self) -> 'ColumnAlignment':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def defaultRowAlignment(self) -> 'RowAlignment':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def tableBorderConfiguration(self) -> 'BorderConfiguration':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_Table(_coconut.NamedTuple("Table", [("tableRows", '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]'), ("columnAlignments", 'T.Any'), ("rowAlignments", 'T.Any'), ("defaultColumnAlignment", 'ColumnAlignment'), ("defaultRowAlignment", 'RowAlignment'), ("tableBorderConfiguration", 'BorderConfiguration')]), _coconut.typing.Generic[_coconut_typevar_N_0]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
class Table(_coconut_data_fields_Table[_coconut_typevar_N_0], _coconut.typing.Generic[_coconut_typevar_N_0]):  #78 (line in Coconut source)
    """data Table n"""  #86 (line in Coconut source)


    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('tableRows', 'columnAlignments', 'rowAlignments', 'defaultColumnAlignment', 'defaultRowAlignment', 'tableBorderConfiguration')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        tableRows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]]  #78 (line in Coconut source)
        columnAlignments: T.Any  #78 (line in Coconut source)
        rowAlignments: T.Any  #78 (line in Coconut source)
        defaultColumnAlignment: ColumnAlignment  #78 (line in Coconut source)
        defaultRowAlignment: RowAlignment  #78 (line in Coconut source)
        tableBorderConfiguration: BorderConfiguration  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tableRows, columnAlignments, rowAlignments, defaultColumnAlignment, defaultRowAlignment, tableBorderConfiguration,) = _coconut.data_field_getters(6)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    def __new__(cls,  #78 (line in Coconut source)
        tableRows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_0]]],  #79 (line in Coconut source)
        columnAlignments: T.Any=frozendict(),  #80 (line in Coconut source)
        rowAlignments: T.Any=frozendict(),  #81 (line in Coconut source)
        defaultColumnAlignment: ColumnAlignment=AlignLeft(),  #82 (line in Coconut source)
        defaultRowAlignment: RowAlignment=AlignTop(),  #83 (line in Coconut source)
        tableBorderConfiguration: BorderConfiguration=BorderConfiguration()):  #84 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tableRows, columnAlignments, rowAlignments, defaultColumnAlignment, defaultRowAlignment, tableBorderConfiguration))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #78 (line in Coconut source)
        _field_defaults = {"columnAlignments": __new__.__defaults__[0], "rowAlignments": __new__.__defaults__[1], "defaultColumnAlignment": __new__.__defaults__[2], "defaultRowAlignment": __new__.__defaults__[3], "tableBorderConfiguration": __new__.__defaults__[4]}  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tableRows', 'columnAlignments', 'rowAlignments', 'defaultColumnAlignment', 'defaultRowAlignment', 'tableBorderConfiguration'))  #78 (line in Coconut source)

_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #89 (line in Coconut source)

def table(rows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_1]]]) -> Table[_coconut_typevar_N_1]:  #89 (line in Coconut source)
    """
    table :: [[Widget n]] -> Table n
    -- each column is as wide as its widest cell, and each row as tall as its
    --  tallest, so the cells have to be Fixed
    """  #94 (line in Coconut source)
    if not all(  #95 (line in Coconut source)
        ((isinstance)(size, Fixed)  #96 (line in Coconut source)
        for row in rows  #97 (line in Coconut source)
        for cell in row  #98 (line in Coconut source)
        for size in (cell.hSize, cell.vSize))):  #99 (line in Coconut source)
        raise TEInvalidCellSizePolicy()  #101 (line in Coconut source)
    if len({len(row) for row in rows}) > 1:  #102 (line in Coconut source)
        raise TEUnequalRowSizes()  #103 (line in Coconut source)
    return Table(rows)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #89 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def _with_borders(t: Table[T.Any], **changes: bool) -> Table[T.Any]:  #107 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(tableBorderConfiguration=t.tableBorderConfiguration._replace(**changes))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_borders)  #107 (line in Coconut source)


_coconut_typevar_N_2 = _coconut.typing.TypeVar("_coconut_typevar_N_2", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def surroundingBorder(drawn: bool, t: Table[_coconut_typevar_N_2]) -> Table[_coconut_typevar_N_2]:  #111 (line in Coconut source)
    """surroundingBorder :: Bool -> Table n -> Table n"""  #112 (line in Coconut source)
    return _coconut_tail_call_of(_with_borders)(t, drawSurroundingBorder=drawn)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(surroundingBorder)  #111 (line in Coconut source)


_coconut_typevar_N_3 = _coconut.typing.TypeVar("_coconut_typevar_N_3", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def rowBorders(drawn: bool, t: Table[_coconut_typevar_N_3]) -> Table[_coconut_typevar_N_3]:  #116 (line in Coconut source)
    """rowBorders :: Bool -> Table n -> Table n"""  #117 (line in Coconut source)
    return _coconut_tail_call_of(_with_borders)(t, drawRowBorders=drawn)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowBorders)  #116 (line in Coconut source)


_coconut_typevar_N_4 = _coconut.typing.TypeVar("_coconut_typevar_N_4", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #122 (line in Coconut source)
def columnBorders(drawn: bool, t: Table[_coconut_typevar_N_4]) -> Table[_coconut_typevar_N_4]:  #121 (line in Coconut source)
    """columnBorders :: Bool -> Table n -> Table n"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(_with_borders)(t, drawColumnBorders=drawn)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(columnBorders)  #121 (line in Coconut source)


_coconut_typevar_N_5 = _coconut.typing.TypeVar("_coconut_typevar_N_5", infer_variance=True)  #126 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def setColAlignment(  #126 (line in Coconut source)
    alignment: ColumnAlignment,  #127 (line in Coconut source)
    column: int,  #128 (line in Coconut source)
    t: Table[_coconut_typevar_N_5]  #129 (line in Coconut source)
    ) -> Table[_coconut_typevar_N_5]:  #130 (line in Coconut source)
    """setColAlignment :: ColumnAlignment -> Int -> Table n -> Table n -- of one column, from 0"""  #131 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(columnAlignments=t.columnAlignments | {column: alignment})  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setColAlignment)  #126 (line in Coconut source)


_coconut_typevar_N_6 = _coconut.typing.TypeVar("_coconut_typevar_N_6", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def setRowAlignment(alignment: RowAlignment, row: int, t: Table[_coconut_typevar_N_6]) -> Table[_coconut_typevar_N_6]:  #135 (line in Coconut source)
    """setRowAlignment :: RowAlignment -> Int -> Table n -> Table n"""  #136 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(rowAlignments=t.rowAlignments | {row: alignment})  #137 (line in Coconut source)


#: alignLeft, alignCenter, alignRight, alignTop, alignMiddle, alignBottom :: Int -> Table n -> Table n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRowAlignment)  #135 (line in Coconut source)


alignLeft = _coconut_partial(setColAlignment, AlignLeft())  #141 (line in Coconut source)
alignCenter = _coconut_partial(setColAlignment, AlignCenter())  #142 (line in Coconut source)
alignRight = _coconut_partial(setColAlignment, AlignRight())  #143 (line in Coconut source)
alignTop = _coconut_partial(setRowAlignment, AlignTop())  #144 (line in Coconut source)
alignMiddle = _coconut_partial(setRowAlignment, AlignMiddle())  #145 (line in Coconut source)
alignBottom = _coconut_partial(setRowAlignment, AlignBottom())  #146 (line in Coconut source)


_coconut_typevar_N_7 = _coconut.typing.TypeVar("_coconut_typevar_N_7", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def setDefaultColAlignment(alignment: ColumnAlignment, t: Table[_coconut_typevar_N_7]) -> Table[_coconut_typevar_N_7]:  #149 (line in Coconut source)
    """setDefaultColAlignment :: ColumnAlignment -> Table n -> Table n"""  #150 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(defaultColumnAlignment=alignment)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDefaultColAlignment)  #149 (line in Coconut source)


_coconut_typevar_N_8 = _coconut.typing.TypeVar("_coconut_typevar_N_8", infer_variance=True)  #154 (line in Coconut source)

@_coconut_tco  #155 (line in Coconut source)
def setDefaultRowAlignment(alignment: RowAlignment, t: Table[_coconut_typevar_N_8]) -> Table[_coconut_typevar_N_8]:  #154 (line in Coconut source)
    """setDefaultRowAlignment :: RowAlignment -> Table n -> Table n"""  #155 (line in Coconut source)
    return _coconut_tail_call_of(t._replace)(defaultRowAlignment=alignment)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setDefaultRowAlignment)  #154 (line in Coconut source)


_coconut_typevar_N_9 = _coconut.typing.TypeVar("_coconut_typevar_N_9", infer_variance=True)  #159 (line in Coconut source)
if TYPE_CHECKING:  #159 (line in Coconut source)
    class _coconut_data_fields_RenderedTableCells(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]', '_coconut.typing.Sequence[int]', '_coconut.typing.Sequence[int]', 'BorderConfiguration'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_9]):  #159 (line in Coconut source)
        __match_args__ = ('renderedTableRows', 'renderedTableColumnWidths', 'renderedTableRowHeights', 'borderConfiguration')  #159 (line in Coconut source)
        def __new__(cls,  #159 (line in Coconut source)
            renderedTableRows: '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]',  #160 (line in Coconut source)
            renderedTableColumnWidths: '_coconut.typing.Sequence[int]',  #161 (line in Coconut source)
            renderedTableRowHeights: '_coconut.typing.Sequence[int]',  #162 (line in Coconut source)
            borderConfiguration: 'BorderConfiguration'):  #163 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #159 (line in Coconut source)
        @_coconut.property  #159 (line in Coconut source)
        def renderedTableRows(self) -> '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
        @_coconut.property  #159 (line in Coconut source)
        def renderedTableColumnWidths(self) -> '_coconut.typing.Sequence[int]':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
        @_coconut.property  #159 (line in Coconut source)
        def renderedTableRowHeights(self) -> '_coconut.typing.Sequence[int]':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
        @_coconut.property  #159 (line in Coconut source)
        def borderConfiguration(self) -> 'BorderConfiguration':  #159 (line in Coconut source)
            raise _coconut.NotImplementedError()  #159 (line in Coconut source)
else:  #159 (line in Coconut source)
    class _coconut_data_fields_RenderedTableCells(_coconut.NamedTuple("RenderedTableCells", [("renderedTableRows", '_coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]'), ("renderedTableColumnWidths", '_coconut.typing.Sequence[int]'), ("renderedTableRowHeights", '_coconut.typing.Sequence[int]'), ("borderConfiguration", 'BorderConfiguration')]), _coconut.typing.Generic[_coconut_typevar_N_9]):  #159 (line in Coconut source)
        __slots__ = ()  #159 (line in Coconut source)
class RenderedTableCells(_coconut_data_fields_RenderedTableCells[_coconut_typevar_N_9], _coconut.typing.Generic[_coconut_typevar_N_9]):  #159 (line in Coconut source)
    """
    data RenderedTableCells n = RenderedTableCells {renderedTableRows :: [[Widget n]],
        renderedTableColumnWidths, renderedTableRowHeights :: [Int], borderConfiguration :: BorderConfiguration}
    -- cells of the right sizes, to be put in another layout, or in several
    """  #169 (line in Coconut source)


    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('renderedTableRows', 'renderedTableColumnWidths', 'renderedTableRowHeights', 'borderConfiguration')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        renderedTableRows: _coconut.typing.Sequence[_coconut.typing.Sequence[Widget[_coconut_typevar_N_9]]]  #159 (line in Coconut source)
        renderedTableColumnWidths: _coconut.typing.Sequence[int]  #159 (line in Coconut source)
        renderedTableRowHeights: _coconut.typing.Sequence[int]  #159 (line in Coconut source)
        borderConfiguration: BorderConfiguration  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (renderedTableRows, renderedTableColumnWidths, renderedTableRowHeights, borderConfiguration,) = _coconut.data_field_getters(4)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('renderedTableRows', 'renderedTableColumnWidths', 'renderedTableRowHeights', 'borderConfiguration'))  #159 (line in Coconut source)

_coconut_typevar_N_10 = _coconut.typing.TypeVar("_coconut_typevar_N_10", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def renderTable(t: Table[_coconut_typevar_N_10]) -> Widget[_coconut_typevar_N_10]:  #172 (line in Coconut source)
    """renderTable :: Table n -> Widget n"""  #173 (line in Coconut source)
    return _coconut_tail_call_of(joinBorders)(  #174 (line in Coconut source)
        Widget(  #175 (line in Coconut source)
            Fixed(), Fixed(), tableCellLayout(t).__fmap__(_bordered).__bind__(((lambda _coconut_obj: _coconut_obj.render) if TYPE_CHECKING else _coconut.operator.attrgetter("render")))))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderTable)  #172 (line in Coconut source)


_coconut_typevar_N_11 = _coconut.typing.TypeVar("_coconut_typevar_N_11", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def addBorders(cells: RenderedTableCells[_coconut_typevar_N_11]) -> RenderM[_coconut_typevar_N_11, Widget[_coconut_typevar_N_11]]:  #181 (line in Coconut source)
    """addBorders :: RenderedTableCells n -> RenderM n (Widget n)"""  #182 (line in Coconut source)
    return _coconut_tail_call_of(RenderM.__pure__)(_bordered(cells))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addBorders)  #181 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _bordered(cells: RenderedTableCells[T.Any]) -> Widget[T.Any]:  #186 (line in Coconut source)
    around, between_rows, between_columns = cells.borderConfiguration  #187 (line in Coconut source)
    widths, heights = cells.renderedTableColumnWidths, cells.renderedTableRowHeights  #188 (line in Coconut source)
    across = hLimit(  #189 (line in Coconut source)
        sum(widths) + (max(0, len(widths) - 1) if between_columns else 0), hBorder)  #190 (line in Coconut source)
    down = vLimit(  #192 (line in Coconut source)
        sum(heights) + (max(0, len(heights) - 1) if between_rows else 0), vBorder)  #193 (line in Coconut source)
    rows = [  #195 (line in Coconut source)
        hBox(intersperse(vLimit(height, vBorder), row) if between_columns else row)  #196 (line in Coconut source)
        for height, row in zip(heights, cells.renderedTableRows)]  #197 (line in Coconut source)
    body = vBox(intersperse(across, rows) if between_rows else rows)  #199 (line in Coconut source)
    if around:  #208 (line in Coconut source)
        return _coconut_tail_call_of(hBox)([  #200 (line in Coconut source)
            vBox(  #201 (line in Coconut source)
                [_corner(False, True, False, True), down, _corner(True, False, False, True)]),  #202 (line in Coconut source)
            vBox([across, body, across]),  #204 (line in Coconut source)
            vBox(  #205 (line in Coconut source)
                [_corner(False, True, True, False), down, _corner(True, False, True, False)])])  #206 (line in Coconut source)
    return body  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bordered)  #186 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _corner(top: bool, bottom: bool, left: bool, right: bool) -> Widget[T.Any]:  #211 (line in Coconut source)
    return _coconut_tail_call_of(joinableBorder)(Edges(top, bottom, left, right))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_corner)  #211 (line in Coconut source)


_coconut_typevar_N_12 = _coconut.typing.TypeVar("_coconut_typevar_N_12", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def tableCellLayout(t: Table[_coconut_typevar_N_12]) -> RenderM[_coconut_typevar_N_12, RenderedTableCells[_coconut_typevar_N_12]]:  #215 (line in Coconut source)
    """tableCellLayout :: Table n -> RenderM n (RenderedTableCells n) -- without borders"""  #216 (line in Coconut source)
    return _coconut_tail_call_of(RenderM)(_coconut_partial(_lay_out, t))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tableCellLayout)  #215 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    _DrawnRows = _coconut.TypeAliasType("_DrawnRows", 'T.List[T.List[Result[T.Any]]]')  # type: _coconut.typing.TypeAlias  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    _DrawnRows = _coconut_type_alias('_DrawnRows', 'T.List[T.List[Result[T.Any]]]', _coconut.globals())  #220 (line in Coconut source)



def _lay_out(  #223 (line in Coconut source)
    t: Table[T.Any],  #224 (line in Coconut source)
    context: Context[T.Any],  #225 (line in Coconut source)
    state: RenderState[T.Any]) -> (  #226 (line in Coconut source)
    _coconut.typing.Tuple[RenderedTableCells[T.Any], RenderState[T.Any]]):  #227 (line in Coconut source)
    def draw(  #228 (line in Coconut source)
        before: (_coconut.typing.Tuple[T.List[Result[T.Any]], RenderState[T.Any]]),  #229 (line in Coconut source)
        cell: Widget[T.Any]) -> (  #230 (line in Coconut source)
        _coconut.typing.Tuple[T.List[Result[T.Any]], RenderState[T.Any]]):  #231 (line in Coconut source)
        result, after = cell.render.run(context, before[1])  #232 (line in Coconut source)
        return before[0] + [result,], after  #233 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw, None,  #228 (line in Coconut source)
        lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "Result": lambda: Result, "RenderState": lambda: RenderState,  #229 (line in Coconut source)
        "Widget": lambda: Widget})  #230 (line in Coconut source)


    def draw_row(  #235 (line in Coconut source)
        before: (_coconut.typing.Tuple[_DrawnRows, RenderState[T.Any]]),  #236 (line in Coconut source)
        row: _coconut.typing.Sequence[Widget[T.Any]]) -> (  #237 (line in Coconut source)
        _coconut.typing.Tuple[_DrawnRows, RenderState[T.Any]]):  #238 (line in Coconut source)
        results, after = reduce(draw, row, ([], before[1]))  #239 (line in Coconut source)
        return before[0] + [results,], after  #240 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(draw_row, None,  #235 (line in Coconut source)
        lambda: {"_coconut": lambda: _coconut, "_DrawnRows": lambda: _DrawnRows, "RenderState": lambda: RenderState, "T": lambda: T,  #236 (line in Coconut source)
        "Widget": lambda: Widget})  #237 (line in Coconut source)


    rows, final = reduce(draw_row, t.tableRows, ([], state))  #242 (line in Coconut source)
    heights = [max((imageHeight(cell.image) for cell in row), default=0) for row in rows]  #243 (line in Coconut source)
    widths = [max((imageWidth(cell.image) for cell in column)) for column in zip(*rows)]  #244 (line in Coconut source)
    alignments = [  #245 (line in Coconut source)
        t.columnAlignments.get(n, t.defaultColumnAlignment) for n in range(len(widths))]  #246 (line in Coconut source)

    @_coconut_tco  #249 (line in Coconut source)
    def filled(width: int, height: int, cell: Result[T.Any]) -> Result[T.Any]:  #249 (line in Coconut source)
        if imageWidth(cell.image) or imageHeight(cell.image):  #250 (line in Coconut source)
            return cell  #250 (line in Coconut source)
        return _coconut_tail_call_of(cell._replace)(  #250 (line in Coconut source)
            image=charFill(context.attr, " ", width, height))  #251 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(filled, None, lambda: {"int": lambda: int, "Result": lambda: Result, "T": lambda: T})  #249 (line in Coconut source)


    return RenderedTableCells([  #254 (line in Coconut source)
            alignColumns(alignments, widths, [  #256 (line in Coconut source)
                _align_row(  #257 (line in Coconut source)
                    height,  #258 (line in Coconut source)
                    t.rowAlignments.get(n, t.defaultRowAlignment),  #259 (line in Coconut source)
                    drawnAs(filled(width, height, cell)))  #260 (line in Coconut source)
                for width, cell in zip(widths, row)])  #262 (line in Coconut source)
            for n, (height, row) in enumerate(zip(heights, rows))],  #264 (line in Coconut source)
        widths,  #266 (line in Coconut source)
        heights,  #267 (line in Coconut source)
        t.tableBorderConfiguration), final  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lay_out)  #223 (line in Coconut source)


_coconut_typevar_N_13 = _coconut.typing.TypeVar("_coconut_typevar_N_13", infer_variance=True)  #272 (line in Coconut source)

def alignColumns(  #272 (line in Coconut source)
    alignments: _coconut.typing.Sequence[ColumnAlignment],  #273 (line in Coconut source)
    widths: _coconut.typing.Sequence[int],  #274 (line in Coconut source)
    cells: _coconut.typing.Sequence[Widget[_coconut_typevar_N_13]]  #275 (line in Coconut source)
    ) -> T.List[Widget[_coconut_typevar_N_13]]:  #276 (line in Coconut source)
    """alignColumns :: [ColumnAlignment] -> [Int] -> [Widget n] -> [Widget n] -- the cells of one row"""  #277 (line in Coconut source)
    return [  #278 (line in Coconut source)
        _align_column(width, alignment, cell)  #279 (line in Coconut source)
        for alignment, width, cell in zip(alignments, widths, cells)]  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alignColumns)  #272 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _align_column(  #284 (line in Coconut source)
    width: int,  #285 (line in Coconut source)
    alignment: ColumnAlignment,  #286 (line in Coconut source)
    cell: Widget[T.Any]  #287 (line in Coconut source)
    ) -> Widget[T.Any]:  #288 (line in Coconut source)
    _coconut_case_match_to_0 = alignment  #289 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #291 (line in Coconut source)
    if TYPE_CHECKING:  #291 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #291 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, AlignLeft):  #291 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, AlignLeft, 'AlignLeft', 0)  #291 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #291 (line in Coconut source)
            _coconut_case_match_check_0 = True  #291 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #291 (line in Coconut source)
        if TYPE_CHECKING:  #291 (line in Coconut source)
            try: assert _coconut.isinstance(alignment, AlignLeft)  #291 (line in Coconut source)
            finally: pass  #291 (line in Coconut source)
        _coconut_where_aligned_0 = padRight(Max(), cell)  #291 (line in Coconut source)
    else:  #292 (line in Coconut source)
        if TYPE_CHECKING:  #292 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #292 (line in Coconut source)
            try: assert not _coconut.isinstance(alignment, AlignLeft)  #292 (line in Coconut source)
            finally: pass  #292 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, AlignCenter):  #292 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, AlignCenter, 'AlignCenter', 0)  #292 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #292 (line in Coconut source)
                _coconut_case_match_check_0 = True  #292 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #292 (line in Coconut source)
            if TYPE_CHECKING:  #292 (line in Coconut source)
                try: assert _coconut.isinstance(alignment, AlignCenter)  #292 (line in Coconut source)
                finally: pass  #292 (line in Coconut source)
            _coconut_where_aligned_0 = hCenter(cell)  #292 (line in Coconut source)
        else:  #293 (line in Coconut source)
            if TYPE_CHECKING:  #293 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #293 (line in Coconut source)
                try: assert not _coconut.isinstance(alignment, AlignCenter)  #293 (line in Coconut source)
                finally: pass  #293 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, AlignRight):  #293 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, AlignRight, 'AlignRight', 0)  #293 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #293 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #293 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #293 (line in Coconut source)
                if TYPE_CHECKING:  #293 (line in Coconut source)
                    try: assert _coconut.isinstance(alignment, AlignRight)  #293 (line in Coconut source)
                    finally: pass  #293 (line in Coconut source)
                _coconut_where_aligned_0 = padLeft(Max(), cell)  #293 (line in Coconut source)


            else:  #290 (line in Coconut source)
                if TYPE_CHECKING:  #290 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #290 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, AlignLeft) or _coconut.isinstance(_coconut_case_match_to_0, AlignCenter) or _coconut.isinstance(_coconut_case_match_to_0, AlignRight):  #290 (line in Coconut source)
                        _coconut.match_already_handled()  #290 (line in Coconut source)
                    else:  #290 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #290 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #290 (line in Coconut source)

                if _coconut_case_match_check_0 is False:  #290 (line in Coconut source)
                    raise _coconut_MatchError('aligned = match alignment:', _coconut_case_match_to_0)  #290 (line in Coconut source)

    return _coconut_tail_call_of(hLimit)(width, _coconut_where_aligned_0)  #289 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_align_column)  #284 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def _align_row(  #296 (line in Coconut source)
    height: int,  #297 (line in Coconut source)
    alignment: RowAlignment,  #298 (line in Coconut source)
    cell: Widget[T.Any]  #299 (line in Coconut source)
    ) -> Widget[T.Any]:  #300 (line in Coconut source)
    _coconut_case_match_to_1 = alignment  #301 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #303 (line in Coconut source)
    if TYPE_CHECKING:  #303 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #303 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, AlignTop):  #303 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_1, AlignTop, 'AlignTop', 0)  #303 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #303 (line in Coconut source)
            _coconut_case_match_check_1 = True  #303 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            try: assert _coconut.isinstance(alignment, AlignTop)  #303 (line in Coconut source)
            finally: pass  #303 (line in Coconut source)
        _coconut_where_aligned_1 = padBottom(Max(), cell)  #303 (line in Coconut source)
    else:  #304 (line in Coconut source)
        if TYPE_CHECKING:  #304 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #304 (line in Coconut source)
            try: assert not _coconut.isinstance(alignment, AlignTop)  #304 (line in Coconut source)
            finally: pass  #304 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, AlignMiddle):  #304 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_1, AlignMiddle, 'AlignMiddle', 0)  #304 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #304 (line in Coconut source)
                _coconut_case_match_check_1 = True  #304 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #304 (line in Coconut source)
            if TYPE_CHECKING:  #304 (line in Coconut source)
                try: assert _coconut.isinstance(alignment, AlignMiddle)  #304 (line in Coconut source)
                finally: pass  #304 (line in Coconut source)
            _coconut_where_aligned_1 = vCenter(cell)  #304 (line in Coconut source)
        else:  #305 (line in Coconut source)
            if TYPE_CHECKING:  #305 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #305 (line in Coconut source)
                try: assert not _coconut.isinstance(alignment, AlignMiddle)  #305 (line in Coconut source)
                finally: pass  #305 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, AlignBottom):  #305 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_case_match_to_1, AlignBottom, 'AlignBottom', 0)  #305 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #305 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #305 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #305 (line in Coconut source)
                if TYPE_CHECKING:  #305 (line in Coconut source)
                    try: assert _coconut.isinstance(alignment, AlignBottom)  #305 (line in Coconut source)
                    finally: pass  #305 (line in Coconut source)
                _coconut_where_aligned_1 = padTop(Max(), cell)  #305 (line in Coconut source)


            else:  #302 (line in Coconut source)
                if TYPE_CHECKING:  #302 (line in Coconut source)
                    _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #302 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, AlignTop) or _coconut.isinstance(_coconut_case_match_to_1, AlignMiddle) or _coconut.isinstance(_coconut_case_match_to_1, AlignBottom):  #302 (line in Coconut source)
                        _coconut.match_already_handled()  #302 (line in Coconut source)
                    else:  #302 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_1)  #302 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_1)  #302 (line in Coconut source)

                if _coconut_case_match_check_1 is False:  #302 (line in Coconut source)
                    raise _coconut_MatchError('aligned = match alignment:', _coconut_case_match_to_1)  #302 (line in Coconut source)

    return _coconut_tail_call_of(vLimit)(height, _coconut_where_aligned_1)  #301 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_align_row)  #296 (line in Coconut source)


__all__ = [  #308 (line in Coconut source)
    "ColumnAlignment",  #309 (line in Coconut source)
    "RowAlignment",  #310 (line in Coconut source)
    "TableException",  #311 (line in Coconut source)
    "TEUnequalRowSizes",  #312 (line in Coconut source)
    "TEInvalidCellSizePolicy",  #313 (line in Coconut source)
    "BorderConfiguration",  #314 (line in Coconut source)
    "Table",  #315 (line in Coconut source)
    "table",  #316 (line in Coconut source)
    "surroundingBorder",  #317 (line in Coconut source)
    "rowBorders",  #318 (line in Coconut source)
    "columnBorders",  #319 (line in Coconut source)
    "setColAlignment",  #320 (line in Coconut source)
    "setRowAlignment",  #321 (line in Coconut source)
    "alignLeft",  #322 (line in Coconut source)
    "alignCenter",  #323 (line in Coconut source)
    "alignRight",  #324 (line in Coconut source)
    "alignTop",  #325 (line in Coconut source)
    "alignMiddle",  #326 (line in Coconut source)
    "alignBottom",  #327 (line in Coconut source)
    "setDefaultColAlignment",  #328 (line in Coconut source)
    "setDefaultRowAlignment",  #329 (line in Coconut source)
    "RenderedTableCells",  #330 (line in Coconut source)
    "renderTable",  #331 (line in Coconut source)
    "addBorders",  #332 (line in Coconut source)
    "tableCellLayout",  #333 (line in Coconut source)
    "alignColumns",  #334 (line in Coconut source)
    "AlignLeft",  #335 (line in Coconut source)
    "AlignCenter",  #336 (line in Coconut source)
    "AlignRight",  #337 (line in Coconut source)
    "AlignTop",  #338 (line in Coconut source)
    "AlignMiddle",  #339 (line in Coconut source)
    "AlignBottom"]  #340 (line in Coconut source)
