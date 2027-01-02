#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc00515e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Granite/Internal/Terminal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Granite.Internal.Terminal: the quick charts that are drawn in a terminal's
characters, without a `Chart`.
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



from itertools import accumulate  #6 (line in Coconut source)
import math  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Granite.Color import Blue  #11 (line in Coconut source)
from prelude.Granite.Color import BrightBlack  #11 (line in Coconut source)
from prelude.Granite.Color import BrightBlue  #11 (line in Coconut source)
from prelude.Granite.Color import BrightCyan  #11 (line in Coconut source)
from prelude.Granite.Color import BrightGreen  #11 (line in Coconut source)
from prelude.Granite.Color import BrightMagenta  #11 (line in Coconut source)
from prelude.Granite.Color import BrightRed  #11 (line in Coconut source)
from prelude.Granite.Color import BrightWhite  #11 (line in Coconut source)
from prelude.Granite.Color import BrightYellow  #11 (line in Coconut source)
from prelude.Granite.Color import Color  #11 (line in Coconut source)
from prelude.Granite.Color import Cyan  #11 (line in Coconut source)
from prelude.Granite.Color import Green  #11 (line in Coconut source)
from prelude.Granite.Color import Magenta  #11 (line in Coconut source)
from prelude.Granite.Color import Red  #11 (line in Coconut source)
from prelude.Granite.Color import Yellow  #11 (line in Coconut source)
from prelude.Granite.Color import paint  #11 (line in Coconut source)
from prelude.Granite.Color import pieColors  #11 (line in Coconut source)
from prelude.Granite.Format import fixed  #30 (line in Coconut source)
from prelude.Granite.Internal.Gauss import Standard  #31 (line in Coconut source)
from prelude.Granite.Internal.Gauss import sigmas  #31 (line in Coconut source)
from prelude.Granite.Internal.Gauss import standard  #31 (line in Coconut source)
from prelude.Granite.Internal.Gauss import wrapped  #31 (line in Coconut source)
from prelude.Granite.Internal.Types import AxisEnv  #32 (line in Coconut source)
from prelude.Granite.Internal.Types import Bins  #32 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendBottom  #32 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendNone  #32 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendPos  #32 (line in Coconut source)
from prelude.Granite.Internal.Types import LegendRight  #32 (line in Coconut source)
from prelude.Granite.Internal.Types import Plot  #32 (line in Coconut source)
from prelude.Granite.Internal.Types import boundsXY  #32 (line in Coconut source)
from prelude.Granite.Internal.Types import defPlot  #32 (line in Coconut source)
from prelude.Granite.Internal.Util import angleWithin  #43 (line in Coconut source)
from prelude.Granite.Internal.Util import clamp  #43 (line in Coconut source)
from prelude.Granite.Internal.Util import ellipsisize  #43 (line in Coconut source)
from prelude.Granite.Internal.Util import eps  #43 (line in Coconut source)
from prelude.Granite.Internal.Util import justifyRight  #43 (line in Coconut source)
from prelude.Granite.Internal.Util import maximum_  #43 (line in Coconut source)
from prelude.Granite.Internal.Util import minimum_  #43 (line in Coconut source)
from prelude.Granite.Internal.Util import mod_  #43 (line in Coconut source)
from prelude.Granite.Internal.Util import normalize  #43 (line in Coconut source)
from prelude.Granite.Internal.Util import quartiles  #43 (line in Coconut source)
from prelude.Granite.Internal.Util import ticks1D  #43 (line in Coconut source)
from prelude.Granite.Internal.Util import wcswidth  #43 (line in Coconut source)
from prelude.Granite.Render.Terminal import Canvas  #57 (line in Coconut source)
from prelude.Granite.Render.Terminal import Cell  #57 (line in Coconut source)
from prelude.Granite.Render.Terminal import Dot  #57 (line in Coconut source)
from prelude.Granite.Render.Terminal import canvasRows  #57 (line in Coconut source)
from prelude.Granite.Render.Terminal import line  #57 (line in Coconut source)
from prelude.Granite.Render.Terminal import newCanvas  #57 (line in Coconut source)
from prelude.Granite.Render.Terminal import renderCells  #57 (line in Coconut source)
from prelude.Granite.Render.Terminal import withDots  #57 (line in Coconut source)


class _coconut_union_Pat(_coconut.union_base):  #69 (line in Coconut source)
    """Which dots show a series."""  #70 (line in Coconut source)

    __slots__ = ()  #69 (line in Coconut source)
    if TYPE_CHECKING:  #69 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Solid], _coconut.typing.Type[Checker], _coconut.typing.Type[DiagA], _coconut.typing.Type[DiagB], _coconut.typing.Type[Sparse]], ...]]'  #69 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Pat]]'  #69 (line in Coconut source)
    else:  #69 (line in Coconut source)
        _coconut_union_variants = ('Solid', 'Checker', 'DiagA', 'DiagB', 'Sparse')  #69 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Pat = _coconut.class_named(_coconut_py_str('Pat'))(_coconut_union_Pat)  #69 (line in Coconut source)
class Solid(_coconut_union_Pat, _coconut.collections.namedtuple("Solid", ()), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

class Checker(_coconut_union_Pat, _coconut.collections.namedtuple("Checker", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

class DiagA(_coconut_union_Pat, _coconut.collections.namedtuple("DiagA", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

class DiagB(_coconut_union_Pat, _coconut.collections.namedtuple("DiagB", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)

class Sparse(_coconut_union_Pat, _coconut.collections.namedtuple("Sparse", ()), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ()  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)



if TYPE_CHECKING:  #69 (line in Coconut source)
    Pat: _coconut.typing.TypeAlias = Solid | Checker | DiagA | DiagB | Sparse  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    _coconut_union_Pat.__union_variants__ = (Solid, Checker, DiagA, DiagB, Sparse)  #69 (line in Coconut source)
    _coconut_union_Pat.__union__ = _coconut_union_Pat  #69 (line in Coconut source)
    Pat = _coconut_union_Pat  #69 (line in Coconut source)

if TYPE_CHECKING:  #79 (line in Coconut source)
    def ink(pat: Pat, x: int, y: int) -> bool:  #79 (line in Coconut source)
        """
    ink :: Pat -> Int -> Int -> Bool
    """  #79 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #79 (line in Coconut source)
            if _coconut.isinstance(pat, Solid) or _coconut.isinstance(pat, Checker) or _coconut.isinstance(pat, DiagA) or _coconut.isinstance(pat, DiagB) or _coconut.isinstance(pat, Sparse):  #79 (line in Coconut source)
                pass  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(pat)  #79 (line in Coconut source)
        if _coconut.isinstance(pat, Solid):  #84 (line in Coconut source)
            return True  #84 (line in Coconut source)
        if _coconut.isinstance(pat, Checker):  #85 (line in Coconut source)
            return (x + y) % 2 == 0  #85 (line in Coconut source)
        if _coconut.isinstance(pat, DiagA):  #86 (line in Coconut source)
            return (x + y) % 3 != 1  #86 (line in Coconut source)
        if _coconut.isinstance(pat, DiagB):  #87 (line in Coconut source)
            return (x - y) % 3 != 1  #87 (line in Coconut source)
        if _coconut.isinstance(pat, Sparse):  #88 (line in Coconut source)
            return x % 2 == 0 and y % 3 == 0  #88 (line in Coconut source)


        raise _coconut.NotImplementedError  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    @_coconut_match_params('1 pat, x, y', {"pat": 'Pat', "x": 'int', "y": 'int', "return": 'bool'})  #79 (line in Coconut source)
    def ink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """
    ink :: Pat -> Int -> Int -> Bool
    """  #79 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #79 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 3:  #84 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Solid):  #84 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Solid and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Solid, 'Solid', 0)  #84 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)

                return True  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #85 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Checker):  #85 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Checker and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Checker, 'Checker', 0)  #85 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #85 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_4  #85 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
                y = _coconut_match_set_name_y  #85 (line in Coconut source)

                return (x + y) % 2 == 0  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, DiagA):  #86 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is DiagA and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, DiagA, 'DiagA', 0)  #86 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_7  #86 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_8  #86 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                x = _coconut_match_set_name_x  #86 (line in Coconut source)
                y = _coconut_match_set_name_y  #86 (line in Coconut source)

                return (x + y) % 3 != 1  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, DiagB):  #87 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is DiagB and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, DiagB, 'DiagB', 0)  #87 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #87 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_12  #87 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)
                y = _coconut_match_set_name_y  #87 (line in Coconut source)

                return (x - y) % 3 != 1  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #88 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Sparse):  #88 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Sparse and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, Sparse, 'Sparse', 0)  #88 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #88 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_16  #88 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                y = _coconut_match_set_name_y  #88 (line in Coconut source)

                return x % 2 == 0 and y % 3 == 0  #88 (line in Coconut source)



        if _coconut_match_check_0 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def ink', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




_PATTERNS: _coconut.typing.Sequence[Pat] = (Solid(), Checker(), DiagA(), DiagB(), Sparse())  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)

# What's around a chart


def _lines(rows: _coconut.typing.Iterable[str]) -> str:  #96 (line in Coconut source)
    return "".join([row + "\n" for row in rows])  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines)  #96 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _framed(plot: Plot, rows: _coconut.typing.Sequence[str], x_line: str, legend: str) -> str:  #99 (line in Coconut source)
    """A chart with its title, its axes, and its legend."""  #100 (line in Coconut source)
    return _coconut_tail_call_of(_lines)(  #101 (line in Coconut source)
        (part  #102 (line in Coconut source)
        for part in (  #103 (line in Coconut source)
            plot.plotTitle,  #104 (line in Coconut source)
            _lines([*rows, _bottom(plot, _width(plot, rows)), x_line]),  #105 (line in Coconut source)
            legend)  #106 (line in Coconut source)
        if part))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_framed)  #99 (line in Coconut source)


def _width(plot: Plot, rows: _coconut.typing.Sequence[str]) -> int:  #112 (line in Coconut source)
    """How wide a chart's rows are, without what's to the left of them."""  #113 (line in Coconut source)
    return wcswidth(rows[0]) - plot.leftMargin - 1 if rows else 0  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #112 (line in Coconut source)


def _bottom(plot: Plot, width: int) -> str:  #117 (line in Coconut source)
    return " " * plot.leftMargin + "└" + "─" * width  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bottom)  #117 (line in Coconut source)


def _beside(labels: _coconut.typing.Sequence[str], rows: _coconut.typing.Iterable[str]) -> T.List[str]:  #120 (line in Coconut source)
    return [f"{label}│{row}" for label, row in zip(labels, rows)]  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beside)  #120 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _y_labels(plot: Plot, height: int, low: float, high: float) -> T.List[str]:  #124 (line in Coconut source)
    return _coconut_tail_call_of(_at_rows)(  #125 (line in Coconut source)
        plot,  #126 (line in Coconut source)
        height, [(  #127 (line in Coconut source)
                row,  #130 (line in Coconut source)
                plot.yFormatter(  #131 (line in Coconut source)
                    AxisEnv((low, high), i, plot.yNumTicks), max(1, plot.leftMargin), v))  #132 (line in Coconut source)
            for i, (row, v) in enumerate(  #135 (line in Coconut source)
                ticks1D(height, plot.yNumTicks, (low, high), True))])  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_y_labels)  #124 (line in Coconut source)


def _at_rows(plot: Plot, height: int, labels: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, str])]) -> T.List[str]:  #142 (line in Coconut source)
    """Labels to the left of a chart."""  #143 (line in Coconut source)
    _coconut_where_left_0 = plot.leftMargin  #145 (line in Coconut source)
    _coconut_where_texts_0 = {  #146 (line in Coconut source)
        row: ellipsisize(_coconut_where_left_0, justifyRight(_coconut_where_left_0, text)) for row, text in labels}  #147 (line in Coconut source)


    return [_coconut_where_texts_0.get(row, " " * _coconut_where_left_0) for row in range(height)]  #144 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_rows)  #142 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _x_numbers(plot: Plot, width: int, low: float, high: float) -> str:  #151 (line in Coconut source)
    """The labels of an axis of numbers."""  #152 (line in Coconut source)
    _coconut_where_ticks_0 = ticks1D(width, plot.xNumTicks, (low, high), False)  #163 (line in Coconut source)
    _coconut_where_room_0 = max(1, width // max(1, len(_coconut_where_ticks_0)))  #164 (line in Coconut source)


    return _coconut_tail_call_of(_placed)(  #153 (line in Coconut source)
        plot.leftMargin + 1 + width, [(  #154 (line in Coconut source)
                plot.leftMargin + 1 + x,  #157 (line in Coconut source)
                plot.xFormatter(AxisEnv((low, high), i, plot.xNumTicks), _coconut_where_room_0, v))  #158 (line in Coconut source)
            for i, (x, v) in enumerate(_coconut_where_ticks_0)])  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_x_numbers)  #151 (line in Coconut source)


def _placed(width: int, labels: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, str])]) -> str:  #167 (line in Coconut source)
    """A line with labels from some places on, over whatever's there."""  #168 (line in Coconut source)
    return reduce(_put, labels, " " * width)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_placed)  #167 (line in Coconut source)


def _put(text: str, label: (_coconut.typing.Tuple[int, str])) -> str:  #172 (line in Coconut source)
    _coconut_where_start_0, _coconut_where_name_0 = label  #174 (line in Coconut source)


    return text[:max(0, _coconut_where_start_0)] + _coconut_where_name_0 + text[max(0, _coconut_where_start_0 + wcswidth(_coconut_where_name_0)):]  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #172 (line in Coconut source)


def _x_names(plot: Plot, width: int, names: _coconut.typing.Sequence[str], slot: int) -> str:  #177 (line in Coconut source)
    """The labels of an axis of categories, each in the middle of its room."""  #178 (line in Coconut source)
    return " " * (plot.leftMargin + 1) + "".join(  #179 (line in Coconut source)
        [(" " * max(0, (slot - wcswidth(name)) // 2) + name + " " * slot)[:slot]  #180 (line in Coconut source)
        for name in names])  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_x_names)  #177 (line in Coconut source)


def _some_names(names: _coconut.typing.Sequence[str], n: int) -> _coconut.typing.Sequence[str]:  #185 (line in Coconut source)
    """Each of some names in one of so many slots, if there's any room for it."""  #186 (line in Coconut source)
    _coconut_where_last_0 = max(1, len(names) - 1)  #192 (line in Coconut source)
    _coconut_where_slots_0 = {i * (n - 1) // _coconut_where_last_0: names[i] for i in reversed(range(len(names) - 1))}  #193 (line in Coconut source)


    return (  #187 (line in Coconut source)
        ["",] * n  #188 (line in Coconut source)
        if len(names) <= 1  #189 (line in Coconut source)
        else [*(_coconut_where_slots_0.get(i, "") for i in range(n - 1)), names[-1]])  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some_names)  #185 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def _legend(place: LegendPos, width: int, entries: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Pat, Color])]) -> str:  #196 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #196 (line in Coconut source)
            if _coconut.isinstance(place, _coconut.unhandled_data_type(LegendNone, 0)[0] or LegendNone) or _coconut.isinstance(place, _coconut.unhandled_data_type(LegendRight, 0)[0] or LegendRight) or _coconut.isinstance(place, _coconut.unhandled_data_type(LegendBottom, 0)[0] or LegendBottom):  #196 (line in Coconut source)
                pass  #196 (line in Coconut source)
            else:  #196 (line in Coconut source)
                _coconut.match_must_be_total(place)  #196 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, LegendNone, 'LegendNone', 0)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, LegendRight, 'LegendRight', 0)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, LegendBottom, 'LegendBottom', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(LegendNone, _coconut.typing.cast(LegendNone, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #198 (line in Coconut source)
        if _coconut.is_instance(place, _coconut_case_instance_0):  #198 (line in Coconut source)
            return ""  #198 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(LegendRight, _coconut.typing.cast(LegendRight, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #199 (line in Coconut source)
        if _coconut.is_instance(place, _coconut_case_instance_1):  #199 (line in Coconut source)
            return _lines((f"{_sample(pat, color)} {name}" for name, pat, color in entries))  #200 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(LegendBottom, _coconut.typing.cast(LegendBottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #201 (line in Coconut source)
        if _coconut.is_instance(place, _coconut_case_instance_2):  #201 (line in Coconut source)
            _coconut_where_text_0 = "   ".join(  #203 (line in Coconut source)
                [f"{_sample(pat, color)} {name}" for name, pat, color in entries])  #204 (line in Coconut source)


            return " " * ((width - wcswidth(_coconut_where_text_0)) // 2) + _coconut_where_text_0  #202 (line in Coconut source)

        raise _coconut.NotImplementedError  #196 (line in Coconut source)
else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('1 place, width, entries', {"place": 'LegendPos', "width": 'int', "entries": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Pat, Color])]', "return": 'str'})  #196 (line in Coconut source)
    def _legend(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #196 (line in Coconut source)
        if not _coconut_match_check_1:  #198 (line in Coconut source)
            if _coconut_match_args_len == 3:  #198 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, LegendNone if TYPE_CHECKING or _coconut_type(LegendNone) is _coconut_type else _coconut_checkable(LegendNone)):  #198 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, LegendNone, 'LegendNone', 0)  # type: _coconut_matched_fields  #198 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_1 = True  #198 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #198 (line in Coconut source)
                        _coconut_match_check_1 = None  #198 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, LegendNone, 'LegendNone', 0, ())  #198 (line in Coconut source)
            if _coconut_match_check_1:  #198 (line in Coconut source)

                return ""  #198 (line in Coconut source)

        if not _coconut_match_check_1:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("entries" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("entries")  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, LegendRight if TYPE_CHECKING or _coconut_type(LegendRight) is _coconut_type else _coconut_checkable(LegendRight)):  #199 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, LegendRight, 'LegendRight', 0)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    _coconut_match_set_name_entries = _coconut_match_temp_21  #199 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_1 = True  #199 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #199 (line in Coconut source)
                        _coconut_match_check_1 = None  #199 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, LegendRight, 'LegendRight', 0, ())  #199 (line in Coconut source)
            if _coconut_match_check_1:  #199 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #199 (line in Coconut source)

                return _coconut_tail_call_of(_lines)((f"{_sample(pat, color)} {name}" for name, pat, color in entries))  #200 (line in Coconut source)

        if not _coconut_match_check_1:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("width" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("entries" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #201 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("width")  #201 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("entries")  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, LegendBottom if TYPE_CHECKING or _coconut_type(LegendBottom) is _coconut_type else _coconut_checkable(LegendBottom)):  #201 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_23, LegendBottom, 'LegendBottom', 0)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    _coconut_match_set_name_width = _coconut_match_temp_24  #201 (line in Coconut source)
                    _coconut_match_set_name_entries = _coconut_match_temp_25  #201 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_1 = True  #201 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #201 (line in Coconut source)
                        _coconut_match_check_1 = None  #201 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, LegendBottom, 'LegendBottom', 0, ())  #201 (line in Coconut source)
            if _coconut_match_check_1:  #201 (line in Coconut source)
                width = _coconut_match_set_name_width  #201 (line in Coconut source)
                entries = _coconut_match_set_name_entries  #201 (line in Coconut source)

                _coconut_where_text_0 = "   ".join(  #203 (line in Coconut source)
                    [f"{_sample(pat, color)} {name}" for name, pat, color in entries])  #204 (line in Coconut source)


                return " " * ((width - wcswidth(_coconut_where_text_0)) // 2) + _coconut_where_text_0  #202 (line in Coconut source)


        if not _coconut_match_check_1:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _legend', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #196 (line in Coconut source)




def _sample(pat: Pat, color: Color) -> str:  #208 (line in Coconut source)
    """
    sample :: Pat -> Color -> Text
    """  #211 (line in Coconut source)
    return canvasRows(  #212 (line in Coconut source)
        withDots(  #213 (line in Coconut source)
            newCanvas(1, 1),  #214 (line in Coconut source)
            [(x, y, Just(color)) for y in range(4) for x in range(2) if ink(pat, x, y)])  #215 (line in Coconut source)
        )[0]  #217 (line in Coconut source)


# Points and lines


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sample)  #208 (line in Coconut source)


def _scaled(plot: Plot, points: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]) -> (_coconut.typing.Callable[[(_coconut.typing.Tuple[float, float])], (_coconut.typing.Tuple[int, int])]):  #223 (line in Coconut source)
    """Where a point is on a canvas."""  #224 (line in Coconut source)
    _coconut_where_xmin_0, _coconut_where_xmax_0, _coconut_where_ymin_0, _coconut_where_ymax_0 = boundsXY(plot, points)  #226 (line in Coconut source)
    _coconut_where_w_0 = plot.widthChars * 2 - 1  #227 (line in Coconut source)
    _coconut_where_h_0 = plot.heightChars * 4 - 1  #228 (line in Coconut source)

    def _coconut_where_place_0(point: (_coconut.typing.Tuple[float, float])) -> (_coconut.typing.Tuple[int, int]):  #230 (line in Coconut source)
        return (clamp(0, _coconut_where_w_0, round((point[0] - _coconut_where_xmin_0) / (_coconut_where_xmax_0 - _coconut_where_xmin_0 + eps) * _coconut_where_w_0)),  #231 (line in Coconut source)
            clamp(0, _coconut_where_h_0, round((_coconut_where_ymax_0 - point[1]) / (_coconut_where_ymax_0 - _coconut_where_ymin_0 + eps) * _coconut_where_h_0)))  #232 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_place_0, None, lambda: {"_coconut": lambda: _coconut, "float": lambda: float, "int": lambda: int})  #230 (line in Coconut source)


    return _coconut_where_place_0  #225 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scaled)  #223 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _on_axes(  #236 (line in Coconut source)
    plot: Plot,  #237 (line in Coconut source)
    dots: _coconut.typing.Iterable[Dot],  #238 (line in Coconut source)
    bounds: (_coconut.typing.Tuple[float, float, float, float]),  #239 (line in Coconut source)
    legend: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Pat, Color])]  #240 (line in Coconut source)
    ) -> str:  #241 (line in Coconut source)
    """A canvas with axes of numbers."""  #242 (line in Coconut source)
    return _coconut_tail_call_of(_framed)(  #243 (line in Coconut source)
        plot,  #244 (line in Coconut source)
        _beside(  #245 (line in Coconut source)
            _y_labels(plot, plot.heightChars, bounds[2], bounds[3]),  #246 (line in Coconut source)
            canvasRows(withDots(newCanvas(plot.widthChars, plot.heightChars), dots))),  #247 (line in Coconut source)
        _x_numbers(plot, plot.widthChars, bounds[0], bounds[1]),  #249 (line in Coconut source)
        _legend(plot.legendPos, plot.leftMargin + plot.widthChars, legend))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_axes)  #236 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def scatter(sers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]])], plot: Plot=defPlot) -> str:  #254 (line in Coconut source)
    """
    scatter :: [(Text, [(Double, Double)])] -> Plot -> Text
    """  #257 (line in Coconut source)
    _coconut_where_everything_0 = [p for _, points in sers for p in points]  #269 (line in Coconut source)
    _coconut_where_place_1 = _scaled(plot, _coconut_where_everything_0)  #270 (line in Coconut source)
    _coconut_where_styled_0 = [  #271 (line in Coconut source)
        (name, points, pat, color)  #272 (line in Coconut source)
        for (name, points), pat, color in zip(  #273 (line in Coconut source)
            sers, cycle(_PATTERNS), cycle(plot.colorPalette))]  #274 (line in Coconut source)


    return _coconut_tail_call_of(_on_axes)(  #258 (line in Coconut source)
        plot, [  #259 (line in Coconut source)
            (x, y, Just(color))  #261 (line in Coconut source)
            for _, points, pat, color in  #262 (line in Coconut source)
            _coconut_where_styled_0 for x, y in map(_coconut_where_place_1, points)  #263 (line in Coconut source)
            if ink(pat, x, y)],  #264 (line in Coconut source)
        boundsXY(plot, _coconut_where_everything_0),  #266 (line in Coconut source)
        [(name, pat, color) for name, _, pat, color in _coconut_where_styled_0])  #267 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(scatter)  #254 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def lineGraph(sers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, float])]])], plot: Plot=defPlot) -> str:  #279 (line in Coconut source)
    """
    lineGraph :: [(Text, [(Double, Double)])] -> Plot -> Text
    """  #282 (line in Coconut source)
    _coconut_where_everything_1 = [p for _, points in sers for p in points]  #295 (line in Coconut source)
    _coconut_where_place_2 = _scaled(plot, _coconut_where_everything_1)  #296 (line in Coconut source)
    _coconut_where_styled_1 = list(zip(sers, cycle(plot.colorPalette)))  #297 (line in Coconut source)


    return _coconut_tail_call_of(_on_axes)(  #283 (line in Coconut source)
        plot, [  #284 (line in Coconut source)
            (x, y, Just(color))  #286 (line in Coconut source)
            for (_, points), color in  #287 (line in Coconut source)
            _coconut_where_styled_1 for places in [[_coconut_where_place_2(p) for p in sorted(points, key=_coconut.operator.itemgetter((0)))],]  #288 (line in Coconut source)
            for start, end in zip(places, places[1:])  #289 (line in Coconut source)
            for x, y in line(start, end)],  #290 (line in Coconut source)
        boundsXY(plot, _coconut_where_everything_1),  #292 (line in Coconut source)
        [(name, Solid(), color) for (name, _), color in _coconut_where_styled_1])  #293 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineGraph)  #279 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def pie(parts: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])], plot: Plot=defPlot) -> str:  #300 (line in Coconut source)
    """
    pie :: [(Text, Double)] -> Plot -> Text
    """  #303 (line in Coconut source)
    _coconut_where_cx_0 = plot.widthChars  #317 (line in Coconut source)
    _coconut_where_cy_0 = plot.heightChars * 2  #318 (line in Coconut source)
    _coconut_where_r_0 = min(_coconut_where_cx_0 - 2, _coconut_where_cy_0 - 2)  #319 (line in Coconut source)
    _coconut_where_sizes_0 = normalize(parts)  #320 (line in Coconut source)
    _coconut_where_named_0 = list(zip([name for name, _ in _coconut_where_sizes_0], cycle(pieColors)))  #321 (line in Coconut source)
    _coconut_where_angles_0 = list(accumulate([0.0, *(part * 2 * math.pi for _, part in _coconut_where_sizes_0)]))  #322 (line in Coconut source)


    # Bars


    return _coconut_tail_call_of(_on_axes)(  #304 (line in Coconut source)
        plot, [  #305 (line in Coconut source)
            (x, y, Just(color))  #307 (line in Coconut source)
            for (_, color), start, end in zip(_coconut_where_named_0, _coconut_where_angles_0, _coconut_where_angles_0[1:])  #308 (line in Coconut source)
            for y in range(_coconut_where_cy_0 - _coconut_where_r_0, _coconut_where_cy_0 + _coconut_where_r_0 + 1)  #309 (line in Coconut source)
            for x in range(_coconut_where_cx_0 - _coconut_where_r_0, _coconut_where_cx_0 + _coconut_where_r_0 + 1)  #310 (line in Coconut source)
            if (x - _coconut_where_cx_0)**2 + (y - _coconut_where_cy_0)**2 <=  #311 (line in Coconut source)
            _coconut_where_r_0 * _coconut_where_r_0 and angleWithin(mod_(math.atan2(_coconut_where_cy_0 - y, x - _coconut_where_cx_0), 2 * math.pi), start, end)],  #312 (line in Coconut source)
        (0, 1, 0, 1),  #314 (line in Coconut source)
        [(name, Solid(), color) for name, color in _coconut_where_named_0])  #315 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pie)  #300 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def _on_grid(  #328 (line in Coconut source)
    plot: Plot,  #329 (line in Coconut source)
    columns: _coconut.typing.Sequence[_coconut.typing.Sequence[Cell]],  #330 (line in Coconut source)
    high: float,  #331 (line in Coconut source)
    x_line: _coconut.typing.Callable[[int], str],  #332 (line in Coconut source)
    legend: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Pat, Color])]  #333 (line in Coconut source)
    ) -> str:  #334 (line in Coconut source)
    """Columns of characters with an axis to the left that starts at 0."""  #335 (line in Coconut source)
    return _coconut_tail_call_of(_framed)(  #336 (line in Coconut source)
        plot,  #337 (line in Coconut source)
        _beside(  #338 (line in Coconut source)
            _y_labels(plot, plot.heightChars, 0, high), [  #339 (line in Coconut source)
                renderCells([column[row] for column in columns])  #341 (line in Coconut source)
                for row in range(plot.heightChars)]),  #342 (line in Coconut source)
        x_line(len(columns)),  #345 (line in Coconut source)
        _legend(plot.legendPos, plot.leftMargin + 1 + len(columns), legend))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_grid)  #328 (line in Coconut source)


def _bar(height: int, part: float) -> str:  #350 (line in Coconut source)
    """
    colGlyphs :: Int -> Double -> String
    -- a column of a bar, from the top, in eighths of a character
    """  #354 (line in Coconut source)
    _coconut_where_ticks_1 = clamp(0, height * 8, round(part * height * 8))  #356 (line in Coconut source)
    _coconut_where_blocks_0 = " ▁▂▃▄▅▆▇"[_coconut_where_ticks_1 % 8].strip() + "█" * (_coconut_where_ticks_1 // 8)  #357 (line in Coconut source)


    return " " * (height - len(_coconut_where_blocks_0)) + _coconut_where_blocks_0  #355 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bar)  #350 (line in Coconut source)


def _shared(width: int, n: int) -> T.List[int]:  #360 (line in Coconut source)
    """A width in so many parts, as even as possible."""  #361 (line in Coconut source)
    return [width // n + (1 if i < width % n else 0) for i in range(n)] if n else []  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shared)  #360 (line in Coconut source)


def _in_slots(plot: Plot, names: _coconut.typing.Sequence[str], widths: _coconut.typing.Sequence[int]) -> (_coconut.typing.Callable[[int], str]):  #365 (line in Coconut source)
    """The names of bars, below them."""  #366 (line in Coconut source)
    @_coconut_tco  #367 (line in Coconut source)
    def _coconut_where_below_0(width: int) -> str:  #367 (line in Coconut source)
        _coconut_where_slot_0 = (  #380 (line in Coconut source)
            widths[0] + 1 if widths else max(1, width // max(1, plot.xNumTicks)))  #381 (line in Coconut source)


        if any(names):  #377 (line in Coconut source)
            return _coconut_tail_call_of(_x_names)(  #369 (line in Coconut source)
                    plot,  #370 (line in Coconut source)
                    width,  #371 (line in Coconut source)
                    _some_names(  #372 (line in Coconut source)
                        names, len(ticks1D(width, width // _coconut_where_slot_0, (0, 1), False)) + 1)  #373 (line in Coconut source)
                    , _coconut_where_slot_0)  #374 (line in Coconut source)
        return _coconut_tail_call_of(_x_numbers)(plot, width, 0, max(1, len(widths)))  #378 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_below_0, None, lambda: {"int": lambda: int, "str": lambda: str})  #368 (line in Coconut source)


    return _coconut_where_below_0  #367 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_slots)  #365 (line in Coconut source)


def _with_gaps(groups: _coconut.typing.Sequence[T.List[_coconut.typing.Sequence[Cell]]], height: int) -> T.List[_coconut.typing.Sequence[Cell]]:  #385 (line in Coconut source)
    """Bars with an empty column between them."""  #386 (line in Coconut source)
    return [  #387 (line in Coconut source)
        column  #388 (line in Coconut source)
        for i, group in enumerate(groups)  #389 (line in Coconut source)
        for column in ([[(" ", nothing),] * height,] if i else []) + group]  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_gaps)  #385 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def bars(kvs: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])], plot: Plot=defPlot) -> str:  #394 (line in Coconut source)
    """
    bars :: [(Text, Double)] -> Plot -> Text
    """  #397 (line in Coconut source)
    _coconut_where_high_0 = maximum_([abs(v) for _, v in kvs])  #413 (line in Coconut source)
    _coconut_where_styled_2 = list(zip(kvs, cycle(plot.colorPalette)))  #414 (line in Coconut source)
    _coconut_where_widths_0 = _shared(plot.widthChars, min(plot.widthChars, len(kvs)))  #415 (line in Coconut source)


    return _coconut_tail_call_of(_on_grid)(  #398 (line in Coconut source)
        plot,  #399 (line in Coconut source)
        _with_gaps([[  #400 (line in Coconut source)
                    [(ch, Just(color)) for ch in _bar(plot.heightChars, abs(v) / _coconut_where_high_0)],  #403 (line in Coconut source)
                ] * width  #404 (line in Coconut source)
                for ((_, v), color), width in zip(_coconut_where_styled_2, _coconut_where_widths_0)],  #405 (line in Coconut source)
            plot.heightChars),  #407 (line in Coconut source)
        _coconut_where_high_0,  #409 (line in Coconut source)
        _in_slots(plot, [name for name, _ in kvs], _coconut_where_widths_0),  #410 (line in Coconut source)
        [(name, Checker(), color) for (name, _), color in _coconut_where_styled_2])  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bars)  #394 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def stackedBars(categories: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])]])], plot: Plot=defPlot) -> str:  #418 (line in Coconut source)
    """
    stackedBars :: [(Text, [(Text, Double)])] -> Plot -> Text
    """  #421 (line in Coconut source)
    _coconut_where_high_1 = max([1e-12, *(sum((v for _, v in parts)) for _, parts in categories)])  #442 (line in Coconut source)
    _coconut_where_colors_0 = dict(  #443 (line in Coconut source)
        zip(  #444 (line in Coconut source)
            [name for _, parts in categories[:1] for name, _ in parts],  #445 (line in Coconut source)
            cycle(plot.colorPalette)))  #446 (line in Coconut source)
    _coconut_where_widths_1 = _shared(plot.widthChars, len(categories))  #449 (line in Coconut source)


    return _coconut_tail_call_of(_on_grid)(  #422 (line in Coconut source)
        plot,  #423 (line in Coconut source)
        _with_gaps([[[  #424 (line in Coconut source)
                        _segment(segments, _coconut_where_high_1, 1 - y / plot.heightChars)  #428 (line in Coconut source)
                        for y in range(plot.heightChars)],]  #429 (line in Coconut source)
                * width  #432 (line in Coconut source)
                for (_, parts), width in zip(categories, _coconut_where_widths_1)  #433 (line in Coconut source)
                for segments in [_segments(parts, _coconut_where_colors_0),]],  #434 (line in Coconut source)
            plot.heightChars),  #436 (line in Coconut source)
        _coconut_where_high_1,  #438 (line in Coconut source)
        _in_slots(plot, [name for name, _ in categories], _coconut_where_widths_1),  #439 (line in Coconut source)
        [(name, Solid(), color) for name, color in _coconut_where_colors_0.items()])  #440 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(stackedBars)  #418 (line in Coconut source)


def _segments(  #452 (line in Coconut source)
    parts: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])],  #453 (line in Coconut source)
    colors: T.Mapping[str, Color]  #454 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[_coconut.typing.Optional[Color], float, float])]:  #455 (line in Coconut source)
    """Each part of a bar: its color, where it starts, and where it ends."""  #456 (line in Coconut source)
    _coconut_where_heights_0 = list(accumulate([0.0, *(v for _, v in parts)]))  #461 (line in Coconut source)


    return [  #457 (line in Coconut source)
        (colors.get(name), start, end)  #458 (line in Coconut source)
        for (name, _), start, end in zip(parts, _coconut_where_heights_0, _coconut_where_heights_0[1:])]  #459 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_segments)  #452 (line in Coconut source)


def _segment(segments: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut.typing.Optional[Color], float, float])], high: float, at: float) -> Cell:  #464 (line in Coconut source)
    """What's at a part of the height of a bar."""  #465 (line in Coconut source)
    return next((  #466 (line in Coconut source)
            ("█", nothing if color is None else Just(color))  #468 (line in Coconut source)
            for color, start, end in segments  #469 (line in Coconut source)
            if start / high < at <= end / high),  #470 (line in Coconut source)
        (" ", nothing))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_segment)  #464 (line in Coconut source)


def binCounts(bins: Bins, xs: _coconut.typing.Sequence[float]) -> T.List[int]:  #476 (line in Coconut source)
    """How many numbers are in each bin."""  #477 (line in Coconut source)
    _coconut_where_step_0 = (bins.hi - bins.lo) / bins.nBins  #479 (line in Coconut source)
    _coconut_where_counts_0 = collectby(  #480 (line in Coconut source)
        lambda x: clamp(0, bins.nBins - 1, math.floor((x - bins.lo) / _coconut_where_step_0)),  #481 (line in Coconut source)
        [x for x in xs if bins.lo <= x <= bins.hi],  #482 (line in Coconut source)
        reduce_func=(_coconut.operator.add),  #483 (line in Coconut source)
        value_func=const(1))  #484 (line in Coconut source)


    return [_coconut_where_counts_0.get(i, 0) for i in range(bins.nBins)]  #478 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(binCounts)  #476 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def histogram(bins: Bins, xs: _coconut.typing.Sequence[float], plot: Plot=defPlot) -> str:  #488 (line in Coconut source)
    """
    histogram :: Bins -> [Double] -> Plot -> Text
    """  #491 (line in Coconut source)
    _coconut_where_counts_1 = binCounts(bins, xs)  #502 (line in Coconut source)
    _coconut_where_most_0 = max(1, *_coconut_where_counts_1)  #503 (line in Coconut source)


    return _coconut_tail_call_of(_on_grid)(  #492 (line in Coconut source)
        plot, [  #493 (line in Coconut source)
            [(ch, Just(BrightCyan)) for ch in _bar(plot.heightChars, part)]  #495 (line in Coconut source)
            for part in _resampled(plot.widthChars, [c / _coconut_where_most_0 for c in _coconut_where_counts_1])],  #496 (line in Coconut source)
        _coconut_where_most_0, lambda width: _x_numbers(plot, width, bins.lo, bins.hi),  #499 (line in Coconut source)
        [("count", Solid(), BrightCyan),])  #500 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(histogram)  #488 (line in Coconut source)


def _resampled(width: int, xs: _coconut.typing.Sequence[float]) -> T.List[float]:  #506 (line in Coconut source)
    """
    resampleToWidth :: Int -> [Double] -> [Double]
    -- each more than once, or means of some
    """  #510 (line in Coconut source)
    _coconut_where_size_0 = -(-len(xs) // max(1, width))  #520 (line in Coconut source)


    # Heat maps and box plots

    return (  #511 (line in Coconut source)
        [x for x, size in zip(xs, _shared(width, len(xs))) for _i in range(size)]  #512 (line in Coconut source)
        if len(xs) <= width  #513 (line in Coconut source)
        else [  #514 (line in Coconut source)
            sum(group) / max(1, len(group))  #515 (line in Coconut source)
            for i in range(width)  #516 (line in Coconut source)
            for group in [xs[i * _coconut_where_size_0:(i + 1) * _coconut_where_size_0],]])  #517 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resampled)  #506 (line in Coconut source)


_HEAT = (  #525 (line in Coconut source)
    Blue,  #526 (line in Coconut source)
    BrightBlue,  #527 (line in Coconut source)
    Cyan,  #528 (line in Coconut source)
    BrightCyan,  #529 (line in Coconut source)
    Green,  #530 (line in Coconut source)
    BrightGreen,  #531 (line in Coconut source)
    Yellow,  #532 (line in Coconut source)
    BrightYellow,  #533 (line in Coconut source)
    Magenta,  #534 (line in Coconut source)
    BrightRed,  #535 (line in Coconut source)
    Red)  #536 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def heatmap(matrix: _coconut.typing.Sequence[_coconut.typing.Sequence[float]], plot: Plot=defPlot) -> str:  #540 (line in Coconut source)
    """
    heatmap :: [[Double]] -> Plot -> Text
    -- with the first row at the bottom
    """  #544 (line in Coconut source)
    _coconut_where_cells_0 = matrix if any(matrix) else [[0.0,],]  #570 (line in Coconut source)
    _coconut_where_rows_0, _coconut_where_columns_0 = len(_coconut_where_cells_0), len(_coconut_where_cells_0[0])  #571 (line in Coconut source)
    _coconut_where_width_0, _coconut_where_height_0 = plot.widthChars, plot.heightChars  #572 (line in Coconut source)
    _coconut_where_values_0 = [v for row in _coconut_where_cells_0 for v in row]  #573 (line in Coconut source)
    _coconut_where_low_0, _coconut_where_high_2 = min(_coconut_where_values_0), max(_coconut_where_values_0)  #574 (line in Coconut source)


    return _coconut_tail_call_of(_framed)(  #545 (line in Coconut source)
        plot,  #546 (line in Coconut source)
        _beside(  #547 (line in Coconut source)
            _at_rows(  #548 (line in Coconut source)
                plot,  #549 (line in Coconut source)
                _coconut_where_height_0, [  #550 (line in Coconut source)
                    (round(i * _coconut_where_height_0 / _coconut_where_rows_0 + _coconut_where_height_0 / _coconut_where_rows_0 / 2), str(_coconut_where_rows_0 - 1 - i))  #552 (line in Coconut source)
                    for i in range(_coconut_where_rows_0)]), [  #553 (line in Coconut source)
                renderCells([  #557 (line in Coconut source)
                        ("█", Just(_heat(_coconut_where_low_0, _coconut_where_high_2, row[j * _coconut_where_columns_0 // _coconut_where_width_0])))  #559 (line in Coconut source)
                        for j in range(_coconut_where_width_0)])  #560 (line in Coconut source)
                for i in range(_coconut_where_height_0)  #563 (line in Coconut source)
                for row in [_coconut_where_cells_0[(_coconut_where_height_0 - 1 - i) * _coconut_where_rows_0 // _coconut_where_height_0],]]),  #564 (line in Coconut source)
        _x_names(plot, _coconut_where_width_0, list(_coconut.map(str, range(_coconut_where_columns_0))), _coconut_where_width_0 // _coconut_where_columns_0),  #567 (line in Coconut source)
        f"{fixed(2, _coconut_where_low_0)} {''.join([paint(color, '█') for color in _HEAT])} {fixed(2, _coconut_where_high_2)}")  #568 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(heatmap)  #540 (line in Coconut source)


def _heat(low: float, high: float, v: float) -> Color:  #577 (line in Coconut source)
    return (Green  #578 (line in Coconut source)
        if high - low < eps  #579 (line in Coconut source)
        else _HEAT[math.floor((v - low) / (high - low) * (len(_HEAT) - 1))])  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_heat)  #577 (line in Coconut source)


def boxRange(datasets: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[float]])]) -> (_coconut.typing.Tuple[float, float]):  #584 (line in Coconut source)
    """What the axis of box plots shows: a tenth more than all of the data."""  #585 (line in Coconut source)
    _coconut_where_values_1 = [v for _, xs in datasets for v in xs]  #589 (line in Coconut source)
    _coconut_where_low_1, _coconut_where_high_3 = minimum_(_coconut_where_values_1), maximum_(_coconut_where_values_1)  #590 (line in Coconut source)


    return (  #586 (line in Coconut source)
        (_coconut_where_low_1 - abs(_coconut_where_low_1) * 0.1, _coconut_where_high_3 + abs(_coconut_where_high_3) * 0.1) if _coconut_where_values_1 else (0, 1))  #587 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxRange)  #584 (line in Coconut source)


@_coconut_tco  #593 (line in Coconut source)
def boxPlot(datasets: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[float]])], plot: Plot=defPlot) -> str:  #593 (line in Coconut source)
    """
    boxPlot :: [(Text, [Double])] -> Plot -> Text
    """  #596 (line in Coconut source)
    _coconut_where_height_1 = plot.heightChars  #624 (line in Coconut source)
    _coconut_where_low_2, _coconut_where_high_4 = boxRange(datasets)  #625 (line in Coconut source)
    _coconut_where_n_0 = len(datasets)  #626 (line in Coconut source)
    _coconut_where_width_1 = max(1, plot.widthChars // (_coconut_where_n_0 * 2)) if _coconut_where_n_0 else 1  #627 (line in Coconut source)
    _coconut_where_step_1 = _coconut_where_width_1 + ((plot.widthChars - _coconut_where_width_1 * _coconut_where_n_0) // (_coconut_where_n_0 - 1) if _coconut_where_n_0 > 1 else 0)  #628 (line in Coconut source)
    _coconut_where_row_of_0 = lambda v: clamp(  #629 (line in Coconut source)
        0, _coconut_where_height_1 - 1, round((_coconut_where_high_4 - v) / (_coconut_where_high_4 - _coconut_where_low_2 + eps) * (_coconut_where_height_1 - 1)))  #630 (line in Coconut source)
    _coconut_where_cells_1 = {  #632 (line in Coconut source)
        place: (ch, Just(color))  #633 (line in Coconut source)
        for i, ((_, xs), color) in enumerate(zip(datasets, cycle(pieColors)))  #634 (line in Coconut source)
        for place, ch in _box(i * _coconut_where_step_1, _coconut_where_width_1, *map(_coconut_where_row_of_0, quartiles(xs)))}  #635 (line in Coconut source)


    return _coconut_tail_call_of(_framed)(  #597 (line in Coconut source)
        plot,  #598 (line in Coconut source)
        _beside(  #599 (line in Coconut source)
            _y_labels(plot, _coconut_where_height_1, _coconut_where_low_2, _coconut_where_high_4), [  #600 (line in Coconut source)
                renderCells(  #602 (line in Coconut source)
                    [_coconut_where_cells_1.get((x, y), (" ", nothing)) for x in range(plot.widthChars)])  #603 (line in Coconut source)
                for y in range(_coconut_where_height_1)]),  #605 (line in Coconut source)
        _placed(  #608 (line in Coconut source)
            plot.leftMargin + 1 + plot.widthChars, [  #609 (line in Coconut source)
                (plot.leftMargin + 1 + i * _coconut_where_step_1 + _coconut_where_width_1 // 2 - wcswidth(name) // 2, name)  #611 (line in Coconut source)
                for i, (name, _) in enumerate(datasets)]),  #612 (line in Coconut source)
        _legend(  #615 (line in Coconut source)
            plot.legendPos,  #616 (line in Coconut source)
            plot.leftMargin + plot.widthChars, [  #617 (line in Coconut source)
                (name, Solid(), color)  #619 (line in Coconut source)
                for (name, _), color in zip(datasets, cycle(pieColors))]))  #620 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(boxPlot)  #593 (line in Coconut source)


def _box(  #639 (line in Coconut source)
    left: int,  #640 (line in Coconut source)
    width: int,  #641 (line in Coconut source)
    least: int,  #642 (line in Coconut source)
    first: int,  #643 (line in Coconut source)
    middle: int,  #644 (line in Coconut source)
    third: int,  #645 (line in Coconut source)
    most: int  #646 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), str])]:  #647 (line in Coconut source)
    """A box's characters, the later ones over those before them, from its rows (which count down)."""  #648 (line in Coconut source)
    _coconut_where_center_0 = left + width // 2  #664 (line in Coconut source)
    _coconut_where_across_0 = range(left, left + width)  #665 (line in Coconut source)


    # A population


    return [  #649 (line in Coconut source)
            *(((_coconut_where_center_0, y), "│")  #651 (line in Coconut source)
            for y in (*range(first, least + 1), *range(most, third + 1))),  #652 (line in Coconut source)
        *(((x, y), "─") for y in (first, third) for x in _coconut_where_across_0), *(  #654 (line in Coconut source)
            ((x, y), "│")  #656 (line in Coconut source)
            for x in (left, left + width - 1)  #657 (line in Coconut source)
            for y in range(third, first + 1)),  #658 (line in Coconut source)
        *(((x, middle), "═") for x in _coconut_where_across_0),  #660 (line in Coconut source)
        ((_coconut_where_center_0, least), "┴"),  #661 (line in Coconut source)
        ((_coconut_where_center_0, most), "┬")]  #662 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_box)  #639 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def gauss(population: _coconut.typing.Sequence[float], markers: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, float])], plot: Plot=defPlot) -> str:  #671 (line in Coconut source)
    """
    gauss :: [Double] -> [(Text, Double)] -> Plot -> Text
    -- the density of a population, and where some are in it, in standard deviations
    """  #675 (line in Coconut source)
    _coconut_where_found_0 = standard(population, markers)  #698 (line in Coconut source)
    _coconut_where_width_2 = plot.leftMargin + 1 + plot.widthChars  #699 (line in Coconut source)

    @_coconut_tco  #701 (line in Coconut source)
    def _coconut_where_dot_of_0(z: float) -> int:  #701 (line in Coconut source)
        _coconut_where_last_1 = plot.widthChars * 2 - 1  #705 (line in Coconut source)

        return _coconut_tail_call_of(clamp)(0,  #702 (line in Coconut source)
            _coconut_where_last_1, round((z - _coconut_where_found_0.low) / (_coconut_where_found_0.high - _coconut_where_found_0.low + eps) * _coconut_where_last_1))  #703 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_dot_of_0, None, lambda: {"float": lambda: float, "int": lambda: int})  #701 (line in Coconut source)


    def _coconut_where_char_of_0(z: float) -> int:  #707 (line in Coconut source)
        return plot.leftMargin + 1 + _coconut_where_dot_of_0(z) // 2  #707 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_char_of_0, None, lambda: {"float": lambda: float, "int": lambda: int})  #707 (line in Coconut source)


    return _coconut_tail_call_of(_lines)([  #676 (line in Coconut source)
            *([plot.plotTitle,] if plot.plotTitle else []),  #678 (line in Coconut source)
            *_annotations(plot, _coconut_where_found_0, _coconut_where_dot_of_0), *(  #679 (line in Coconut source)
                f"{' ' * plot.leftMargin}│{row}"  #681 (line in Coconut source)
                for row in canvasRows(_population(plot, _coconut_where_found_0, _coconut_where_dot_of_0))),  #682 (line in Coconut source)
            _bottom(plot, plot.widthChars),  #684 (line in Coconut source)
            _placed(  #685 (line in Coconut source)
                _coconut_where_width_2, [  #686 (line in Coconut source)
                    (max(0, _coconut_where_char_of_0(k) - len(f"{k}σ") // 2), f"{k}σ")  #688 (line in Coconut source)
                    for k in range(math.ceil(_coconut_where_found_0.low), math.floor(_coconut_where_found_0.high) + 1)  #689 (line in Coconut source)
                    if k != 0]),  #690 (line in Coconut source)
            _placed(_coconut_where_width_2, [(clamp(0, max(0, _coconut_where_width_2 - 7), _coconut_where_char_of_0(0) - 3), "average"),]),  #693 (line in Coconut source)
            f"{' ' * plot.leftMargin}μ={fixed(2, _coconut_where_found_0.mean)}   σ={fixed(2, _coconut_where_found_0.sigma)}"  #694 (line in Coconut source)
            + _highest(_coconut_where_found_0)])  #695 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(gauss)  #671 (line in Coconut source)


def _highest(found: Standard) -> str:  #710 (line in Coconut source)
    """The highest mark."""  #711 (line in Coconut source)
    return "".join(  #712 (line in Coconut source)
        ["   " + "".join([paint(BrightMagenta, ch) for ch in f"◆ {name} {sigmas(z)}"])  #713 (line in Coconut source)
        for name, z in sorted(found.marks, key=_coconut.operator.itemgetter((1)), reverse=True)[:1]])  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_highest)  #710 (line in Coconut source)


def _mark_color(found: Standard, z: float) -> Color:  #718 (line in Coconut source)
    return BrightMagenta if found.is_highest(z) else BrightCyan  #719 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mark_color)  #718 (line in Coconut source)


@_coconut_tco  #722 (line in Coconut source)
def _population(plot: Plot, found: Standard, dot_of: _coconut.typing.Callable[[float], int]) -> Canvas:  #722 (line in Coconut source)
    """The density, the mean, and the marks."""  #723 (line in Coconut source)
    _coconut_where_last_2 = plot.heightChars * 4 - 1  #756 (line in Coconut source)
    _coconut_where_wide_0 = plot.widthChars * 2  #757 (line in Coconut source)
    _coconut_where_densities_0 = [  #758 (line in Coconut source)
        found.density(  #759 (line in Coconut source)
            found.low + x / max(1, _coconut_where_wide_0 - 1) * (found.high - found.low + eps))  #760 (line in Coconut source)
        for x in range(_coconut_where_wide_0)]  #762 (line in Coconut source)
    _coconut_where_most_1 = max(_coconut_where_densities_0, default=1) + eps  #764 (line in Coconut source)


    return _coconut_tail_call_of(withDots)(  #724 (line in Coconut source)
        newCanvas(plot.widthChars, plot.heightChars), [*(  #725 (line in Coconut source)
                dot  #728 (line in Coconut source)
                for x, density in enumerate(_coconut_where_densities_0)  #729 (line in Coconut source)
                for top in [clamp(0, _coconut_where_last_2, round(_coconut_where_last_2 * (1 - density / _coconut_where_most_1 * 0.9))),]  #730 (line in Coconut source)
                for dot in (  #731 (line in Coconut source)
                    (x, top, Just(BrightWhite)), *(  #732 (line in Coconut source)
                        (x, y, Just(BrightBlack))  #734 (line in Coconut source)
                        for y in range(top + 1, _coconut_where_last_2 + 1)  #735 (line in Coconut source)
                        if _stippled(x, y)))),  #736 (line in Coconut source)
            *((dot_of(0), y, Just(BrightBlack)) for y in range(_coconut_where_last_2 + 1) if y % 4 < 2), *(  #740 (line in Coconut source)
                (x, y, Just(_mark_color(found, z)))  #742 (line in Coconut source)
                for _, z in found.marks  #743 (line in Coconut source)
                for x, y in [  #744 (line in Coconut source)
                    *((dot_of(z), y) for y in range(_coconut_where_last_2 + 1)), *(  #745 (line in Coconut source)
                        (dot_of(z) + i, _coconut_where_last_2 - j)  #747 (line in Coconut source)
                        for i in (-1, 0, 1)  #748 (line in Coconut source)
                        for j in (0, 1)  #749 (line in Coconut source)
                        if found.is_highest(z))])])  #750 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_population)  #722 (line in Coconut source)


def _stippled(x: int, y: int) -> bool:  #767 (line in Coconut source)
    """Whether there's a dot below the curve, at random but always the same."""  #768 (line in Coconut source)
    _coconut_where_a_0 = x * 374761393 + (y + 1) * 668265263  #770 (line in Coconut source)


    return abs(wrapped((_coconut_where_a_0 ^ _coconut_where_a_0 // 13) * 1274126177)) % 100 < 46  #769 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stippled)  #767 (line in Coconut source)


def _annotations(plot: Plot, found: Standard, dot_of: _coconut.typing.Callable[[float], int]) -> T.List[str]:  #773 (line in Coconut source)
    """The names of marks, on as many lines as they need."""  #774 (line in Coconut source)
    _coconut_where_width_3 = plot.leftMargin + 1 + plot.widthChars  #783 (line in Coconut source)
    _coconut_where_rows_1 = max(1, min(6, len(found.marks)))  #784 (line in Coconut source)

    def _coconut_where_put_0(placed: T.Any, mark: (_coconut.typing.Tuple[str, float])) -> T.Any:  #786 (line in Coconut source)
        _coconut_where_name_1, _coconut_where_z_0 = mark  #788 (line in Coconut source)
        _coconut_where_text_1 = f"{_coconut_where_name_1} {sigmas(_coconut_where_z_0)}"  #789 (line in Coconut source)
        _coconut_where_center_1 = plot.leftMargin + 1 + dot_of(_coconut_where_z_0) // 2  #790 (line in Coconut source)
        _coconut_where_start_1 = clamp(0, max(0, _coconut_where_width_3 - len(_coconut_where_text_1)), _coconut_where_center_1 - len(_coconut_where_text_1) // 2)  #791 (line in Coconut source)
        _coconut_where_row_0 = next((  #792 (line in Coconut source)
                r  #794 (line in Coconut source)
                for r in range(_coconut_where_rows_1)  #795 (line in Coconut source)
                if all(  #796 (line in Coconut source)
                    (_coconut_where_start_1 > s + len(t) or _coconut_where_start_1 + len(_coconut_where_text_1) < s  #797 (line in Coconut source)
                    for r2, s, t, _ in placed  #798 (line in Coconut source)
                    if r2 == r)))  #799 (line in Coconut source)
            , _coconut_where_rows_1 - 1)  #801 (line in Coconut source)

        return (*placed, (_coconut_where_row_0, _coconut_where_start_1, _coconut_where_text_1, _mark_color(found, _coconut_where_z_0)))  #787 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_put_0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "str": lambda: str, "float": lambda: float})  #786 (line in Coconut source)


    _coconut_where_cells_2 = {  #805 (line in Coconut source)
        (start + i, row): (ch, Just(color))  #806 (line in Coconut source)
        for row, start, text, color in reversed(  #807 (line in Coconut source)
            reduce(_coconut_where_put_0, sorted(found.marks, key=lambda mark: dot_of(mark[1])), ()))  #808 (line in Coconut source)
        for i, ch in enumerate(text)}  #810 (line in Coconut source)


    return ([  #775 (line in Coconut source)
            renderCells([_coconut_where_cells_2.get((x, row), (" ", nothing)) for x in range(_coconut_where_width_3)])  #777 (line in Coconut source)
            for row in range(_coconut_where_rows_1)]  #778 (line in Coconut source)
        if found.marks  #780 (line in Coconut source)
        else [])  #781 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_annotations)  #773 (line in Coconut source)


__all__ = [  #814 (line in Coconut source)
    "bars",  #815 (line in Coconut source)
    "binCounts",  #816 (line in Coconut source)
    "boxPlot",  #817 (line in Coconut source)
    "boxRange",  #818 (line in Coconut source)
    "Checker",  #819 (line in Coconut source)
    "DiagA",  #820 (line in Coconut source)
    "DiagB",  #821 (line in Coconut source)
    "gauss",  #822 (line in Coconut source)
    "heatmap",  #823 (line in Coconut source)
    "histogram",  #824 (line in Coconut source)
    "ink",  #825 (line in Coconut source)
    "lineGraph",  #826 (line in Coconut source)
    "Pat",  #827 (line in Coconut source)
    "pie",  #828 (line in Coconut source)
    "scatter",  #829 (line in Coconut source)
    "Solid",  #830 (line in Coconut source)
    "Sparse",  #831 (line in Coconut source)
    "stackedBars"]  #832 (line in Coconut source)
