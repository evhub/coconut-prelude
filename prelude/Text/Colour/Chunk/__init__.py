#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf893c85f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/Colour/Chunk/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Colour.Chunk: pieces of text with a style, from the safe-coloured-text
package. Text.Colour has the overview.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.Text.Colour.Capabilities import TerminalCapabilities  #9 (line in Coconut source)
from prelude.Text.Colour.Capabilities import With24BitColours  #9 (line in Coconut source)
from prelude.Text.Colour.Capabilities import With8BitColours  #9 (line in Coconut source)
from prelude.Text.Colour.Capabilities import With8Colours  #9 (line in Coconut source)
from prelude.Text.Colour.Code import Background  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Black  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Blinking  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Blue  #15 (line in Coconut source)
from prelude.Text.Colour.Code import BoldIntensity  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Bright  #15 (line in Coconut source)
from prelude.Text.Colour.Code import ColourIntensity  #15 (line in Coconut source)
from prelude.Text.Colour.Code import ConsoleIntensity  #15 (line in Coconut source)
from prelude.Text.Colour.Code import ConsoleLayer  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Cyan  #15 (line in Coconut source)
from prelude.Text.Colour.Code import DoubleUnderline  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Dull  #15 (line in Coconut source)
from prelude.Text.Colour.Code import FaintIntensity  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Foreground  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Green  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Magenta  #15 (line in Coconut source)
from prelude.Text.Colour.Code import NoBlinking  #15 (line in Coconut source)
from prelude.Text.Colour.Code import NoUnderline  #15 (line in Coconut source)
from prelude.Text.Colour.Code import RapidBlinking  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Red  #15 (line in Coconut source)
from prelude.Text.Colour.Code import renderCSI  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Reset  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Set24BitColour  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Set8BitColour  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SetBlinking  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SetColour  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SetConcealed  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SetConsoleIntensity  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SetItalic  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SetOverlined  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SetStrikethrough  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SetSwapForegroundBackground  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SetUnderlining  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SGR  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SingleUnderline  #15 (line in Coconut source)
from prelude.Text.Colour.Code import SlowBlinking  #15 (line in Coconut source)
from prelude.Text.Colour.Code import TerminalColour  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Underlining  #15 (line in Coconut source)
from prelude.Text.Colour.Code import White  #15 (line in Coconut source)
from prelude.Text.Colour.Code import Yellow  #15 (line in Coconut source)


@deriving(Read)  #59 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Colour'))  #60 (line in Coconut source)
class _coconut_union_Colour(_coconut.union_base):  #60 (line in Coconut source)
    """
    data Colour = Colour8 ColourIntensity TerminalColour | Colour8Bit Word8 | Colour24Bit Word8 Word8 Word8
    """  #63 (line in Coconut source)

    __slots__ = ()  #60 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Colour8], _coconut.typing.Type[Colour8Bit], _coconut.typing.Type[Colour24Bit]], ...]]'  #60 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Colour]]'  #60 (line in Coconut source)
    else:  #60 (line in Coconut source)
        _coconut_union_variants = ('Colour8', 'Colour8Bit', 'Colour24Bit')  #60 (line in Coconut source)
class Colour8(_coconut_union_Colour, _coconut.NamedTuple("Colour8", [("intensity", 'ColourIntensity'), ("colour", 'TerminalColour')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('intensity', 'colour')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        intensity: ColourIntensity  #65 (line in Coconut source)
        colour: TerminalColour  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (intensity, colour,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('intensity', 'colour'))  #65 (line in Coconut source)
class Colour8Bit(_coconut_union_Colour, _coconut.NamedTuple("Colour8Bit", [("n", 'int')]), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('n',)  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        n: int  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #66 (line in Coconut source)
class Colour24Bit(_coconut_union_Colour, _coconut.NamedTuple("Colour24Bit", [("red", 'int'), ("green", 'int'), ("blue", 'int')]), _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('red', 'green', 'blue')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        red: int  #67 (line in Coconut source)
        green: int  #67 (line in Coconut source)
        blue: int  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (red, green, blue,) = _coconut.data_field_getters(3)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('red', 'green', 'blue'))  #67 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    Colour: _coconut.typing.TypeAlias = Colour8 | Colour8Bit | Colour24Bit  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _coconut_union_Colour.__union_variants__ = (Colour8, Colour8Bit, Colour24Bit)  #60 (line in Coconut source)
    _coconut_union_Colour.__union__ = _coconut_union_Colour  #60 (line in Coconut source)
    Colour = _coconut_union_Colour  #60 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def colourSGR(tc: TerminalCapabilities, layer: ConsoleLayer, colour: Colour) -> _coconut.typing.Optional[SGR]:  #70 (line in Coconut source)
        """
    colourSGR :: TerminalCapabilities -> ConsoleLayer -> Colour -> Maybe SGR
    -- None if the terminal can't show it
    """  #70 (line in Coconut source)

        if _coconut.isinstance(colour, Colour8):  #76 (line in Coconut source)
            intensity = colour.intensity  #76 (line in Coconut source)
            c = colour.colour  #76 (line in Coconut source)
            if tc >= With8Colours():  #76 (line in Coconut source)
                return SetColour(  #76 (line in Coconut source)
                    intensity, layer, c)  #77 (line in Coconut source)
        if _coconut.isinstance(colour, Colour8Bit):  #79 (line in Coconut source)
            n = colour.n  #79 (line in Coconut source)
            if tc >= With8BitColours():  #79 (line in Coconut source)
                return Set8BitColour(layer, n)  #79 (line in Coconut source)
        if _coconut.isinstance(colour, Colour24Bit):  #80 (line in Coconut source)
            r = colour.red  #80 (line in Coconut source)
            g = colour.green  #80 (line in Coconut source)
            b = colour.blue  #80 (line in Coconut source)
            if tc >= With24BitColours():  #80 (line in Coconut source)
                return Set24BitColour(  #80 (line in Coconut source)
                    layer, r, g, b)  #81 (line in Coconut source)
        return None  #83 (line in Coconut source)


else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('3 tc, layer, colour', {"tc": 'TerminalCapabilities', "layer": 'ConsoleLayer', "colour": 'Colour', "return": '_coconut.typing.Optional[SGR]'})  #70 (line in Coconut source)
    def colourSGR(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """
    colourSGR :: TerminalCapabilities -> ConsoleLayer -> Colour -> Maybe SGR
    -- None if the terminal can't show it
    """  #70 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tc" not in _coconut_match_kwargs) and ("layer" not in _coconut_match_kwargs):  #76 (line in Coconut source)
                _coconut_match_set_name_tc = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_args[1]  #76 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Colour8):  #76 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Colour8, 'Colour8', 2)  #76 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #76 (line in Coconut source)
                        _coconut_match_set_name_intensity = _coconut_match_temp_1[0]  #76 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_1[1]  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                tc = _coconut_match_set_name_tc  #76 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #76 (line in Coconut source)
                intensity = _coconut_match_set_name_intensity  #76 (line in Coconut source)
                c = _coconut_match_set_name_c  #76 (line in Coconut source)
                if tc >= With8Colours():  #76 (line in Coconut source)

                    return _coconut_tail_call_of(SetColour)(  #76 (line in Coconut source)
                        intensity, layer, c)  #77 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut_match_check_0 = False  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tc" not in _coconut_match_kwargs) and ("layer" not in _coconut_match_kwargs):  #79 (line in Coconut source)
                _coconut_match_set_name_tc = _coconut_match_args[0]  #79 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_args[1]  #79 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Colour8Bit):  #79 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, Colour8Bit, 'Colour8Bit', 1)  #79 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_3[0]  #79 (line in Coconut source)
                        if not _coconut_match_kwargs:  #79 (line in Coconut source)
                            _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                tc = _coconut_match_set_name_tc  #79 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #79 (line in Coconut source)
                n = _coconut_match_set_name_n  #79 (line in Coconut source)
                if tc >= With8BitColours():  #79 (line in Coconut source)

                    return _coconut_tail_call_of(Set8BitColour)(layer, n)  #79 (line in Coconut source)
                else:  #79 (line in Coconut source)
                    _coconut_match_check_0 = False  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tc" not in _coconut_match_kwargs) and ("layer" not in _coconut_match_kwargs):  #80 (line in Coconut source)
                _coconut_match_set_name_tc = _coconut_match_args[0]  #80 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_args[1]  #80 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Colour24Bit):  #80 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, Colour24Bit, 'Colour24Bit', 3)  #80 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #80 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_5[0]  #80 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_5[1]  #80 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_5[2]  #80 (line in Coconut source)
                        if not _coconut_match_kwargs:  #80 (line in Coconut source)
                            _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                tc = _coconut_match_set_name_tc  #80 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #80 (line in Coconut source)
                r = _coconut_match_set_name_r  #80 (line in Coconut source)
                g = _coconut_match_set_name_g  #80 (line in Coconut source)
                b = _coconut_match_set_name_b  #80 (line in Coconut source)
                if tc >= With24BitColours():  #80 (line in Coconut source)

                    return _coconut_tail_call_of(Set24BitColour)(  #80 (line in Coconut source)
                        layer, r, g, b)  #81 (line in Coconut source)
                else:  #80 (line in Coconut source)
                    _coconut_match_check_0 = False  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 3:  #83 (line in Coconut source)
                if not _coconut_match_kwargs:  #83 (line in Coconut source)
                    _coconut_match_check_0 = True  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)

                return None  #83 (line in Coconut source)



        if _coconut_match_check_0 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def colourSGR', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




def plainColour(tc: TerminalCapabilities, colour: Colour) -> bool:  #86 (line in Coconut source)
    """
    plainColour :: TerminalCapabilities -> Colour -> Bool
    -- whether the terminal shows it as no colour at all
    """  #90 (line in Coconut source)
    return colourSGR(tc, Foreground(), colour) is None  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plainColour)  #86 (line in Coconut source)


@deriving(Read)  #94 (line in Coconut source)
class ChunkStyle(_coconut.NamedTuple("ChunkStyle", [("italic", '_coconut.typing.Optional[bool]'), ("strikethrough", '_coconut.typing.Optional[bool]'), ("swapForegroundBackground", '_coconut.typing.Optional[bool]'), ("concealed", '_coconut.typing.Optional[bool]'), ("overlined", '_coconut.typing.Optional[bool]'), ("consoleIntensity", '_coconut.typing.Optional[ConsoleIntensity]'), ("underlining", '_coconut.typing.Optional[Underlining]'), ("blinking", '_coconut.typing.Optional[Blinking]'), ("foreground", '_coconut.typing.Optional[Colour]'), ("background", '_coconut.typing.Optional[Colour]'), ("hyperlink", '_coconut.typing.Optional[str]')])):  #95 (line in Coconut source)
    """
    data ChunkStyle = ChunkStyle {chunkStyleItalic :: Maybe Bool, ...}
    -- None for what isn't said, which is then as the terminal has it
    """  #111 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('italic', 'strikethrough', 'swapForegroundBackground', 'concealed', 'overlined', 'consoleIntensity', 'underlining', 'blinking', 'foreground', 'background', 'hyperlink')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        italic: _coconut.typing.Optional[bool]  #95 (line in Coconut source)
        strikethrough: _coconut.typing.Optional[bool]  #95 (line in Coconut source)
        swapForegroundBackground: _coconut.typing.Optional[bool]  #95 (line in Coconut source)
        concealed: _coconut.typing.Optional[bool]  #95 (line in Coconut source)
        overlined: _coconut.typing.Optional[bool]  #95 (line in Coconut source)
        consoleIntensity: _coconut.typing.Optional[ConsoleIntensity]  #95 (line in Coconut source)
        underlining: _coconut.typing.Optional[Underlining]  #95 (line in Coconut source)
        blinking: _coconut.typing.Optional[Blinking]  #95 (line in Coconut source)
        foreground: _coconut.typing.Optional[Colour]  #95 (line in Coconut source)
        background: _coconut.typing.Optional[Colour]  #95 (line in Coconut source)
        hyperlink: _coconut.typing.Optional[str]  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (italic, strikethrough, swapForegroundBackground, concealed, overlined, consoleIntensity, underlining, blinking, foreground, background, hyperlink,) = _coconut.data_field_getters(11)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    def __new__(cls,  #95 (line in Coconut source)
        italic: _coconut.typing.Optional[bool]=None,  #96 (line in Coconut source)
        strikethrough: _coconut.typing.Optional[bool]=None,  #97 (line in Coconut source)
        swapForegroundBackground: _coconut.typing.Optional[bool]=None,  #98 (line in Coconut source)
        concealed: _coconut.typing.Optional[bool]=None,  #99 (line in Coconut source)
        overlined: _coconut.typing.Optional[bool]=None,  #100 (line in Coconut source)
        consoleIntensity: _coconut.typing.Optional[ConsoleIntensity]=None,  #101 (line in Coconut source)
        underlining: _coconut.typing.Optional[Underlining]=None,  #102 (line in Coconut source)
        blinking: _coconut.typing.Optional[Blinking]=None,  #103 (line in Coconut source)
        foreground: _coconut.typing.Optional[Colour]=None,  #104 (line in Coconut source)
        background: _coconut.typing.Optional[Colour]=None,  #105 (line in Coconut source)
        hyperlink: _coconut.typing.Optional[str]=None):  #106 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (italic, strikethrough, swapForegroundBackground, concealed, overlined, consoleIntensity, underlining, blinking, foreground, background, hyperlink))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #95 (line in Coconut source)
        _field_defaults = {"italic": __new__.__defaults__[0], "strikethrough": __new__.__defaults__[1], "swapForegroundBackground": __new__.__defaults__[2], "concealed": __new__.__defaults__[3], "overlined": __new__.__defaults__[4], "consoleIntensity": __new__.__defaults__[5], "underlining": __new__.__defaults__[6], "blinking": __new__.__defaults__[7], "foreground": __new__.__defaults__[8], "background": __new__.__defaults__[9], "hyperlink": __new__.__defaults__[10]}  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('italic', 'strikethrough', 'swapForegroundBackground', 'concealed', 'overlined', 'consoleIntensity', 'underlining', 'blinking', 'foreground', 'background', 'hyperlink'))  #95 (line in Coconut source)

noStyle = ChunkStyle()  #114 (line in Coconut source)


def styleSGR(tc: TerminalCapabilities, style: ChunkStyle) -> _coconut.typing.Sequence[SGR]:  #117 (line in Coconut source)
    """
    styleSGR :: TerminalCapabilities -> ChunkStyle -> [SGR]
    -- what to change for it
    """  #121 (line in Coconut source)
    _coconut_where_layers_0: _coconut.typing.Sequence[(_coconut.typing.Tuple[ConsoleLayer, _coconut.typing.Optional[Colour]])] = [  #132 (line in Coconut source)
        (Foreground(), style.foreground),  #133 (line in Coconut source)
        (Background(), style.background)]  #134 (line in Coconut source)


    # (in the order that Haskell writes them)
    return [sgr for sgr in (*(  #122 (line in Coconut source)
            None if getattr(style, name) is None else change(getattr(style, name))  #124 (line in Coconut source)
            for name, change in _CHANGES.items()), *(  #125 (line in Coconut source)
            None if colour is None else colourSGR(tc, layer, colour)  #128 (line in Coconut source)
            for layer, colour in _coconut_where_layers_0)  #129 (line in Coconut source)
        ) if sgr is not None]  #131 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(styleSGR)  #117 (line in Coconut source)


_CHANGES: dict[str, _coconut.typing.Callable[[T.Any], SGR]] = {  #139 (line in Coconut source)
    "italic": SetItalic,  #140 (line in Coconut source)
    "strikethrough": SetStrikethrough,  #141 (line in Coconut source)
    "swapForegroundBackground": SetSwapForegroundBackground,  #142 (line in Coconut source)
    "concealed": SetConcealed,  #143 (line in Coconut source)
    "overlined": SetOverlined,  #144 (line in Coconut source)
    "underlining": SetUnderlining,  #145 (line in Coconut source)
    "blinking": SetBlinking,  #146 (line in Coconut source)
    "consoleIntensity": SetConsoleIntensity}  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)


def plainStyle(tc: TerminalCapabilities, style: ChunkStyle) -> bool:  #151 (line in Coconut source)
    """
    plainStyle :: TerminalCapabilities -> ChunkStyle -> Bool
    -- whether it makes no difference
    """  #155 (line in Coconut source)
    return style.hyperlink is None and not styleSGR(tc, style)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plainStyle)  #151 (line in Coconut source)


@deriving(Read)  #159 (line in Coconut source)
class Chunk(_coconut.NamedTuple("Chunk", [("text", 'str'), ("style", 'ChunkStyle')])):  #160 (line in Coconut source)
    """
    data Chunk = Chunk {chunkText :: Text, chunkStyle :: ChunkStyle}
    """  #163 (line in Coconut source)

    __slots__ = ()  #160 (line in Coconut source)
    _coconut_is_data = True  #160 (line in Coconut source)
    __match_args__ = ('text', 'style')  #160 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #160 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #160 (line in Coconut source)
    def __eq__(self, other):  #160 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #160 (line in Coconut source)
    def __hash__(self):  #160 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        text: str  #160 (line in Coconut source)
        style: ChunkStyle  #160 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #160 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #160 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #160 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #160 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #160 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, style,) = _coconut.data_field_getters(2)  #160 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #160 (line in Coconut source)
    def __new__(cls, text: str, style: ChunkStyle=noStyle):  #160 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (text, style))  #160 (line in Coconut source)
    if not TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #160 (line in Coconut source)
        _field_defaults = {"style": __new__.__defaults__[0]}  #160 (line in Coconut source)

    @staticmethod  #165 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def __fromString__(text: str) -> Chunk:  #166 (line in Coconut source)
        return _coconut_tail_call_of(Chunk)(text)  #166 (line in Coconut source)


    @_coconut_tco  #168 (line in Coconut source)
    def _but(self, **changes: T.Any) -> Chunk:  #168 (line in Coconut source)
        return _coconut_tail_call_of(Chunk)(self.text, self.style._replace(**changes))  #169 (line in Coconut source)


    # (Haskell's strings can be Chunks, so all of these functions take a str for one without a style)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'style'))  #169 (line in Coconut source)

if TYPE_CHECKING:  #173 (line in Coconut source)
    _Chunk = _coconut.TypeAliasType("_Chunk", '_coconut.typing.Union[Chunk, str]')  # type: _coconut.typing.TypeAlias  #173 (line in Coconut source)
else:  #173 (line in Coconut source)
    _Chunk = _coconut_type_alias('_Chunk', '_coconut.typing.Union[Chunk, str]', _coconut.globals())  #173 (line in Coconut source)



@_coconut_tco  #176 (line in Coconut source)
def chunk(text: str) -> Chunk:  #176 (line in Coconut source)
    """
    chunk :: Text -> Chunk
    -- without any style
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(Chunk)(text)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunk)  #176 (line in Coconut source)


if TYPE_CHECKING:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    def _as_chunk(c: _Chunk) -> Chunk:  #184 (line in Coconut source)

        if _coconut.isinstance(c, str):  #186 (line in Coconut source)
            _coconut_case_c_0 = c  #186 (line in Coconut source)
            return Chunk(_coconut_case_c_0)  #186 (line in Coconut source)
        return c  #187 (line in Coconut source)


else:  #184 (line in Coconut source)
    @_coconut_tco  #184 (line in Coconut source)
    @_coconut_match_params('0 c', {"c": '_Chunk', "return": 'Chunk'})  #184 (line in Coconut source)
    def _as_chunk(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #184 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #184 (line in Coconut source)
        if not _coconut_match_check_1:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #186 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_6, str):  #186 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut_match_temp_6  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                c = _coconut_match_set_name_c  #186 (line in Coconut source)

                return _coconut_tail_call_of(Chunk)(c)  #186 (line in Coconut source)

        if not _coconut_match_check_1:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #187 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_7  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_1 = True  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)
                c = _coconut_match_set_name_c  #187 (line in Coconut source)

                return c  #187 (line in Coconut source)



        if _coconut_match_check_1 is False:  #184 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_chunk', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)




def chunkWidth(c: _Chunk) -> int:  #190 (line in Coconut source)
    """
    chunkWidth :: Chunk -> Int
    """  #193 (line in Coconut source)
    return len(_as_chunk(c).text)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunkWidth)  #190 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def plainChunk(tc: TerminalCapabilities, c: _Chunk) -> bool:  #197 (line in Coconut source)
    """
    plainChunk :: TerminalCapabilities -> Chunk -> Bool
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(plainStyle)(tc, _as_chunk(c).style)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plainChunk)  #197 (line in Coconut source)


def renderChunkText(tc: TerminalCapabilities, c: _Chunk) -> str:  #204 (line in Coconut source)
    """
    renderChunkText :: TerminalCapabilities -> Chunk -> Text
    """  #207 (line in Coconut source)
    _coconut_where_text_0, _coconut_where_style_0 = _as_chunk(c)  #218 (line in Coconut source)


    return (  #208 (line in Coconut source)
        _coconut_where_text_0 if plainStyle(tc, _coconut_where_style_0)  #209 (line in Coconut source)
        else (  #210 (line in Coconut source)
            (_link(_coconut_where_style_0.hyperlink) if _coconut_where_style_0.hyperlink is not None else "")  #211 (line in Coconut source)
            + renderCSI(styleSGR(tc, _coconut_where_style_0)) +  #212 (line in Coconut source)
            _coconut_where_text_0 + renderCSI([Reset(),])  #214 (line in Coconut source)
            + (_link("") if _coconut_where_style_0.hyperlink is not None else "")))  #215 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderChunkText)  #204 (line in Coconut source)


def _link(url: str) -> str:  #221 (line in Coconut source)
    return f"\x1b]8;;{url}\x1b\\"  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_link)  #221 (line in Coconut source)


def renderChunksText(tc: TerminalCapabilities, chunks: _coconut.typing.Iterable[_Chunk]) -> str:  #224 (line in Coconut source)
    """
    renderChunksText :: Foldable f => TerminalCapabilities -> f Chunk -> Text
    """  #227 (line in Coconut source)
    return (  #228 (line in Coconut source)
        "".join(  #231 (line in Coconut source)
        (_coconut.map)(_coconut_partial(renderChunkText, tc), chunks)))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderChunksText)  #224 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def renderChunkUtf8BS(tc: TerminalCapabilities, c: _Chunk) -> bytes:  #235 (line in Coconut source)
    """
    renderChunkUtf8BS :: TerminalCapabilities -> Chunk -> ByteString
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(renderChunkText(tc, c).encode)("utf-8")  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderChunkUtf8BS)  #235 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def renderChunksUtf8BS(tc: TerminalCapabilities, chunks: _coconut.typing.Iterable[_Chunk]) -> bytes:  #242 (line in Coconut source)
    """
    renderChunksUtf8BS :: Foldable f => TerminalCapabilities -> f Chunk -> ByteString
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(renderChunksText(tc, chunks).encode)("utf-8")  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderChunksUtf8BS)  #242 (line in Coconut source)


def unlinesChunks(liness: _coconut.typing.Iterable[_coconut.typing.Iterable[_Chunk]]) -> _coconut.typing.Sequence[Chunk]:  #249 (line in Coconut source)
    """
    unlinesChunks :: [[Chunk]] -> [Chunk]
    -- lines, with a newline after each
    """  #253 (line in Coconut source)
    return [_as_chunk(c) for line in liness for c in (*line, "\n")]  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlinesChunks)  #249 (line in Coconut source)


def unwordsChunks(wordss: _coconut.typing.Iterable[_coconut.typing.Iterable[_Chunk]]) -> _coconut.typing.Sequence[Chunk]:  #257 (line in Coconut source)
    """
    unwordsChunks :: [[Chunk]] -> [Chunk]
    -- with a space between each two
    """  #261 (line in Coconut source)
    return [  #262 (line in Coconut source)
        _as_chunk(c)  #263 (line in Coconut source)
        for i, word in enumerate(wordss)  #264 (line in Coconut source)
        for c in (*([" ",] if i else []), *word)]  #265 (line in Coconut source)


# What changes a chunk's style:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwordsChunks)  #257 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def fore(colour: Colour, c: _Chunk) -> Chunk:  #272 (line in Coconut source)
    """
    fore :: Colour -> Chunk -> Chunk
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(foreground=colour)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fore)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def back(colour: Colour, c: _Chunk) -> Chunk:  #279 (line in Coconut source)
    """
    back :: Colour -> Chunk -> Chunk
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(background=colour)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(back)  #279 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def bold(c: _Chunk) -> Chunk:  #286 (line in Coconut source)
    """
    bold :: Chunk -> Chunk
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(consoleIntensity=BoldIntensity())  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bold)  #286 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def faint(c: _Chunk) -> Chunk:  #293 (line in Coconut source)
    """
    faint :: Chunk -> Chunk
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(consoleIntensity=FaintIntensity())  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(faint)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def italic(c: _Chunk) -> Chunk:  #300 (line in Coconut source)
    """
    italic :: Chunk -> Chunk
    """  #303 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(italic=True)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(italic)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def strikethrough(c: _Chunk) -> Chunk:  #307 (line in Coconut source)
    """
    strikethrough :: Chunk -> Chunk
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(strikethrough=True)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strikethrough)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def swapForegroundBackground(c: _Chunk) -> Chunk:  #314 (line in Coconut source)
    """
    swapForegroundBackground :: Chunk -> Chunk
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(swapForegroundBackground=True)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(swapForegroundBackground)  #314 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def concealed(c: _Chunk) -> Chunk:  #321 (line in Coconut source)
    """
    concealed :: Chunk -> Chunk
    """  #324 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(concealed=True)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concealed)  #321 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def overlined(c: _Chunk) -> Chunk:  #328 (line in Coconut source)
    """
    overlined :: Chunk -> Chunk
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(overlined=True)  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(overlined)  #328 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def underline(c: _Chunk) -> Chunk:  #335 (line in Coconut source)
    """
    underline :: Chunk -> Chunk
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(underlining=SingleUnderline())  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(underline)  #335 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def doubleUnderline(c: _Chunk) -> Chunk:  #342 (line in Coconut source)
    """
    doubleUnderline :: Chunk -> Chunk
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(underlining=DoubleUnderline())  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doubleUnderline)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def noUnderline(c: _Chunk) -> Chunk:  #349 (line in Coconut source)
    """
    noUnderline :: Chunk -> Chunk
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(underlining=NoUnderline())  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noUnderline)  #349 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def slowBlinking(c: _Chunk) -> Chunk:  #356 (line in Coconut source)
    """
    slowBlinking :: Chunk -> Chunk
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(blinking=SlowBlinking())  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slowBlinking)  #356 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def rapidBlinking(c: _Chunk) -> Chunk:  #363 (line in Coconut source)
    """
    rapidBlinking :: Chunk -> Chunk
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(blinking=RapidBlinking())  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rapidBlinking)  #363 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def noBlinking(c: _Chunk) -> Chunk:  #370 (line in Coconut source)
    """
    noBlinking :: Chunk -> Chunk
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(blinking=NoBlinking())  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noBlinking)  #370 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def hyperlink(url: str, c: _Chunk) -> Chunk:  #377 (line in Coconut source)
    """A chunk that leads to url, in terminals that have links."""  #378 (line in Coconut source)
    return _coconut_tail_call_of(_as_chunk(c)._but)(hyperlink=url)  #379 (line in Coconut source)


# The colours:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hyperlink)  #377 (line in Coconut source)


black: Colour = Colour8(Dull(), Black())  #384 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #384 (line in Coconut source)
red: Colour = Colour8(Dull(), Red())  #385 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #385 (line in Coconut source)
green: Colour = Colour8(Dull(), Green())  #386 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #386 (line in Coconut source)
yellow: Colour = Colour8(Dull(), Yellow())  #387 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #387 (line in Coconut source)
blue: Colour = Colour8(Dull(), Blue())  #388 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #388 (line in Coconut source)
magenta: Colour = Colour8(Dull(), Magenta())  #389 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #389 (line in Coconut source)
cyan: Colour = Colour8(Dull(), Cyan())  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)
white: Colour = Colour8(Dull(), White())  #391 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #391 (line in Coconut source)
brightBlack: Colour = Colour8(Bright(), Black())  #392 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #392 (line in Coconut source)
brightRed: Colour = Colour8(Bright(), Red())  #393 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #393 (line in Coconut source)
brightGreen: Colour = Colour8(Bright(), Green())  #394 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #394 (line in Coconut source)
brightYellow: Colour = Colour8(Bright(), Yellow())  #395 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #395 (line in Coconut source)
brightBlue: Colour = Colour8(Bright(), Blue())  #396 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #396 (line in Coconut source)
brightMagenta: Colour = Colour8(Bright(), Magenta())  #397 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #397 (line in Coconut source)
brightCyan: Colour = Colour8(Bright(), Cyan())  #398 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #398 (line in Coconut source)
brightWhite: Colour = Colour8(Bright(), White())  #399 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #399 (line in Coconut source)


def colour256(n: int) -> Colour:  #402 (line in Coconut source)
    """
    colour256 :: Word8 -> Colour
    -- one of the 256 that most terminals number in the same way
    """  #406 (line in Coconut source)
    return Colour8Bit(n)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colour256)  #402 (line in Coconut source)


def colourRGB(r: int, g: int, b: int) -> Colour:  #410 (line in Coconut source)
    """
    colourRGB :: Word8 -> Word8 -> Word8 -> Colour
    """  #413 (line in Coconut source)
    return Colour24Bit(r, g, b)  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(colourRGB)  #410 (line in Coconut source)


color256 = colour256  #417 (line in Coconut source)
colorRGB = colourRGB  #418 (line in Coconut source)


__all__ = [  #421 (line in Coconut source)
    "back",  #422 (line in Coconut source)
    "black",  #423 (line in Coconut source)
    "blue",  #424 (line in Coconut source)
    "bold",  #425 (line in Coconut source)
    "brightBlack",  #426 (line in Coconut source)
    "brightBlue",  #427 (line in Coconut source)
    "brightCyan",  #428 (line in Coconut source)
    "brightGreen",  #429 (line in Coconut source)
    "brightMagenta",  #430 (line in Coconut source)
    "brightRed",  #431 (line in Coconut source)
    "brightWhite",  #432 (line in Coconut source)
    "brightYellow",  #433 (line in Coconut source)
    "Chunk",  #434 (line in Coconut source)
    "chunk",  #435 (line in Coconut source)
    "ChunkStyle",  #436 (line in Coconut source)
    "chunkWidth",  #437 (line in Coconut source)
    "color256",  #438 (line in Coconut source)
    "colorRGB",  #439 (line in Coconut source)
    "Colour",  #440 (line in Coconut source)
    "Colour24Bit",  #441 (line in Coconut source)
    "colour256",  #442 (line in Coconut source)
    "Colour8",  #443 (line in Coconut source)
    "Colour8Bit",  #444 (line in Coconut source)
    "colourRGB",  #445 (line in Coconut source)
    "colourSGR",  #446 (line in Coconut source)
    "concealed",  #447 (line in Coconut source)
    "cyan",  #448 (line in Coconut source)
    "doubleUnderline",  #449 (line in Coconut source)
    "faint",  #450 (line in Coconut source)
    "fore",  #451 (line in Coconut source)
    "green",  #452 (line in Coconut source)
    "hyperlink",  #453 (line in Coconut source)
    "italic",  #454 (line in Coconut source)
    "magenta",  #455 (line in Coconut source)
    "noBlinking",  #456 (line in Coconut source)
    "noStyle",  #457 (line in Coconut source)
    "noUnderline",  #458 (line in Coconut source)
    "overlined",  #459 (line in Coconut source)
    "plainChunk",  #460 (line in Coconut source)
    "plainColour",  #461 (line in Coconut source)
    "plainStyle",  #462 (line in Coconut source)
    "rapidBlinking",  #463 (line in Coconut source)
    "red",  #464 (line in Coconut source)
    "renderChunksText",  #465 (line in Coconut source)
    "renderChunksUtf8BS",  #466 (line in Coconut source)
    "renderChunkText",  #467 (line in Coconut source)
    "renderChunkUtf8BS",  #468 (line in Coconut source)
    "slowBlinking",  #469 (line in Coconut source)
    "strikethrough",  #470 (line in Coconut source)
    "styleSGR",  #471 (line in Coconut source)
    "swapForegroundBackground",  #472 (line in Coconut source)
    "underline",  #473 (line in Coconut source)
    "unlinesChunks",  #474 (line in Coconut source)
    "unwordsChunks",  #475 (line in Coconut source)
    "white",  #476 (line in Coconut source)
    "yellow"]  #477 (line in Coconut source)
