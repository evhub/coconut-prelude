#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x54e99585

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Graphics/Vty/Attributes/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Attributes: how text looks: its colors, its style, and a link
that it goes to.

    defAttr `withForeColor` red `withStyle` bold
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import black  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import red  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import green  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import yellow  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import blue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import magenta  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import cyan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import white  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightBlack  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightRed  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightGreen  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightYellow  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightBlue  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightMagenta  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightCyan  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import brightWhite  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import linearColor  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import srgbColor  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import color240  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import rgbColor  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ISOColor  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import Color240  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import RGBColor  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import NoColor  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode8  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode16  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import ColorMode240  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Graphics.Vty.Attributes.Color import FullColor  # NOQA (re-exported)  #10 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)
@deriving(Read)  #44 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('MaybeDefault'))  #45 (line in Coconut source)
class _coconut_union_MaybeDefault(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #45 (line in Coconut source)
    """
    data MaybeDefault v = Default | KeepCurrent | SetTo v
    -- the terminal's own, what the text before has, or a given one
    """  #49 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    if TYPE_CHECKING:  #45 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_MaybeDefault[_coconut.typing.Any]], ...]]'  #45 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MaybeDefault[_coconut.typing.Any]]]'  #45 (line in Coconut source)
    else:  #45 (line in Coconut source)
        _coconut_union_variants = ('Default', 'KeepCurrent', 'SetTo')  #45 (line in Coconut source)
class Default(_coconut_union_MaybeDefault[_coconut_typevar_A_0], _coconut.collections.namedtuple("Default", ()), _coconut.union_variant):  #50 (line in Coconut source)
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

class KeepCurrent(_coconut_union_MaybeDefault[_coconut_typevar_A_0], _coconut.collections.namedtuple("KeepCurrent", ()), _coconut.union_variant):  #51 (line in Coconut source)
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

if TYPE_CHECKING:  #52 (line in Coconut source)
    class _coconut_data_fields_SetTo(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #52 (line in Coconut source)
        __match_args__ = ('value',)  #52 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0'):  #52 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #52 (line in Coconut source)
        @_coconut.property  #52 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #52 (line in Coconut source)
            raise _coconut.NotImplementedError()  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    class _coconut_data_fields_SetTo(_coconut.NamedTuple("SetTo", [("value", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #52 (line in Coconut source)
        __slots__ = ()  #52 (line in Coconut source)
class SetTo(_coconut_union_MaybeDefault[_coconut_typevar_A_0], _coconut_data_fields_SetTo[_coconut_typevar_A_0], _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('value',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        value: _coconut_typevar_A_0  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #52 (line in Coconut source)


#: type Style = Word8 -- several, joined with |
if TYPE_CHECKING:  #45 (line in Coconut source)
    MaybeDefault = _coconut.typing.Union[Default[_coconut_typevar_A_0], KeepCurrent[_coconut_typevar_A_0], SetTo[_coconut_typevar_A_0]]  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _coconut_union_MaybeDefault.__union_variants__ = (Default, KeepCurrent, SetTo)  #45 (line in Coconut source)
    _coconut_union_MaybeDefault.__union__ = _coconut_union_MaybeDefault  #45 (line in Coconut source)
    MaybeDefault = _coconut_union_MaybeDefault  #45 (line in Coconut source)

if TYPE_CHECKING:  #56 (line in Coconut source)
    Style = _coconut.TypeAliasType("Style", 'int')  # type: _coconut.typing.TypeAlias  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    Style = _coconut_type_alias('Style', 'int', _coconut.globals())  #56 (line in Coconut source)


#: standout, underline, reverseVideo, blink, dim, bold, italic, strikethrough :: Style
standout: Style = 0x01  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
underline: Style = 0x02  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
reverseVideo: Style = 0x04  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
blink: Style = 0x08  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
dim: Style = 0x10  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
bold: Style = 0x20  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
italic: Style = 0x40  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
strikethrough: Style = 0x80  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

#: defaultStyleMask :: Style
defaultStyleMask: Style = 0x00  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)


@deriving(Read)  #72 (line in Coconut source)
class Attr(_coconut.NamedTuple("Attr", [("attrStyle", 'MaybeDefault[Style]'), ("attrForeColor", 'MaybeDefault[Color]'), ("attrBackColor", 'MaybeDefault[Color]'), ("attrURL", 'MaybeDefault[str]')])):  #73 (line in Coconut source)
    """
    data Attr = Attr {attrStyle :: MaybeDefault Style, attrForeColor, attrBackColor :: MaybeDefault Color,
        attrURL :: MaybeDefault Text} deriving (Eq, Show, Read)
    """  #82 (line in Coconut source)


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('attrStyle', 'attrForeColor', 'attrBackColor', 'attrURL')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        attrStyle: MaybeDefault[Style]  #73 (line in Coconut source)
        attrForeColor: MaybeDefault[Color]  #73 (line in Coconut source)
        attrBackColor: MaybeDefault[Color]  #73 (line in Coconut source)
        attrURL: MaybeDefault[str]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (attrStyle, attrForeColor, attrBackColor, attrURL,) = _coconut.data_field_getters(4)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('attrStyle', 'attrForeColor', 'attrBackColor', 'attrURL'))  #73 (line in Coconut source)

class FixedAttr(_coconut.NamedTuple("FixedAttr", [("fixedStyle", 'Style'), ("fixedForeColor", 'Maybe[Color]'), ("fixedBackColor", 'Maybe[Color]'), ("fixedURL", 'Maybe[str]')])):  #85 (line in Coconut source)
    """
    data FixedAttr = FixedAttr {fixedStyle :: Style, fixedForeColor, fixedBackColor :: Maybe Color,
        fixedURL :: Maybe Text} deriving (Eq, Show)
    -- how text looks once it's known what the text before looks like
    """  #95 (line in Coconut source)


    #: defAttr :: Attr -- the terminal's own colors, and no style
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('fixedStyle', 'fixedForeColor', 'fixedBackColor', 'fixedURL')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        fixedStyle: Style  #85 (line in Coconut source)
        fixedForeColor: Maybe[Color]  #85 (line in Coconut source)
        fixedBackColor: Maybe[Color]  #85 (line in Coconut source)
        fixedURL: Maybe[str]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fixedStyle, fixedForeColor, fixedBackColor, fixedURL,) = _coconut.data_field_getters(4)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fixedStyle', 'fixedForeColor', 'fixedBackColor', 'fixedURL'))  #85 (line in Coconut source)

defAttr = Attr(Default(), Default(), Default(), Default())  #99 (line in Coconut source)

#: currentAttr :: Attr -- the same as the text before
currentAttr = Attr(KeepCurrent(), KeepCurrent(), KeepCurrent(), KeepCurrent())  #102 (line in Coconut source)


def styleMask(attr: Attr) -> Style:  #105 (line in Coconut source)
    """styleMask :: Attr -> Word8"""  #106 (line in Coconut source)
    _coconut_case_match_to_0 = attr.attrStyle  #107 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
    if TYPE_CHECKING:  #108 (line in Coconut source)
        _coconut_match_set_name_v = _coconut_sentinel  #108 (line in Coconut source)
        v = _coconut_sentinel  #108 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, SetTo):  #108 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, SetTo, 'SetTo', 1)  #108 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #108 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_match_temp_0[0]  #108 (line in Coconut source)
            _coconut_case_match_check_0 = True  #108 (line in Coconut source)
    if _coconut_case_match_check_0:  #108 (line in Coconut source)
        v = _coconut_match_set_name_v  #108 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
        return v  #108 (line in Coconut source)
    return 0  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(styleMask)  #105 (line in Coconut source)


def hasStyle(style: Style, mask: Style) -> bool:  #112 (line in Coconut source)
    """hasStyle :: Style -> Style -> Bool -- does the first have any of the second?"""  #113 (line in Coconut source)
    return style & mask != 0  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasStyle)  #112 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def withStyle(attr: Attr, style: Style) -> Attr:  #117 (line in Coconut source)
    """withStyle :: Attr -> Style -> Attr -- adds to its style"""  #118 (line in Coconut source)
    if style:  #119 (line in Coconut source)
        return _coconut_tail_call_of(attr._replace)(attrStyle=SetTo(styleMask(attr) | style))  #119 (line in Coconut source)
    return attr  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withStyle)  #117 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def withForeColor(attr: Attr, color: Color) -> Attr:  #122 (line in Coconut source)
    """withForeColor :: Attr -> Color -> Attr"""  #123 (line in Coconut source)
    return _coconut_tail_call_of(attr._replace)(attrForeColor=SetTo(color))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withForeColor)  #122 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def withBackColor(attr: Attr, color: Color) -> Attr:  #127 (line in Coconut source)
    """withBackColor :: Attr -> Color -> Attr"""  #128 (line in Coconut source)
    return _coconut_tail_call_of(attr._replace)(attrBackColor=SetTo(color))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBackColor)  #127 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def withURL(attr: Attr, url: str) -> Attr:  #132 (line in Coconut source)
    """withURL :: Attr -> Text -> Attr -- makes it a link, if the terminal can and its Hyperlink mode is on"""  #133 (line in Coconut source)
    return _coconut_tail_call_of(attr._replace)(attrURL=SetTo(url))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withURL)  #132 (line in Coconut source)


__all__ = [  #137 (line in Coconut source)
    "MaybeDefault",  #138 (line in Coconut source)
    "standout",  #139 (line in Coconut source)
    "underline",  #140 (line in Coconut source)
    "reverseVideo",  #141 (line in Coconut source)
    "blink",  #142 (line in Coconut source)
    "dim",  #143 (line in Coconut source)
    "bold",  #144 (line in Coconut source)
    "italic",  #145 (line in Coconut source)
    "strikethrough",  #146 (line in Coconut source)
    "defaultStyleMask",  #147 (line in Coconut source)
    "Attr",  #148 (line in Coconut source)
    "FixedAttr",  #149 (line in Coconut source)
    "defAttr",  #150 (line in Coconut source)
    "currentAttr",  #151 (line in Coconut source)
    "styleMask",  #152 (line in Coconut source)
    "hasStyle",  #153 (line in Coconut source)
    "withStyle",  #154 (line in Coconut source)
    "withForeColor",  #155 (line in Coconut source)
    "withBackColor",  #156 (line in Coconut source)
    "withURL",  #157 (line in Coconut source)
    "Style",  #158 (line in Coconut source)
    "Default",  #159 (line in Coconut source)
    "KeepCurrent",  #160 (line in Coconut source)
    "SetTo",  #161 (line in Coconut source)
    "Color",  #162 (line in Coconut source)
    "ColorMode",  #163 (line in Coconut source)
    "black",  #164 (line in Coconut source)
    "red",  #165 (line in Coconut source)
    "green",  #166 (line in Coconut source)
    "yellow",  #167 (line in Coconut source)
    "blue",  #168 (line in Coconut source)
    "magenta",  #169 (line in Coconut source)
    "cyan",  #170 (line in Coconut source)
    "white",  #171 (line in Coconut source)
    "brightBlack",  #172 (line in Coconut source)
    "brightRed",  #173 (line in Coconut source)
    "brightGreen",  #174 (line in Coconut source)
    "brightYellow",  #175 (line in Coconut source)
    "brightBlue",  #176 (line in Coconut source)
    "brightMagenta",  #177 (line in Coconut source)
    "brightCyan",  #178 (line in Coconut source)
    "brightWhite",  #179 (line in Coconut source)
    "linearColor",  #180 (line in Coconut source)
    "srgbColor",  #181 (line in Coconut source)
    "color240",  #182 (line in Coconut source)
    "rgbColor",  #183 (line in Coconut source)
    "ISOColor",  #184 (line in Coconut source)
    "Color240",  #185 (line in Coconut source)
    "RGBColor",  #186 (line in Coconut source)
    "NoColor",  #187 (line in Coconut source)
    "ColorMode8",  #188 (line in Coconut source)
    "ColorMode16",  #189 (line in Coconut source)
    "ColorMode240",  #190 (line in Coconut source)
    "FullColor"]  #191 (line in Coconut source)
