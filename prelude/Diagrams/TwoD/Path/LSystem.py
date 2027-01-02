#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8c956eb4

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Diagrams/TwoD/Path/LSystem.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.TwoD.Path.LSystem (the diagrams-contrib package): Lindenmayer
systems, which rewrite symbols by rules, and tell a turtle what to do with
what comes out.

    getTurtleDiagram(dragon(10))

    bush = lSystem(4, 1/14 @@ turn, symbols("F"), {**rule("F", "F[+F]F[-F]F")})

The characters that symbols knows are

    F       draws a line                       f, G    moves without drawing
    +, -    turns left, or right               !       turns around
    [, ]    remembers a place, or goes back    ~       swaps left and right
    <, >    a wider pen, or a thinner one      (, )    larger angles, or smaller ones
    X, Y, Z, A, B, C                           nothing, for rules to replace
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)
import math as _math  #20 (line in Coconut source)

from prelude.base.deriving import deriving  #22 (line in Coconut source)
from prelude.base.deriving import Ord  #22 (line in Coconut source)
from prelude.base.types import error  #23 (line in Coconut source)
from prelude.Control.Monad.Reader import asks  #24 (line in Coconut source)
from prelude.Control.Monad.Reader import Reader  #24 (line in Coconut source)
from prelude.Control.Monad.Reader import runReader  #24 (line in Coconut source)
from prelude.Diagrams.Angle import Angle  #25 (line in Coconut source)
from prelude.Diagrams.Attributes import lineWidth  #26 (line in Coconut source)
from prelude.Diagrams.Attributes import ultraThick  #26 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #27 (line in Coconut source)
from prelude.Diagrams.Path import Path  #28 (line in Coconut source)
from prelude.Diagrams.TwoD.Combinators import vsep  #29 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle.Internal import forward  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle.Internal import getTurtleDiagram  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle.Internal import getTurtlePath  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle.Internal import penDown  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle.Internal import penUp  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle.Internal import setPenWidth  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle.Internal import startTurtle  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Path.Turtle.Internal import TurtleState  #30 (line in Coconut source)
from prelude.Diagrams.TwoD.Transform import scaleToX  #40 (line in Coconut source)


@deriving(Ord)  #43 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Symbol'))  #44 (line in Coconut source)
class _coconut_union_Symbol(_coconut.union_base):  #44 (line in Coconut source)
    """
    data Symbol n = F | G | Plus | Minus | Reverse | Flip | Push | Pop | X Int | Width n | Delta n
    """  #47 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    if TYPE_CHECKING:  #44 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[F], _coconut.typing.Type[G], _coconut.typing.Type[Plus], _coconut.typing.Type[Minus], _coconut.typing.Type[Reverse], _coconut.typing.Type[Flip], _coconut.typing.Type[Push], _coconut.typing.Type[Pop], _coconut.typing.Type[X], _coconut.typing.Type[Width], _coconut.typing.Type[Delta]], ...]]'  #44 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Symbol]]'  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        _coconut_union_variants = ('F', 'G', 'Plus', 'Minus', 'Reverse', 'Flip', 'Push', 'Pop', 'X', 'Width', 'Delta')  #44 (line in Coconut source)
class F(_coconut_union_Symbol, _coconut.collections.namedtuple("F", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class G(_coconut_union_Symbol, _coconut.collections.namedtuple("G", ()), _coconut.union_variant):  #49 (line in Coconut source)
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

class Plus(_coconut_union_Symbol, _coconut.collections.namedtuple("Plus", ()), _coconut.union_variant):  #50 (line in Coconut source)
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

class Minus(_coconut_union_Symbol, _coconut.collections.namedtuple("Minus", ()), _coconut.union_variant):  #51 (line in Coconut source)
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

class Reverse(_coconut_union_Symbol, _coconut.collections.namedtuple("Reverse", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class Flip(_coconut_union_Symbol, _coconut.collections.namedtuple("Flip", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class Push(_coconut_union_Symbol, _coconut.collections.namedtuple("Push", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class Pop(_coconut_union_Symbol, _coconut.collections.namedtuple("Pop", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class X(_coconut_union_Symbol, _coconut.NamedTuple("X", [("number", 'int')]), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('number',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        number: int  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #56 (line in Coconut source)
class Width(_coconut_union_Symbol, _coconut.NamedTuple("Width", [("by", 'float')]), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('by',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        by: float  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (by,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('by',))  #57 (line in Coconut source)
class Delta(_coconut_union_Symbol, _coconut.NamedTuple("Delta", [("by", 'float')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('by',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        by: float  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (by,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('by',))  #58 (line in Coconut source)


#: type Rules n = Map (Symbol n) [Symbol n]
if TYPE_CHECKING:  #44 (line in Coconut source)
    Symbol: _coconut.typing.TypeAlias = F | G | Plus | Minus | Reverse | Flip | Push | Pop | X | Width | Delta  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _coconut_union_Symbol.__union_variants__ = (F, G, Plus, Minus, Reverse, Flip, Push, Pop, X, Width, Delta)  #44 (line in Coconut source)
    _coconut_union_Symbol.__union__ = _coconut_union_Symbol  #44 (line in Coconut source)
    Symbol = _coconut_union_Symbol  #44 (line in Coconut source)

if TYPE_CHECKING:  #62 (line in Coconut source)
    Rules = _coconut.TypeAliasType("Rules", 'T.Mapping[Symbol, _coconut.typing.Sequence[Symbol]]')  # type: _coconut.typing.TypeAlias  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    Rules = _coconut_type_alias('Rules', 'T.Mapping[Symbol, _coconut.typing.Sequence[Symbol]]', _coconut.globals())  #62 (line in Coconut source)



class Environment(_coconut.NamedTuple("Environment", [("angleInc", 'Angle'), ("turtleStack", '_coconut.typing.Sequence[TurtleState]')])):  #65 (line in Coconut source)
    """
    data Environment n = Environment {angleInc :: Angle n, turtleStack :: [TurtleState n]}
    """  #68 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('angleInc', 'turtleStack')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        angleInc: Angle  #65 (line in Coconut source)
        turtleStack: _coconut.typing.Sequence[TurtleState]  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (angleInc, turtleStack,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    def __new__(cls, angleInc: Angle, turtleStack: _coconut.typing.Sequence[TurtleState]=()):  #65 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (angleInc, turtleStack))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #65 (line in Coconut source)
        _field_defaults = {"turtleStack": __new__.__defaults__[0]}  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('angleInc', 'turtleStack'))  #65 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def generations(rules: Rules, axiom: _coconut.typing.Sequence[Symbol]) -> _coconut.typing.Iterable[_coconut.typing.Sequence[Symbol]]:  #71 (line in Coconut source)
    """
    generations :: Rules n -> [Symbol n] -> [[Symbol n]]
    -- what the rules make from some symbols, over and over again
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(iterate)(  #76 (line in Coconut source)
        lambda xs: [y for x in xs for y in (rules[x] if x in rules else (x,))], list(axiom))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generations)  #71 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def lSystemR(xs: _coconut.typing.Iterable[Symbol]) -> Reader[Environment, TurtleState]:  #81 (line in Coconut source)
    """
    lSystemR :: [Symbol n] -> Reader (Environment n) (TurtleState n)
    -- what a turtle does for some symbols
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(asks)(lambda env: reduce(_follow, xs, (startTurtle, env))[0])  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lSystemR)  #81 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    def _follow(at: (_coconut.typing.Tuple[TurtleState, Environment]), x: Symbol) -> (_coconut.typing.Tuple[TurtleState, Environment]):  #89 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((at,)))  #91 (line in Coconut source)
        _coconut_case_item_0 = at  #91 (line in Coconut source)
        if _coconut.isinstance(x, F) and _coconut.bool():  #91 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #91 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #91 (line in Coconut source)
            _coconut_case_t_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #91 (line in Coconut source)
            _coconut_case_env_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #91 (line in Coconut source)
            return (forward(1, penDown(_coconut_case_t_0)), _coconut_case_env_0)  #91 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((at,)))  #92 (line in Coconut source)
        _coconut_case_item_1 = at  #92 (line in Coconut source)
        if _coconut.isinstance(x, G) and _coconut.bool():  #92 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #92 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #92 (line in Coconut source)
            _coconut_case_t_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
            _coconut_case_env_1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
            return (forward(1, penUp(_coconut_case_t_1)), _coconut_case_env_1)  #92 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((at,)))  #93 (line in Coconut source)
        _coconut_case_item_2 = at  #93 (line in Coconut source)
        if _coconut.isinstance(x, Plus) and _coconut.bool():  #93 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #93 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #93 (line in Coconut source)
            _coconut_case_t_2 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #93 (line in Coconut source)
            _coconut_case_env_2 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #93 (line in Coconut source)
            return (_coconut_case_t_2._replace(heading=_coconut_case_t_2.heading + _coconut_case_env_2.angleInc), _coconut_case_env_2)  #93 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((at,)))  #94 (line in Coconut source)
        _coconut_case_item_3 = at  #94 (line in Coconut source)
        if _coconut.isinstance(x, Minus) and _coconut.bool():  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #94 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #94 (line in Coconut source)
            _coconut_case_t_3 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
            _coconut_case_env_3 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
            return (_coconut_case_t_3._replace(heading=_coconut_case_t_3.heading - _coconut_case_env_3.angleInc), _coconut_case_env_3)  #94 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((at,)))  #95 (line in Coconut source)
        _coconut_case_item_4 = at  #95 (line in Coconut source)
        if _coconut.isinstance(x, Reverse) and _coconut.bool():  #95 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #95 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #95 (line in Coconut source)
            _coconut_case_t_4 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
            _coconut_case_env_4 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #95 (line in Coconut source)
            return (_coconut_case_t_4._replace(heading=_coconut_case_t_4.heading + Angle(_math.pi)), _coconut_case_env_4)  #95 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((at,)))  #96 (line in Coconut source)
        _coconut_case_item_5 = at  #96 (line in Coconut source)
        if _coconut.isinstance(x, Flip) and _coconut.bool():  #96 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #96 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #96 (line in Coconut source)
            _coconut_case_t_5 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)
            _coconut_case_env_5 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #96 (line in Coconut source)
            return (_coconut_case_t_5, _with_angle(-1, _coconut_case_env_5))  #96 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((at,)))  #97 (line in Coconut source)
        _coconut_case_item_6 = at  #97 (line in Coconut source)
        if _coconut.isinstance(x, Push) and _coconut.bool():  #97 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #97 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #97 (line in Coconut source)
            _coconut_case_t_6 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #97 (line in Coconut source)
            _coconut_case_env_6 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #97 (line in Coconut source)
            return (_coconut_case_t_6, _coconut_case_env_6._replace(turtleStack=(penUp(_coconut_case_t_6), *_coconut_case_env_6.turtleStack)))  #97 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((at,)))  #98 (line in Coconut source)
        _coconut_case_item_7 = at  #98 (line in Coconut source)
        if _coconut.isinstance(x, Pop) and _coconut.bool():  #98 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #98 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #98 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[1]  # pyright: ignore[reportGeneralTypeIssues]  #98 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Environment)  #98 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8.turtleStack, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8.turtleStack, (_coconut.str, _coconut.bytes))  #98 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8.turtleStack) >= 1  #98 (line in Coconut source)
            _coconut_case_t_7 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #98 (line in Coconut source)
            angle = _coconut_case_item_8.angleInc  #98 (line in Coconut source)
            old = _coconut_case_item_8.turtleStack[0]  # pyright: ignore[reportGeneralTypeIssues]  #98 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_8.turtleStack)[1:]  #99 (line in Coconut source)
            return (old._replace(currTrail=_coconut_case_t_7.currTrail, paths=_coconut_case_t_7.paths),  #99 (line in Coconut source)
                Environment(angle, tuple(rest)))  #100 (line in Coconut source)
        if _coconut.isinstance(x, Pop):  #102 (line in Coconut source)
            return error("Nothing to pop")  #102 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((at,)))  #103 (line in Coconut source)
        _coconut_case_item_9 = at  #103 (line in Coconut source)
        if _coconut.isinstance(x, Width) and _coconut.bool():  #103 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence)  #103 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 2  #103 (line in Coconut source)
            _coconut_case_t_8 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
            _coconut_case_env_7 = _coconut_case_item_9[1]  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
            w = x.by  #103 (line in Coconut source)
            return (setPenWidth(_coconut_case_t_8.currPenStyle.penWidth * (1 + w), _coconut_case_t_8), _coconut_case_env_7)  #103 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((at,)))  #104 (line in Coconut source)
        _coconut_case_item_10 = at  #104 (line in Coconut source)
        if _coconut.isinstance(x, Delta) and _coconut.bool():  #104 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence)  #104 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #104 (line in Coconut source)
            _coconut_case_t_9 = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            _coconut_case_env_8 = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            d = x.by  #104 (line in Coconut source)
            return (_coconut_case_t_9, _with_angle(1 + d, _coconut_case_env_8))  #104 (line in Coconut source)
        if _coconut.isinstance(x, X):  #105 (line in Coconut source)
            return at  #105 (line in Coconut source)


        raise _coconut.NotImplementedError  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    @_coconut_tco  #89 (line in Coconut source)
    @_coconut_match_params('2 at, x', {"at": '(_coconut.typing.Tuple[TurtleState, Environment])', "x": 'Symbol', "return": '(_coconut.typing.Tuple[TurtleState, Environment])'})  #89 (line in Coconut source)
    def _follow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #89 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #89 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #89 (line in Coconut source)
        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if not TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #91 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #91 (line in Coconut source)
                if _coconut_match_args_len == 2:  #91 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #91 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #91 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut.isinstance(_coconut_match_temp_1, F)):  #91 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_0[0]  #91 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_0[1]  #91 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_1, F, 'F', 0)  #91 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #91 (line in Coconut source)
                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                _coconut_match_check_0 = True  #91 (line in Coconut source)
                if _coconut_match_check_0:  #91 (line in Coconut source)
                    t = _coconut_match_set_name_t  #91 (line in Coconut source)
                    env = _coconut_match_set_name_env  #91 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #91 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((t, env), F())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)

                    return (forward(1, penDown(t)), env)  #91 (line in Coconut source)

        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #92 (line in Coconut source)
                if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #92 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #92 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2) and (_coconut.isinstance(_coconut_match_temp_4, G)):  #92 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_3[0]  #92 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_3[1]  #92 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, G, 'G', 0)  #92 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)
                if _coconut_match_check_0:  #92 (line in Coconut source)
                    t = _coconut_match_set_name_t  #92 (line in Coconut source)
                    env = _coconut_match_set_name_env  #92 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #92 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((t, env), G())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)

                    return (forward(1, penUp(t)), env)  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #93 (line in Coconut source)
                if _coconut_match_args_len == 2:  #93 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #93 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1]  #93 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2) and (_coconut.isinstance(_coconut_match_temp_7, Plus)):  #93 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_6[0]  #93 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_6[1]  #93 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, Plus, 'Plus', 0)  #93 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)
                if _coconut_match_check_0:  #93 (line in Coconut source)
                    t = _coconut_match_set_name_t  #93 (line in Coconut source)
                    env = _coconut_match_set_name_env  #93 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #93 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((t, env), Plus())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #93 (line in Coconut source)

                    return (t._replace(heading=t.heading + env.angleInc), env)  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #94 (line in Coconut source)
                if _coconut_match_args_len == 2:  #94 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #94 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #94 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2) and (_coconut.isinstance(_coconut_match_temp_10, Minus)):  #94 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_9[0]  #94 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_9[1]  #94 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, Minus, 'Minus', 0)  #94 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_0 = True  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    t = _coconut_match_set_name_t  #94 (line in Coconut source)
                    env = _coconut_match_set_name_env  #94 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #94 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((t, env), Minus())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)

                    return (t._replace(heading=t.heading - env.angleInc), env)  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #95 (line in Coconut source)
                if _coconut_match_args_len == 2:  #95 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #95 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #95 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2) and (_coconut.isinstance(_coconut_match_temp_13, Reverse)):  #95 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_12[0]  #95 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_12[1]  #95 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_13, Reverse, 'Reverse', 0)  #95 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_0 = True  #95 (line in Coconut source)
                if _coconut_match_check_0:  #95 (line in Coconut source)
                    t = _coconut_match_set_name_t  #95 (line in Coconut source)
                    env = _coconut_match_set_name_env  #95 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #95 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((t, env), Reverse())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)

                    return (t._replace(heading=t.heading + Angle(_math.pi)), env)  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #96 (line in Coconut source)
                if _coconut_match_args_len == 2:  #96 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #96 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1]  #96 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2) and (_coconut.isinstance(_coconut_match_temp_16, Flip)):  #96 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_15[0]  #96 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_15[1]  #96 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, Flip, 'Flip', 0)  #96 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #96 (line in Coconut source)
                            if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)
                    t = _coconut_match_set_name_t  #96 (line in Coconut source)
                    env = _coconut_match_set_name_env  #96 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #96 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((t, env), Flip())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)

                    return (t, _with_angle(-1, env))  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #97 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #97 (line in Coconut source)
                if _coconut_match_args_len == 2:  #97 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #97 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #97 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2) and (_coconut.isinstance(_coconut_match_temp_19, Push)):  #97 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_18[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_18[1]  #97 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, Push, 'Push', 0)  #97 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #97 (line in Coconut source)
                            if not _coconut_match_kwargs:  #97 (line in Coconut source)
                                _coconut_match_check_0 = True  #97 (line in Coconut source)
                if _coconut_match_check_0:  #97 (line in Coconut source)
                    t = _coconut_match_set_name_t  #97 (line in Coconut source)
                    env = _coconut_match_set_name_env  #97 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #97 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((t, env), Push())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)

                    return (t, env._replace(turtleStack=(penUp(t), *env.turtleStack)))  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #98 (line in Coconut source)
                if _coconut_match_args_len == 2:  #98 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #98 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #98 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2) and (_coconut.isinstance(_coconut_match_temp_22, Pop)):  #98 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_21[0]  #98 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_21[1]  #98 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_22, Pop, 'Pop', 0)  #98 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_23, Environment)) and (_coconut_match_temp_24 is not None):  #98 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Environment and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, Environment, 'Environment', 2)  #98 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #98 (line in Coconut source)
                                _coconut_match_set_name_angle = _coconut_match_temp_25[0]  #98 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_temp_25[1]  #98 (line in Coconut source)
                                if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_26) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0)):  #98 (line in Coconut source)
                                    _coconut_match_temp_27 = _coconut.list(_coconut_match_temp_26) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_26) is not _coconut.list else _coconut_match_temp_26  #98 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_27) >= 1:  #98 (line in Coconut source)
                                        _coconut_match_set_name_old = _coconut_match_temp_27[0]  #98 (line in Coconut source)
                                        _coconut_match_temp_28 = _coconut_match_temp_27[1:]  #98 (line in Coconut source)
                                        _coconut_match_set_name_rest = _coconut_match_temp_28  #98 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                            _coconut_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)
                    t = _coconut_match_set_name_t  #98 (line in Coconut source)
                    angle = _coconut_match_set_name_angle  #98 (line in Coconut source)
                    old = _coconut_match_set_name_old  #98 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #98 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types))):  #98 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((t, Environment(angle, (old, *rest))), Pop())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #98 (line in Coconut source)

                    return (old._replace(currTrail=t.currTrail, paths=t.paths),  #99 (line in Coconut source)
                        Environment(angle, tuple(rest)))  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            if _coconut_match_args_len == 2:  #102 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #102 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Pop):  #102 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, Pop, 'Pop', 0)  #102 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)

                return _coconut_tail_call_of(error)("Nothing to pop")  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if not TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #103 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #103 (line in Coconut source)
                if _coconut_match_args_len == 2:  #103 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #103 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  #103 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2) and (_coconut.isinstance(_coconut_match_temp_32, Width)):  #103 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_31[0]  #103 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_31[1]  #103 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, Width, 'Width', 1)  #103 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #103 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_33[0]  #103 (line in Coconut source)
                            if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                _coconut_match_check_0 = True  #103 (line in Coconut source)
                if _coconut_match_check_0:  #103 (line in Coconut source)
                    t = _coconut_match_set_name_t  #103 (line in Coconut source)
                    env = _coconut_match_set_name_env  #103 (line in Coconut source)
                    w = _coconut_match_set_name_w  #103 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #103 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((t, env), Width(w))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #103 (line in Coconut source)

                    return (setPenWidth(t.currPenStyle.penWidth * (1 + w), t), env)  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #104 (line in Coconut source)
                if _coconut_match_args_len == 2:  #104 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0]  #104 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #104 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 2) and (_coconut.isinstance(_coconut_match_temp_35, Delta)):  #104 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_34[0]  #104 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_34[1]  #104 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_match_temp_35, Delta, 'Delta', 1)  #104 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #104 (line in Coconut source)
                            _coconut_match_set_name_d = _coconut_match_temp_36[0]  #104 (line in Coconut source)
                            if not _coconut_match_kwargs:  #104 (line in Coconut source)
                                _coconut_match_check_0 = True  #104 (line in Coconut source)
                if _coconut_match_check_0:  #104 (line in Coconut source)
                    t = _coconut_match_set_name_t  #104 (line in Coconut source)
                    env = _coconut_match_set_name_env  #104 (line in Coconut source)
                    d = _coconut_match_set_name_d  #104 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types)):  #104 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((t, env), Delta(d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)

                    return (t, _with_angle(1 + d, env))  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("at" not in _coconut_match_kwargs):  #105 (line in Coconut source)
                _coconut_match_set_name_at = _coconut_match_args[0]  #105 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1]  #105 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, X):  #105 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_37, X, 'X', 1)  #105 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #105 (line in Coconut source)
                        if not _coconut_match_kwargs:  #105 (line in Coconut source)
                            _coconut_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_match_check_0:  #105 (line in Coconut source)
                at = _coconut_match_set_name_at  #105 (line in Coconut source)

                return at  #105 (line in Coconut source)



        if _coconut_match_check_0 is False:  #89 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _follow', _coconut_match_args, _coconut_match_kwargs)  #89 (line in Coconut source)




@_coconut_tco  #108 (line in Coconut source)
def _with_angle(by: float, env: Environment) -> Environment:  #108 (line in Coconut source)
    return _coconut_tail_call_of(env._replace)(angleInc=env.angleInc * by)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_angle)  #108 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def lSystem(n: int, delta: Angle, axiom: _coconut.typing.Sequence[Symbol], rules: Rules) -> TurtleState:  #112 (line in Coconut source)
    """
    lSystem :: Int -> Angle n -> [Symbol n] -> Rules n -> TurtleState n
    -- the n-th generation, where the angle is how far the turtle turns
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(runReader)(lSystemR(_coconut_iter_getitem(generations(rules, axiom), n)), Environment(delta))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lSystem)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def lSystemPath(n: int, delta: Angle, axiom: _coconut.typing.Sequence[Symbol], rules: Rules) -> Path:  #120 (line in Coconut source)
    """
    lSystemPath :: Int -> Angle n -> [Symbol n] -> Rules n -> Path V2 n
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(getTurtlePath)(lSystem(n, delta, axiom, rules))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lSystemPath)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def lSystemDiagram(n: int, delta: Angle, axiom: _coconut.typing.Sequence[Symbol], rules: Rules) -> QDiagram:  #127 (line in Coconut source)
    """
    lSystemDiagram :: Int -> Angle n -> [Symbol n] -> Rules n -> QDiagram b V2 n Any
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(getTurtleDiagram)(lSystem(n, delta, axiom, rules))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lSystemDiagram)  #127 (line in Coconut source)


_SYMBOLS: T.Mapping[str, Symbol] = frozendict({  #134 (line in Coconut source)
    "F": F(),  #135 (line in Coconut source)
    "G": G(),  #136 (line in Coconut source)
    "f": G(),  #137 (line in Coconut source)
    "+": Plus(),  #138 (line in Coconut source)
    "-": Minus(),  #139 (line in Coconut source)
    "!": Reverse(),  #140 (line in Coconut source)
    "~": Flip(),  #141 (line in Coconut source)
    "[": Push(),  #142 (line in Coconut source)
    "]": Pop(),  #143 (line in Coconut source)
    "X": X(0),  #144 (line in Coconut source)
    "Y": X(1),  #145 (line in Coconut source)
    "Z": X(2),  #146 (line in Coconut source)
    "A": X(3),  #147 (line in Coconut source)
    "B": X(4),  #148 (line in Coconut source)
    "C": X(5),  #149 (line in Coconut source)
    "<": Width(0.1),  #150 (line in Coconut source)
    ">": Width(-0.1),  #151 (line in Coconut source)
    "(": Delta(0.1),  #152 (line in Coconut source)
    ")": Delta(-0.1)})  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def symbol(c: str) -> Symbol:  #157 (line in Coconut source)
    """
    symbol :: Char -> Symbol n
    """  #160 (line in Coconut source)
    if c in _SYMBOLS:  #161 (line in Coconut source)
        return _SYMBOLS[c]  #161 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Invalid character {c}")  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol)  #157 (line in Coconut source)


def symbols(s: str) -> T.List[Symbol]:  #164 (line in Coconut source)
    """
    symbols :: String -> [Symbol n]
    """  #167 (line in Coconut source)
    return (list)(map(symbol, s))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbols)  #164 (line in Coconut source)


def rule(c: str, s: str) -> (_coconut.typing.Tuple[Symbol, T.List[Symbol]]):  #171 (line in Coconut source)
    """
    rule :: Char -> String -> (Symbol n, [Symbol n])
    -- dict makes Rules from some of these
    """  #175 (line in Coconut source)
    return (symbol(c), symbols(s))  #176 (line in Coconut source)


# some of them, each a function of how many generations there are:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rule)  #171 (line in Coconut source)


def _system(degrees: float, axiom: str, **rules: str) -> _coconut.typing.Callable[[int], TurtleState]:  #182 (line in Coconut source)
    return _coconut_complex_partial(lSystem, {1:  #183 (line in Coconut source)
        Angle(_math.radians(degrees)), 2:  #185 (line in Coconut source)
        symbols(axiom), 3:  #186 (line in Coconut source)
        dict((rule(c, s) for c, s in rules.items()))}, 4, ())  #187 (line in Coconut source)


#: sierpinski, dragon, hexGosper, kochIsland, kochLake :: Int -> TurtleState n
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_system)  #182 (line in Coconut source)


sierpinski = _system(60, "FX", F="Z", X="+FY-FX-FY+", Y="-FX+FY+FX-")  #192 (line in Coconut source)
dragon = _system(90, "FX", F="Z", X="FX+FY+", Y="-FX-FY")  #193 (line in Coconut source)
hexGosper = _system(  #194 (line in Coconut source)
    60, "FX", F="Z", X="FX+FY++FY-FX--FXFX-FY+", Y="-FX+FYFY++FY+FX--FX-FY")  #195 (line in Coconut source)
kochIsland = _system(90, "F-F-F-F", F="F-F+F+FF-F-F+F")  #197 (line in Coconut source)
kochLake = _system(  #198 (line in Coconut source)
    90, "F+F+F+F", F="F+f-FF+F+FF+Ff+FF-f+FF-F-FF-Ff-FFF", f="ffffff")  #199 (line in Coconut source)

#: koch1, koch2, koch3, koch4, koch5, koch6 :: Int -> TurtleState n
koch1 = _system(90, "F-F-F-F", F="FF-F-F-F-F-F+F")  #203 (line in Coconut source)
koch2 = _system(90, "F-F-F-F", F="FF-F-F-F-FF")  #204 (line in Coconut source)
koch3 = _system(90, "F-F-F-F", F="FF-F+F-F-FF")  #205 (line in Coconut source)
koch4 = _system(90, "F-F-F-F", F="FF-F--F-F")  #206 (line in Coconut source)
koch5 = _system(90, "F-F-F-F", F="F-FF--F-F")  #207 (line in Coconut source)
koch6 = _system(90, "F-F-F-F", F="F-F+F-F-F")  #208 (line in Coconut source)

#: tree1, tree2, tree3, tree4, tree5, tree6 :: Int -> TurtleState n
tree1 = _system(360 / 14, "F", F="F[+F]F[-F]F")  #211 (line in Coconut source)
tree2 = _system(360 / 18, "F", F="F[+>>>F]F[->>>F][>>>F]")  #212 (line in Coconut source)
tree3 = _system(360 / 16, "F", F="FF-[->F+>F+>F]+[+>F->F->F]")  #213 (line in Coconut source)
tree4 = _system(360 / 18, "X", X="F>>[+X]F>>[-X]+X", F="FF")  #214 (line in Coconut source)
tree5 = _system(360 / 14, "X", X="F[+>>X][->>X]F>X", F="FF")  #215 (line in Coconut source)
tree6 = _system(360 / 16, "X", X="F-[[>>X]+X]+F[+F>>X]-X", F="FF")  #216 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def cantor(n: int) -> QDiagram:  #219 (line in Coconut source)
    """
    cantor :: Int -> QDiagram b V2 n Any
    -- the first n steps to Cantor's set, below each other
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(vsep)(0.05,  #224 (line in Coconut source)
            [(scaleToX)(1, (lineWidth)(ultraThick, getTurtleDiagram(_dust(i))))  #227 (line in Coconut source)
            for i in range(n + 1)])  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cantor)  #219 (line in Coconut source)


_dust = _system(0, "F", F="FfF", f="fff")  #233 (line in Coconut source)


__all__ = [  #236 (line in Coconut source)
    "cantor",  #237 (line in Coconut source)
    "Delta",  #238 (line in Coconut source)
    "dragon",  #239 (line in Coconut source)
    "Environment",  #240 (line in Coconut source)
    "F",  #241 (line in Coconut source)
    "Flip",  #242 (line in Coconut source)
    "G",  #243 (line in Coconut source)
    "generations",  #244 (line in Coconut source)
    "getTurtleDiagram",  #245 (line in Coconut source)
    "getTurtlePath",  #246 (line in Coconut source)
    "hexGosper",  #247 (line in Coconut source)
    "koch1",  #248 (line in Coconut source)
    "koch2",  #249 (line in Coconut source)
    "koch3",  #250 (line in Coconut source)
    "koch4",  #251 (line in Coconut source)
    "koch5",  #252 (line in Coconut source)
    "koch6",  #253 (line in Coconut source)
    "kochIsland",  #254 (line in Coconut source)
    "kochLake",  #255 (line in Coconut source)
    "lSystem",  #256 (line in Coconut source)
    "lSystemDiagram",  #257 (line in Coconut source)
    "lSystemPath",  #258 (line in Coconut source)
    "lSystemR",  #259 (line in Coconut source)
    "Minus",  #260 (line in Coconut source)
    "Plus",  #261 (line in Coconut source)
    "Pop",  #262 (line in Coconut source)
    "Push",  #263 (line in Coconut source)
    "Reverse",  #264 (line in Coconut source)
    "rule",  #265 (line in Coconut source)
    "Rules",  #266 (line in Coconut source)
    "sierpinski",  #267 (line in Coconut source)
    "symbol",  #268 (line in Coconut source)
    "Symbol",  #269 (line in Coconut source)
    "symbols",  #270 (line in Coconut source)
    "tree1",  #271 (line in Coconut source)
    "tree2",  #272 (line in Coconut source)
    "tree3",  #273 (line in Coconut source)
    "tree4",  #274 (line in Coconut source)
    "tree5",  #275 (line in Coconut source)
    "tree6",  #276 (line in Coconut source)
    "TurtleState",  #277 (line in Coconut source)
    "Width",  #278 (line in Coconut source)
    "X"]  #279 (line in Coconut source)
