#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xac14d7ba

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../prelude-source/Diagrams/Backend/CmdLine.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Backend.CmdLine (the diagrams-lib package): programs that draw
diagrams, with options for where and how large. A backend's own CmdLine has the
mainWith to use, which is made here from what draws a diagram.

A program can also be a function to a diagram, whose arguments are then read
from the command line, as their types say:

    def fractal(depth: int, colour: Colour = blue) -> QDiagram: ...

The types are int, float, bool, str, Colour, and AlphaColour; an argument with
a default can be left out, and one with no type is a str. If the function makes
an Animation, or a list of diagrams with names, its type has to say so.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

import inspect as _inspect  #18 (line in Coconut source)
import re as _re  #19 (line in Coconut source)

from prelude.base.classes import alt  #21 (line in Coconut source)
from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.base.classes import fmap  #21 (line in Coconut source)
from prelude.base.classes import liftA2  #21 (line in Coconut source)
from prelude.base.classes import liftA3  #21 (line in Coconut source)
from prelude.base.io import IO  #22 (line in Coconut source)
from prelude.base.io import putStrLn  #22 (line in Coconut source)
from prelude.base.foldable import forM_  #23 (line in Coconut source)
from prelude.base.foldable import sequenceA  #23 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a_U3e  #24 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #24 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import Nothing  #25 (line in Coconut source)
from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.Control.Lens import set as setL  #26 (line in Coconut source)
from prelude.Control.Lens import view  #26 (line in Coconut source)
from prelude.Control.Lens.Lens import Lens  #27 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #27 (line in Coconut source)
from prelude.Data.Active import Active  #28 (line in Coconut source)
from prelude.Data.Active import simulate  #28 (line in Coconut source)
from prelude.Data.Colour import AlphaColour  #29 (line in Coconut source)
from prelude.Data.Colour import Colour  #29 (line in Coconut source)
from prelude.Data.Colour import opaque  #29 (line in Coconut source)
from prelude.Data.Colour import withOpacity  #29 (line in Coconut source)
from prelude.Diagrams.Attributes import alphaToColour  #30 (line in Coconut source)
from prelude.Data.Colour.Names import readColourName  #31 (line in Coconut source)
from prelude.Data.Colour.SRGB import sRGB24  #32 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #33 (line in Coconut source)
from prelude.Options.Applicative import Parser  #34 (line in Coconut source)
from prelude.Options.Applicative import ReadM  #34 (line in Coconut source)
from prelude.Options.Applicative import ShowHelpText  #34 (line in Coconut source)
from prelude.Options.Applicative import abortOption  #34 (line in Coconut source)
from prelude.Options.Applicative import argument  #34 (line in Coconut source)
from prelude.Options.Applicative import auto  #34 (line in Coconut source)
from prelude.Options.Applicative import execParser  #34 (line in Coconut source)
from prelude.Options.Applicative import fullDesc  #34 (line in Coconut source)
from prelude.Options.Applicative import header  #34 (line in Coconut source)
from prelude.Options.Applicative import idm  #34 (line in Coconut source)
from prelude.Options.Applicative import help as help_  #34 (line in Coconut source)
from prelude.Options.Applicative import info  #34 (line in Coconut source)
from prelude.Options.Applicative import long  #34 (line in Coconut source)
from prelude.Options.Applicative import maybeReader  #34 (line in Coconut source)
from prelude.Options.Applicative import metavar  #34 (line in Coconut source)
from prelude.Options.Applicative import option  #34 (line in Coconut source)
from prelude.Options.Applicative import optional  #34 (line in Coconut source)
from prelude.Options.Applicative import progDesc  #34 (line in Coconut source)
from prelude.Options.Applicative import short  #34 (line in Coconut source)
from prelude.Options.Applicative import str_  #34 (line in Coconut source)
from prelude.Options.Applicative import strOption  #34 (line in Coconut source)
from prelude.Options.Applicative import switch  #34 (line in Coconut source)
from prelude.Options.Applicative import value  #34 (line in Coconut source)
from prelude.System.Environment import getProgName  #59 (line in Coconut source)
from prelude.System.FilePath import addExtension  #60 (line in Coconut source)
from prelude.System.FilePath import splitExtension  #60 (line in Coconut source)
from prelude.util import unalias  #61 (line in Coconut source)


class DiagramOpts(_coconut.typing.NamedTuple("DiagramOpts", [("width", 'Maybe[int]'), ("height", 'Maybe[int]'), ("output", 'str')])):  #64 (line in Coconut source)
    """
    data DiagramOpts = DiagramOpts { _width, _height :: Maybe Int, _output :: FilePath }
    """  #67 (line in Coconut source)


    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('width', 'height', 'output')  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        width: Maybe[int]  #64 (line in Coconut source)
        height: Maybe[int]  #64 (line in Coconut source)
        output: str  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, height, output,) = _coconut.data_field_getters(3)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'height', 'output'))  #64 (line in Coconut source)

class DiagramMultiOpts(_coconut.typing.NamedTuple("DiagramMultiOpts", [("selection", 'Maybe[str]'), ("list_", 'bool')])):  #70 (line in Coconut source)
    """
    data DiagramMultiOpts = DiagramMultiOpts { _selection :: Maybe String, _list :: Bool }
    """  #73 (line in Coconut source)


    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('selection', 'list_')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        selection: Maybe[str]  #70 (line in Coconut source)
        list_: bool  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (selection, list_,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('selection', 'list_'))  #70 (line in Coconut source)

class DiagramAnimOpts(_coconut.typing.NamedTuple("DiagramAnimOpts", [("fpu", 'float')])):  #76 (line in Coconut source)
    """
    data DiagramAnimOpts = DiagramAnimOpts { _fpu :: Double }
    """  #79 (line in Coconut source)


    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('fpu',)  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        fpu: float  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fpu,) = _coconut.data_field_getters(1)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fpu',))  #76 (line in Coconut source)

@_coconut_tco  #82 (line in Coconut source)
def _field(name: str) -> T.Any:  #82 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #82 (line in Coconut source)
        lambda opts: getattr(opts, name), lambda opts, x: opts._replace(**{name: x}))  #83 (line in Coconut source)


#: width, height :: Lens' DiagramOpts (Maybe Int)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #82 (line in Coconut source)


width = _field("width")  #88 (line in Coconut source)
height = _field("height")  #89 (line in Coconut source)

#: output :: Lens' DiagramOpts FilePath
output = _field("output")  #92 (line in Coconut source)

#: selection :: Lens' DiagramMultiOpts (Maybe String)
selection = _field("selection")  #95 (line in Coconut source)

#: list :: Lens' DiagramMultiOpts Bool
list_ = _field("list_")  #98 (line in Coconut source)

#: fpu :: Lens' DiagramAnimOpts Double
fpu = _field("fpu")  #101 (line in Coconut source)


#: diagramOpts :: Parser DiagramOpts
diagramOpts: Parser[DiagramOpts] = liftA3(  #105 (line in Coconut source)
    DiagramOpts,  #106 (line in Coconut source)
    optional(option(  #107 (line in Coconut source)
        auto, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #108 (line in Coconut source)
        long("width"), short("w")), metavar("WIDTH")), help_(  #109 (line in Coconut source)
            "Desired WIDTH of the output image")))),  #110 (line in Coconut source)
    optional(option(  #113 (line in Coconut source)
        auto, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #114 (line in Coconut source)
        long("height"), short("h")), metavar("HEIGHT")), help_(  #115 (line in Coconut source)
            "Desired HEIGHT of the output image")))),  #116 (line in Coconut source)
    strOption((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #119 (line in Coconut source)
        long("output"),  #120 (line in Coconut source)
        short("o")),  #121 (line in Coconut source)
        value("")),  #122 (line in Coconut source)
        metavar("OUTPUT")),  #123 (line in Coconut source)
        help_("OUTPUT file"))))  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)

#: diagramMultiOpts :: Parser DiagramMultiOpts
diagramMultiOpts: Parser[DiagramMultiOpts] = liftA2(  #129 (line in Coconut source)
    DiagramMultiOpts,  #130 (line in Coconut source)
    optional(strOption((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #131 (line in Coconut source)
        long("selection"),  #132 (line in Coconut source)
        short("S")),  #133 (line in Coconut source)
        metavar("NAME")),  #134 (line in Coconut source)
        help_("NAME of the diagram to render")))),  #135 (line in Coconut source)
    switch((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("list"), short("L")), help_("List all available diagrams"))))  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)

#: diagramAnimOpts :: Parser DiagramAnimOpts
diagramAnimOpts: Parser[DiagramAnimOpts] = fmap(DiagramAnimOpts, option(  #141 (line in Coconut source)
    auto, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #142 (line in Coconut source)
    long("fpu"), short("f")), value(30.0)), help_(  #143 (line in Coconut source)
        "Frames per unit time (for animations)"))))  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)


# arguments:


@_coconut_tco  #152 (line in Coconut source)
def readHexColor(s: str) -> Maybe[AlphaColour]:  #152 (line in Coconut source)
    """
    readHexColor :: (Applicative m, MonadFail m) => String -> m (AlphaColour Double)
    -- "#rgb", "#rgba", "#rrggbb", or "#rrggbbaa", or with 0x or nothing in front
    """  #156 (line in Coconut source)
    _coconut_case_match_to_0 = _re.fullmatch("(?:0x|#)?([0-9a-f]{3,8})", s)  #157 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #158 (line in Coconut source)
    if TYPE_CHECKING:  #158 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #158 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #158 (line in Coconut source)
        _coconut_case_match_check_0 = True  #158 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
        return nothing  #159 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            found = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
            try: assert _coconut_case_match_to_0 is not None  #160 (line in Coconut source)
            finally: pass  #160 (line in Coconut source)
        found = _coconut_case_match_to_0  #160 (line in Coconut source)
        digits = found[1]  #161 (line in Coconut source)
        pairs = (  #162 (line in Coconut source)
            [d * 2 for d in digits]  #163 (line in Coconut source)
            if len(digits) <= 4  #164 (line in Coconut source)
            else list(map("".join, groupsof(2, digits))))  #165 (line in Coconut source)
        red, green, blue, *alpha = [int(pair, 16) for pair in pairs]  #167 (line in Coconut source)
        if len(digits) not in (5, 7):  #174 (line in Coconut source)
            return _coconut_tail_call_of(Just)(  #169 (line in Coconut source)
                    withOpacity(  #170 (line in Coconut source)
                        sRGB24(red, green, blue), (alpha[0] if alpha else 255) / 255))  #171 (line in Coconut source)
        return nothing  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readHexColor)  #152 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _alpha_colour(s: str) -> Maybe[AlphaColour]:  #178 (line in Coconut source)
    return _coconut_tail_call_of(alt)(  #178 (line in Coconut source)
        fmap(opaque, readColourName(s)), readHexColor(s))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alpha_colour)  #178 (line in Coconut source)


if TYPE_CHECKING:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    def _reader(tp: T.Any) -> ReadM[T.Any]:  #183 (line in Coconut source)
        """What reads an argument of a type."""  #183 (line in Coconut source)

        _coconut_case_tp_0 = tp  #186 (line in Coconut source)
        if _coconut_case_tp_0 is AlphaColour:  #186 (line in Coconut source)
            return maybeReader(_alpha_colour)  #186 (line in Coconut source)
        _coconut_case_tp_1 = tp  #187 (line in Coconut source)
        if _coconut_case_tp_1 is Colour:  #187 (line in Coconut source)
            return maybeReader(lambda s: fmap(alphaToColour, _alpha_colour(s)))  #187 (line in Coconut source)
        _coconut_case_tp_2 = tp  #188 (line in Coconut source)
        if _coconut_case_tp_2 in (int, float, bool):  #188 (line in Coconut source)
            return auto  #188 (line in Coconut source)
        return str_  #189 (line in Coconut source)


else:  #183 (line in Coconut source)
    @_coconut_tco  #183 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'ReadM[T.Any]'})  #184 (line in Coconut source)
    def _reader(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #183 (line in Coconut source)
        """What reads an argument of a type."""  #183 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #183 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #183 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #183 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #183 (line in Coconut source)
        if not _coconut_match_check_0:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #186 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_0 = True  #186 (line in Coconut source)
            if _coconut_match_check_0:  #186 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #186 (line in Coconut source)
                if tp is AlphaColour:  #186 (line in Coconut source)

                    return _coconut_tail_call_of(maybeReader)(_alpha_colour)  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    _coconut_match_check_0 = False  #186 (line in Coconut source)

        if not _coconut_match_check_0:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #187 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #187 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #187 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_1  #187 (line in Coconut source)
                if not _coconut_match_kwargs:  #187 (line in Coconut source)
                    _coconut_match_check_0 = True  #187 (line in Coconut source)
            if _coconut_match_check_0:  #187 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #187 (line in Coconut source)
                if tp is Colour:  #187 (line in Coconut source)

                    return _coconut_tail_call_of(maybeReader)(lambda s: fmap(alphaToColour, _alpha_colour(s)))  #187 (line in Coconut source)
                else:  #187 (line in Coconut source)
                    _coconut_match_check_0 = False  #187 (line in Coconut source)

        if not _coconut_match_check_0:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #188 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_0 = True  #188 (line in Coconut source)
            if _coconut_match_check_0:  #188 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #188 (line in Coconut source)
                if tp in (int, float, bool):  #188 (line in Coconut source)

                    return auto  #188 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    _coconut_match_check_0 = False  #188 (line in Coconut source)

        if not _coconut_match_check_0:  #189 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #189 (line in Coconut source)
            if _coconut_match_args_len == 1:  #189 (line in Coconut source)
                if not _coconut_match_kwargs:  #189 (line in Coconut source)
                    _coconut_match_check_0 = True  #189 (line in Coconut source)
            if _coconut_match_check_0:  #189 (line in Coconut source)

                return str_  #189 (line in Coconut source)



        if _coconut_match_check_0 is False:  #183 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reader:', _coconut_match_args, _coconut_match_kwargs)  #183 (line in Coconut source)




@_coconut_tco  #192 (line in Coconut source)
def parser(func: _coconut.typing.Callable[..., T.Any]) -> Parser[T.List[T.Any]]:  #192 (line in Coconut source)
    """
    parser :: Parseable a => Parser a
    -- (here from the arguments of a function, which are what's parsed)
    """  #196 (line in Coconut source)
    hints = T.get_type_hints(func)  #197 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(sequenceA([  #198 (line in Coconut source)
        argument(  #199 (line in Coconut source)
            _reader(unalias(hints.get(p.name, str))), (_coconut_op_U3c_U3e)(  #200 (line in Coconut source)
            metavar(p.name.upper()), (  #201 (line in Coconut source)
                idm if p.default is _inspect.Parameter.empty else value(p.default))))  #202 (line in Coconut source)
        for p in _inspect.signature(func).parameters.values()]),  #205 (line in Coconut source)
        diagramOpts)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parser)  #192 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #209 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def _options(options: Parser[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #209 (line in Coconut source)
    """From the command line, where -h is for the height."""  #210 (line in Coconut source)
    return _coconut_tail_call_of(getProgName.__bind__)(lambda name: execParser(info((_coconut_op_U3c_U2a_U3e)(  #211 (line in Coconut source)
        abortOption(  #212 (line in Coconut source)
            ShowHelpText(nothing), (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #213 (line in Coconut source)
            long("help"), short("?")), help_("Show this help text"))),  #214 (line in Coconut source)
        options), (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #215 (line in Coconut source)
        fullDesc, progDesc("Command-line diagram generation.")), header(name)))))  #216 (line in Coconut source)


# drawing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_options)  #209 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def defaultMultiMainRender(  #223 (line in Coconut source)
    render: _coconut.typing.Callable[[QDiagram], IO[Unit]], opts: DiagramMultiOpts, ds: _coconut.typing.Union[T.Mapping[str, QDiagram], _coconut.typing.Iterable[(_coconut.typing.Tuple[str, QDiagram])]]  #224 (line in Coconut source)
    ) -> IO[Unit]:  #225 (line in Coconut source)
    """
    defaultMultiMainRender :: Mainable d => (MainOpts d, DiagramMultiOpts) -> [(String, d)] -> IO ()
    """  #228 (line in Coconut source)
    named = dict(ds)  #229 (line in Coconut source)
    shown = putStrLn("Available diagrams:\n  " + " ".join(named))  #230 (line in Coconut source)
    if opts.list_:  #231 (line in Coconut source)
        return shown  #232 (line in Coconut source)
    _coconut_case_match_to_1 = opts.selection  #233 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #234 (line in Coconut source)
    if TYPE_CHECKING:  #234 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #234 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #234 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #234 (line in Coconut source)
            _coconut_case_match_check_1 = True  #234 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #234 (line in Coconut source)
        return _coconut_tail_call_of(putStrLn("No diagram selected.").__bind__)(const(shown))  #235 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #236 (line in Coconut source)
        if TYPE_CHECKING:  #236 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #236 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #236 (line in Coconut source)
            name = _coconut_sentinel  #236 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #236 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #236 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_4[0]  #236 (line in Coconut source)
                _coconut_case_match_check_1 = True  #236 (line in Coconut source)
        if _coconut_case_match_check_1:  #236 (line in Coconut source)
            name = _coconut_match_set_name_name  #236 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #236 (line in Coconut source)
            if name in named:  #239 (line in Coconut source)
                return _coconut_tail_call_of(render)(named[name])  #238 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)(f"Unknown diagram: {name}")  #240 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #233 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #233 (line in Coconut source)
                _coconut.match_already_handled()  #233 (line in Coconut source)
            else:  #233 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #233 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #233 (line in Coconut source)
            try: assert not _coconut.isinstance(opts.selection, (_coconut.unhandled_data_type(Nothing, 0)[0] or Nothing, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #233 (line in Coconut source)
            finally: pass  #233 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMultiMainRender)  #223 (line in Coconut source)


_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def defaultAnimMainRender(  #244 (line in Coconut source)
    render: _coconut.typing.Callable[[_coconut_typevar_O_0, QDiagram], IO[Unit]],  #245 (line in Coconut source)
    out: Lens,  #246 (line in Coconut source)
    opts: _coconut_typevar_O_0,  #247 (line in Coconut source)
    animOpts: DiagramAnimOpts,  #248 (line in Coconut source)
    animation: Active[QDiagram]  #249 (line in Coconut source)
    ) -> IO[Unit]:  #250 (line in Coconut source)
    """
    defaultAnimMainRender
        :: (opts -> QDiagram b v n Any -> IO ()) -> Lens' opts FilePath -> (opts, DiagramAnimOpts)
        -> Animation b v n -> IO ()
    -- each frame in a file of its own: out01.svg, out02.svg, ...
    """  #256 (line in Coconut source)
    frames = simulate(animOpts.fpu, animation)  #257 (line in Coconut source)
    base, extension = splitExtension(view(out, opts))  #258 (line in Coconut source)
    digits = len(str(len(frames)))  #259 (line in Coconut source)
    if TYPE_CHECKING:  #260 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(render(setL(out, addExtension(f"{base}{i:0{digits}}", extension), opts), d)) for [i, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #262 (line in Coconut source)
    else:  #260 (line in Coconut source)
        @_coconut_tco  #260 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #260 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)
            _coconut_match_check_1 = False  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #260 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #260 (line in Coconut source)
                i = _coconut_sentinel  #260 (line in Coconut source)
                d = _coconut_sentinel  #260 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
            if _coconut_match_args_len == 1:  #260 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #260 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #260 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_5[0]  #260 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_5[1]  #260 (line in Coconut source)
                    if not _coconut_match_kwargs:  #260 (line in Coconut source)
                        _coconut_match_check_1 = True  #260 (line in Coconut source)
            if _coconut_match_check_1:  #260 (line in Coconut source)
                i = _coconut_match_set_name_i  #260 (line in Coconut source)
                d = _coconut_match_set_name_d  #260 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #260 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((i, d),) => render(setL(out, addExtension(f"{base}{i:0{digits}}", extension), opts), d)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #260 (line in Coconut source)
            if _coconut_match_check_1 is False:  #260 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((i, d),) => render(setL(out, addExtension(f"{base}{i:0{digits}}", extension), opts), d)),', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)
            return _coconut_tail_call_of(render)(setL(out, addExtension(f"{base}{i:0{digits}}", extension), opts), d)  #262 (line in Coconut source)

    return _coconut_tail_call_of(forM_)(  #260 (line in Coconut source)
        enumerate(frames, 1),  #261 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(render(setL(out, addExtension(f"{base}{i:0{digits}}", extension), opts), d)) for [i, d] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultAnimMainRender)  #244 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def _extra(d: T.Any) -> Parser[T.Any]:  #266 (line in Coconut source)
        """The options that a kind of diagram adds, given one, or its type."""  #266 (line in Coconut source)

        _coconut_case_d_0 = d  # type: ignore  #269 (line in Coconut source)
        if (isinstance)(_coconut_case_d_0, Active) or T.get_origin(_coconut_case_d_0) is Active:  # type: ignore  #269 (line in Coconut source)
            return diagramAnimOpts  # type: ignore  #269 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(QDiagram, _coconut.typing.cast(QDiagram, None))  # type: ignore  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #270 (line in Coconut source)
        if _coconut.is_instance(d, _coconut_case_instance_0):  # type: ignore  #270 (line in Coconut source)
            return Parser.__pure__(None)  # type: ignore  #270 (line in Coconut source)
        _coconut_case_d_1 = _coconut_sentinel  #271 (line in Coconut source)
        if (isinstance)(_coconut_case_d_1, (T.Mapping, list, tuple)) or (isinstance)(T.get_origin(_coconut_case_d_1), type) and issubclass(T.get_origin(_coconut_case_d_1), T.Iterable):  #273 (line in Coconut source)
            return diagramMultiOpts  #277 (line in Coconut source)
        _coconut_case_d_2 = _coconut_sentinel  #278 (line in Coconut source)
        if T.get_origin(_coconut_case_d_2) is IO:  #278 (line in Coconut source)
            return _extra(unalias(T.get_args(_coconut_case_d_2)[0]))  #278 (line in Coconut source)
        return Parser.__pure__(None)  # type: ignore  #279 (line in Coconut source)


else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('0 d', {"d": 'T.Any', "return": 'Parser[T.Any]'})  #267 (line in Coconut source)
    def _extra(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)
        """The options that a kind of diagram adds, given one, or its type."""  #266 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #266 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #266 (line in Coconut source)
        while True:  #266 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #266 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #266 (line in Coconut source)
            if not _coconut_match_check_2:  # type: ignore  #269 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #269 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)):  # type: ignore  #269 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  # type: ignore  #269 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_6  # type: ignore  #269 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #269 (line in Coconut source)
                        _coconut_match_check_2 = True  # type: ignore  #269 (line in Coconut source)
                if _coconut_match_check_2:  # type: ignore  #269 (line in Coconut source)
                    d = _coconut_match_set_name_d  # type: ignore  #269 (line in Coconut source)
                    if (isinstance)(d, Active) or T.get_origin(d) is Active:  # type: ignore  #269 (line in Coconut source)

                        return diagramAnimOpts  # type: ignore  #269 (line in Coconut source)
                    else:  # type: ignore  #269 (line in Coconut source)
                        _coconut_match_check_2 = False  # type: ignore  #269 (line in Coconut source)

            if not _coconut_match_check_2:  # type: ignore  #270 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #270 (line in Coconut source)
                if _coconut_match_args_len == 1:  # type: ignore  #270 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  # type: ignore  #270 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, QDiagram):  # type: ignore  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #270 (line in Coconut source)
                            _coconut_match_check_2 = True  # type: ignore  #270 (line in Coconut source)
                if _coconut_match_check_2:  # type: ignore  #270 (line in Coconut source)

                    return _coconut_tail_call_of(Parser.__pure__)(None)  # type: ignore  #270 (line in Coconut source)

            if not _coconut_match_check_2:  #271 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #271 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_8  #271 (line in Coconut source)
                    if not _coconut_match_kwargs:  #271 (line in Coconut source)
                        _coconut_match_check_2 = True  #271 (line in Coconut source)
                if _coconut_match_check_2:  #271 (line in Coconut source)
                    d = _coconut_match_set_name_d  #271 (line in Coconut source)
                    if (isinstance)(d, (T.Mapping, list, tuple)) or (isinstance)(T.get_origin(d), type) and issubclass(T.get_origin(d), T.Iterable):  #273 (line in Coconut source)

                        return diagramMultiOpts  #277 (line in Coconut source)
                    else:  #273 (line in Coconut source)
                        _coconut_match_check_2 = False  #271 (line in Coconut source)

            if not _coconut_match_check_2:  #278 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("d" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("d")  #278 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_9  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_2 = True  #278 (line in Coconut source)
                if _coconut_match_check_2:  #278 (line in Coconut source)
                    d = _coconut_match_set_name_d  #278 (line in Coconut source)
                    if T.get_origin(d) is IO:  #278 (line in Coconut source)

                        try:  #278 (line in Coconut source)
                            _coconut_tre_check_0 = _extra is _coconut_recursive_func_0  #278 (line in Coconut source)
                        except _coconut.NameError:  #278 (line in Coconut source)
                            _coconut_tre_check_0 = False  #278 (line in Coconut source)
                        if _coconut_tre_check_0:  #278 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(unalias(T.get_args(d)[0]))  #278 (line in Coconut source)
                            continue  #278 (line in Coconut source)
                        else:  #278 (line in Coconut source)
                            return _coconut_tail_call_of(_extra)(unalias(T.get_args(d)[0]))  #278 (line in Coconut source)

                    else:  #278 (line in Coconut source)
                        _coconut_match_check_2 = False  #278 (line in Coconut source)

            if not _coconut_match_check_2:  # type: ignore  #279 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #279 (line in Coconut source)
                if _coconut_match_args_len == 1:  # type: ignore  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #279 (line in Coconut source)
                        _coconut_match_check_2 = True  # type: ignore  #279 (line in Coconut source)
                if _coconut_match_check_2:  # type: ignore  #279 (line in Coconut source)

                    return _coconut_tail_call_of(Parser.__pure__)(None)  # type: ignore  #279 (line in Coconut source)



            if _coconut_match_check_2 is False:  #266 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _extra:', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)
            return None  #266 (line in Coconut source)

    _coconut_recursive_func_0 = _extra  #266 (line in Coconut source)



if TYPE_CHECKING:  #282 (line in Coconut source)
    _coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    def _draw(render: _coconut.typing.Callable[[_coconut_typevar_O_1, QDiagram], IO[Unit]], out: Lens, opts: _coconut_typevar_O_1, extra: T.Any, d: T.Any) -> IO[Unit]:  #282 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #290 (line in Coconut source)
        if _coconut.is_instance(d, _coconut_case_instance_1):  #290 (line in Coconut source)
            m = d  #290 (line in Coconut source)
            return m.__bind__(_coconut_partial(_draw, render, out, opts, extra))  #290 (line in Coconut source)
        if _coconut.isinstance(extra, DiagramMultiOpts):  #291 (line in Coconut source)
            _coconut_case_extra_0 = extra  #291 (line in Coconut source)
            ds = d  #291 (line in Coconut source)
            return defaultMultiMainRender(_coconut_partial(render, opts), _coconut_case_extra_0, ds)  #291 (line in Coconut source)
        if _coconut.isinstance(extra, DiagramAnimOpts):  #292 (line in Coconut source)
            _coconut_case_extra_1 = extra  #292 (line in Coconut source)
            a = d  #292 (line in Coconut source)
            return defaultAnimMainRender(render, out, opts, _coconut_case_extra_1, a)  #292 (line in Coconut source)
        return render(opts, d)  #293 (line in Coconut source)


else:  #282 (line in Coconut source)
    @_coconut_tco  #282 (line in Coconut source)
    @_coconut_match_params('0 render, out, opts, extra, d', {"out": 'Lens', "extra": 'T.Any', "d": 'T.Any', "return": 'IO[Unit]'})  #283 (line in Coconut source)
    def _draw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
        if not _coconut_match_check_3:  #290 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #290 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("render" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("out" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("extra" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("m" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("render")  #290 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("out")  #290 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("opts")  #290 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("extra")  #290 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("m")  #290 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_match_temp_10  #290 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_11  #290 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_12  #290 (line in Coconut source)
                _coconut_match_set_name_extra = _coconut_match_temp_13  #290 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, IO):  #290 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_14  #290 (line in Coconut source)
                    if not _coconut_match_kwargs:  #290 (line in Coconut source)
                        _coconut_match_check_3 = True  #290 (line in Coconut source)
            if _coconut_match_check_3:  #290 (line in Coconut source)
                render = _coconut_match_set_name_render  #290 (line in Coconut source)
                out = _coconut_match_set_name_out  #290 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #290 (line in Coconut source)
                extra = _coconut_match_set_name_extra  #290 (line in Coconut source)
                m = _coconut_match_set_name_m  #290 (line in Coconut source)

                return _coconut_tail_call_of(m.__bind__)(_coconut_partial(_draw, render, out, opts, extra))  #290 (line in Coconut source)

        if not _coconut_match_check_3:  #291 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #291 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ("render" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("extra" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("ds" in _coconut_match_kwargs)):  #291 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_match_args[0]  #291 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("opts")  #291 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("extra")  #291 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("ds")  #291 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, DiagramMultiOpts):  #291 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_15  #291 (line in Coconut source)
                    _coconut_match_set_name_extra = _coconut_match_temp_16  #291 (line in Coconut source)
                    _coconut_match_set_name_ds = _coconut_match_temp_17  #291 (line in Coconut source)
                    if not _coconut_match_kwargs:  #291 (line in Coconut source)
                        _coconut_match_check_3 = True  #291 (line in Coconut source)
            if _coconut_match_check_3:  #291 (line in Coconut source)
                render = _coconut_match_set_name_render  #291 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #291 (line in Coconut source)
                extra = _coconut_match_set_name_extra  #291 (line in Coconut source)
                ds = _coconut_match_set_name_ds  #291 (line in Coconut source)

                return _coconut_tail_call_of(defaultMultiMainRender)(_coconut_partial(render, opts), extra, ds)  #291 (line in Coconut source)

        if not _coconut_match_check_3:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #292 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("render" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("out" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("opts" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("extra" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("a" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("render")  #292 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("out")  #292 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("opts")  #292 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("extra")  #292 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("a")  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, DiagramAnimOpts):  #292 (line in Coconut source)
                    _coconut_match_set_name_render = _coconut_match_temp_18  #292 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut_match_temp_19  #292 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_match_temp_20  #292 (line in Coconut source)
                    _coconut_match_set_name_extra = _coconut_match_temp_21  #292 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_22  #292 (line in Coconut source)
                    if not _coconut_match_kwargs:  #292 (line in Coconut source)
                        _coconut_match_check_3 = True  #292 (line in Coconut source)
            if _coconut_match_check_3:  #292 (line in Coconut source)
                render = _coconut_match_set_name_render  #292 (line in Coconut source)
                out = _coconut_match_set_name_out  #292 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #292 (line in Coconut source)
                extra = _coconut_match_set_name_extra  #292 (line in Coconut source)
                a = _coconut_match_set_name_a  #292 (line in Coconut source)

                return _coconut_tail_call_of(defaultAnimMainRender)(render, out, opts, extra, a)  #292 (line in Coconut source)

        if not _coconut_match_check_3:  #293 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #293 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("render" not in _coconut_match_kwargs) and ("opts" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("d" in _coconut_match_kwargs)):  #293 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_match_args[0]  #293 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[2]  #293 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("d")  #293 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_23  #293 (line in Coconut source)
                if not _coconut_match_kwargs:  #293 (line in Coconut source)
                    _coconut_match_check_3 = True  #293 (line in Coconut source)
            if _coconut_match_check_3:  #293 (line in Coconut source)
                render = _coconut_match_set_name_render  #293 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #293 (line in Coconut source)
                d = _coconut_match_set_name_d  #293 (line in Coconut source)

                return _coconut_tail_call_of(render)(opts, d)  #293 (line in Coconut source)



        if _coconut_match_check_3 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _draw[O]:', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




if TYPE_CHECKING:  #296 (line in Coconut source)
    _coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    def mainWithRender(options: Parser[_coconut_typevar_O_2], out: Lens, render: _coconut.typing.Callable[[_coconut_typevar_O_2, QDiagram], IO[Unit]], d: T.Any) -> IO[Unit]:  #296 (line in Coconut source)
        """
    -- (Haskell's Mainable, whose instances are each backend's) a program from
    --  the backend's options, where the name of the file is in them, and what
    --  draws a diagram
    """  #296 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #308 (line in Coconut source)
        if _coconut.is_instance(d, _coconut_case_instance_2):  #308 (line in Coconut source)
            m = d  #308 (line in Coconut source)
            return m.__bind__(_coconut_partial(mainWithRender, options, out, render))  #308 (line in Coconut source)
        func = d  #309 (line in Coconut source)
        if _inspect.isfunction(func):  #309 (line in Coconut source)
            result = unalias(T.get_type_hints(func).get("return"))  #310 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_draw(render, out, opts, extra, func(*args))) for [opts, extra, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #312 (line in Coconut source)
            else:  #311 (line in Coconut source)
                @_coconut_tco  #311 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #311 (line in Coconut source)
                def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
                    _coconut_match_check_4 = False  #311 (line in Coconut source)
                    if TYPE_CHECKING:  #311 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_sentinel  #311 (line in Coconut source)
                        _coconut_match_set_name_extra = _coconut_sentinel  #311 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_sentinel  #311 (line in Coconut source)
                        opts = _coconut_sentinel  #311 (line in Coconut source)
                        extra = _coconut_sentinel  #311 (line in Coconut source)
                        args = _coconut_sentinel  #311 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[0]  #311 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 3):  #311 (line in Coconut source)
                            _coconut_match_set_name_opts = _coconut_match_temp_24[0]  #311 (line in Coconut source)
                            _coconut_match_set_name_extra = _coconut_match_temp_24[1]  #311 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_24[2]  #311 (line in Coconut source)
                            if not _coconut_match_kwargs:  #311 (line in Coconut source)
                                _coconut_match_check_4 = True  #311 (line in Coconut source)
                    if _coconut_match_check_4:  #311 (line in Coconut source)
                        opts = _coconut_match_set_name_opts  #311 (line in Coconut source)
                        extra = _coconut_match_set_name_extra  #311 (line in Coconut source)
                        args = _coconut_match_set_name_args  #311 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #311 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((opts, extra, args),) => _draw(render, out, opts, extra, func(*args)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #311 (line in Coconut source)
                    if _coconut_match_check_4 is False:  #311 (line in Coconut source)
                        raise _coconut_FunctionMatchError('(def ((opts, extra, args),) => _draw(render, out, opts, extra, func(*args)))', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
                    return _coconut_tail_call_of(_draw)(render, out, opts, extra, func(*args))  #312 (line in Coconut source)

            return _options(liftA3((_coconut_comma_op), options, _extra(result), parser(func))).__bind__(  #311 (line in Coconut source)
                (((lambda _coconut_lambda_arg_0: ([(_draw(render, out, opts, extra, func(*args))) for [opts, extra, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #312 (line in Coconut source)
        _coconut_case_d_3 = _coconut_sentinel  #314 (line in Coconut source)
        if TYPE_CHECKING:  #317 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_draw(render, out, opts, extra, _coconut_case_d_3)) for [opts, extra] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #317 (line in Coconut source)
        else:  #317 (line in Coconut source)
            @_coconut_tco  #317 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #317 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #317 (line in Coconut source)
                _coconut_match_check_5 = False  #317 (line in Coconut source)
                if TYPE_CHECKING:  #317 (line in Coconut source)
                    _coconut_match_set_name_opts = _coconut_sentinel  #317 (line in Coconut source)
                    _coconut_match_set_name_extra = _coconut_sentinel  #317 (line in Coconut source)
                    opts = _coconut_sentinel  #317 (line in Coconut source)
                    extra = _coconut_sentinel  #317 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #317 (line in Coconut source)
                if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0]  #317 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #317 (line in Coconut source)
                        _coconut_match_set_name_opts = _coconut_match_temp_25[0]  #317 (line in Coconut source)
                        _coconut_match_set_name_extra = _coconut_match_temp_25[1]  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_5 = True  #317 (line in Coconut source)
                if _coconut_match_check_5:  #317 (line in Coconut source)
                    opts = _coconut_match_set_name_opts  #317 (line in Coconut source)
                    extra = _coconut_match_set_name_extra  #317 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #317 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((opts, extra),) => _draw(render, out, opts, extra, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #317 (line in Coconut source)
                if _coconut_match_check_5 is False:  #317 (line in Coconut source)
                    raise _coconut_FunctionMatchError('(def ((opts, extra),) => _draw(render, out, opts, extra, d))', _coconut_match_args, _coconut_match_kwargs)  #317 (line in Coconut source)
                return _coconut_tail_call_of(_draw)(render, out, opts, extra, _coconut_case_d_3)  #317 (line in Coconut source)

        return _options(liftA2((_coconut_comma_op), options, _extra(_coconut_case_d_3))).__bind__(  #314 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(_draw(render, out, opts, extra, _coconut_case_d_3)) for [opts, extra] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #315 (line in Coconut source)


else:  #296 (line in Coconut source)
    @_coconut_tco  #296 (line in Coconut source)
    @_coconut_match_params('0 options, out, render, d', {"out": 'Lens', "d": 'T.Any', "return": 'IO[Unit]'})  #301 (line in Coconut source)
    def mainWithRender(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)
        """
    -- (Haskell's Mainable, whose instances are each backend's) a program from
    --  the backend's options, where the name of the file is in them, and what
    --  draws a diagram
    """  #296 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #296 (line in Coconut source)
        if not _coconut_match_check_6:  #308 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #308 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("out" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("render" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("m" in _coconut_match_kwargs)):  #308 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #308 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("out")  #308 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("render")  #308 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("m")  #308 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_26  #308 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_27  #308 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_match_temp_28  #308 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, IO):  #308 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_29  #308 (line in Coconut source)
                    if not _coconut_match_kwargs:  #308 (line in Coconut source)
                        _coconut_match_check_6 = True  #308 (line in Coconut source)
            if _coconut_match_check_6:  #308 (line in Coconut source)
                options = _coconut_match_set_name_options  #308 (line in Coconut source)
                out = _coconut_match_set_name_out  #308 (line in Coconut source)
                render = _coconut_match_set_name_render  #308 (line in Coconut source)
                m = _coconut_match_set_name_m  #308 (line in Coconut source)

                return _coconut_tail_call_of(m.__bind__)(_coconut_partial(mainWithRender, options, out, render))  #308 (line in Coconut source)

        if not _coconut_match_check_6:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("out" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("render" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("func" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #309 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("out")  #309 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("render")  #309 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("func")  #309 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_30  #309 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_31  #309 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_match_temp_32  #309 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_33  #309 (line in Coconut source)
                if not _coconut_match_kwargs:  #309 (line in Coconut source)
                    _coconut_match_check_6 = True  #309 (line in Coconut source)
            if _coconut_match_check_6:  #309 (line in Coconut source)
                options = _coconut_match_set_name_options  #309 (line in Coconut source)
                out = _coconut_match_set_name_out  #309 (line in Coconut source)
                render = _coconut_match_set_name_render  #309 (line in Coconut source)
                func = _coconut_match_set_name_func  #309 (line in Coconut source)
                if _inspect.isfunction(func):  #309 (line in Coconut source)

                    result = unalias(T.get_type_hints(func).get("return"))  #310 (line in Coconut source)
                    if TYPE_CHECKING:  #311 (line in Coconut source)
                        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(_draw(render, out, opts, extra, func(*args))) for [opts, extra, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #312 (line in Coconut source)
                    else:  #311 (line in Coconut source)
                        @_coconut_tco  #311 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #311 (line in Coconut source)
                        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
                            _coconut_match_check_4 = False  #311 (line in Coconut source)
                            if TYPE_CHECKING:  #311 (line in Coconut source)
                                _coconut_match_set_name_opts = _coconut_sentinel  #311 (line in Coconut source)
                                _coconut_match_set_name_extra = _coconut_sentinel  #311 (line in Coconut source)
                                _coconut_match_set_name_args = _coconut_sentinel  #311 (line in Coconut source)
                                opts = _coconut_sentinel  #311 (line in Coconut source)
                                extra = _coconut_sentinel  #311 (line in Coconut source)
                                args = _coconut_sentinel  #311 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
                            if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_args[0]  #311 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 3):  #311 (line in Coconut source)
                                    _coconut_match_set_name_opts = _coconut_match_temp_24[0]  #311 (line in Coconut source)
                                    _coconut_match_set_name_extra = _coconut_match_temp_24[1]  #311 (line in Coconut source)
                                    _coconut_match_set_name_args = _coconut_match_temp_24[2]  #311 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #311 (line in Coconut source)
                                        _coconut_match_check_4 = True  #311 (line in Coconut source)
                            if _coconut_match_check_4:  #311 (line in Coconut source)
                                opts = _coconut_match_set_name_opts  #311 (line in Coconut source)
                                extra = _coconut_match_set_name_extra  #311 (line in Coconut source)
                                args = _coconut_match_set_name_args  #311 (line in Coconut source)
                            if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #311 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((opts, extra, args),) => _draw(render, out, opts, extra, func(*args)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #311 (line in Coconut source)
                            if _coconut_match_check_4 is False:  #311 (line in Coconut source)
                                raise _coconut_FunctionMatchError('(def ((opts, extra, args),) => _draw(render, out, opts, extra, func(*args)))', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
                            return _coconut_tail_call_of(_draw)(render, out, opts, extra, func(*args))  #312 (line in Coconut source)

                    return _coconut_tail_call_of(_options(liftA3((_coconut_comma_op), options, _extra(result), parser(func))).__bind__)(  #311 (line in Coconut source)
                        (((lambda _coconut_lambda_arg_0: ([(_draw(render, out, opts, extra, func(*args))) for [opts, extra, args] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #312 (line in Coconut source)
                else:  #309 (line in Coconut source)
                    _coconut_match_check_6 = False  #309 (line in Coconut source)

        if not _coconut_match_check_6:  #314 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #314 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("out" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("render" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("d" in _coconut_match_kwargs)):  #314 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #314 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("out")  #314 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("render")  #314 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("d")  #314 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_34  #314 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_35  #314 (line in Coconut source)
                _coconut_match_set_name_render = _coconut_match_temp_36  #314 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_37  #314 (line in Coconut source)
                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                    _coconut_match_check_6 = True  #314 (line in Coconut source)
            if _coconut_match_check_6:  #314 (line in Coconut source)
                options = _coconut_match_set_name_options  #314 (line in Coconut source)
                out = _coconut_match_set_name_out  #314 (line in Coconut source)
                render = _coconut_match_set_name_render  #314 (line in Coconut source)
                d = _coconut_match_set_name_d  #314 (line in Coconut source)

                if TYPE_CHECKING:  #317 (line in Coconut source)
                    _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(_draw(render, out, opts, extra, d)) for [opts, extra] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #317 (line in Coconut source)
                else:  #317 (line in Coconut source)
                    @_coconut_tco  #317 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #317 (line in Coconut source)
                    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #317 (line in Coconut source)
                        _coconut_match_check_5 = False  #317 (line in Coconut source)
                        if TYPE_CHECKING:  #317 (line in Coconut source)
                            _coconut_match_set_name_opts = _coconut_sentinel  #317 (line in Coconut source)
                            _coconut_match_set_name_extra = _coconut_sentinel  #317 (line in Coconut source)
                            opts = _coconut_sentinel  #317 (line in Coconut source)
                            extra = _coconut_sentinel  #317 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #317 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #317 (line in Coconut source)
                        if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_args[0]  #317 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 2):  #317 (line in Coconut source)
                                _coconut_match_set_name_opts = _coconut_match_temp_25[0]  #317 (line in Coconut source)
                                _coconut_match_set_name_extra = _coconut_match_temp_25[1]  #317 (line in Coconut source)
                                if not _coconut_match_kwargs:  #317 (line in Coconut source)
                                    _coconut_match_check_5 = True  #317 (line in Coconut source)
                        if _coconut_match_check_5:  #317 (line in Coconut source)
                            opts = _coconut_match_set_name_opts  #317 (line in Coconut source)
                            extra = _coconut_match_set_name_extra  #317 (line in Coconut source)
                        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #317 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((opts, extra),) => _draw(render, out, opts, extra, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #317 (line in Coconut source)
                        if _coconut_match_check_5 is False:  #317 (line in Coconut source)
                            raise _coconut_FunctionMatchError('(def ((opts, extra),) => _draw(render, out, opts, extra, d))', _coconut_match_args, _coconut_match_kwargs)  #317 (line in Coconut source)
                        return _coconut_tail_call_of(_draw)(render, out, opts, extra, d)  #317 (line in Coconut source)

                return _coconut_tail_call_of(_options(liftA2((_coconut_comma_op), options, _extra(d))).__bind__)(  #314 (line in Coconut source)
                    (((lambda _coconut_lambda_arg_0: ([(_draw(render, out, opts, extra, d)) for [opts, extra] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #315 (line in Coconut source)



        if _coconut_match_check_6 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mainWithRender[O]:', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




__all__ = [  #319 (line in Coconut source)
    "DiagramOpts",  #320 (line in Coconut source)
    "diagramOpts",  #321 (line in Coconut source)
    "width",  #322 (line in Coconut source)
    "height",  #323 (line in Coconut source)
    "output",  #324 (line in Coconut source)
    "DiagramMultiOpts",  #325 (line in Coconut source)
    "diagramMultiOpts",  #326 (line in Coconut source)
    "selection",  #327 (line in Coconut source)
    "list_",  #328 (line in Coconut source)
    "DiagramAnimOpts",  #329 (line in Coconut source)
    "diagramAnimOpts",  #330 (line in Coconut source)
    "fpu",  #331 (line in Coconut source)
    "parser",  #332 (line in Coconut source)
    "readHexColor",  #333 (line in Coconut source)
    "mainWithRender",  #334 (line in Coconut source)
    "defaultAnimMainRender",  #335 (line in Coconut source)
    "defaultMultiMainRender"]  #336 (line in Coconut source)
