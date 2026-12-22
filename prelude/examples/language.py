#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x90455a26

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../prelude-source/examples/language.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A small functional language, with a parser written with Megaparsec and an
evaluator in a stack of monads: the variables are read, the steps are counted,
and there can be an error.

    python -m prelude.examples.language "let double = \\x -> x * 2 in double (double 5)"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import sys  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude import *  # NOQA (everything in the Prelude)  #12 (line in Coconut source)
from prelude import _coconut_op_U3c_U24_U3e  #13 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #13 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #13 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #13 (line in Coconut source)
from prelude import _coconut_op_U3c_U24  #13 (line in Coconut source)
from prelude.base.io import unsafePerformIO  #14 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import InfixL  #15 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import InfixN  #15 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import makeExprParser  #15 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #16 (line in Coconut source)
from prelude.Control.Monad.RWS import RWST  #17 (line in Coconut source)
from prelude.Control.Monad.RWS import ask  #17 (line in Coconut source)
from prelude.Control.Monad.RWS import local  #17 (line in Coconut source)
from prelude.Control.Monad.RWS import modify  #17 (line in Coconut source)
from prelude.Control.Monad.RWS import runRWST  #17 (line in Coconut source)
from prelude.Data.Char import isAlpha  #18 (line in Coconut source)
from prelude.Data import Map  #19 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #20 (line in Coconut source)
from prelude.Text.Megaparsec import between  #20 (line in Coconut source)
from prelude.Text.Megaparsec import eof as end  #20 (line in Coconut source)
from prelude.Text.Megaparsec import errorBundlePretty  #20 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #20 (line in Coconut source)
from prelude.Text.Megaparsec import notFollowedBy  #20 (line in Coconut source)
from prelude.Text.Megaparsec import parse  #20 (line in Coconut source)
from prelude.Text.Megaparsec import some  #20 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #20 (line in Coconut source)
from prelude.Text.Megaparsec import try_ as attempt  #20 (line in Coconut source)
from prelude.Text.Megaparsec import _coconut_op_U3c_U3f_U3e  #23 (line in Coconut source)
from prelude.Text.Megaparsec.Char import alphaNumChar  #24 (line in Coconut source)
from prelude.Text.Megaparsec.Char import space1  #24 (line in Coconut source)
from prelude.Text.Megaparsec.Char import string  #24 (line in Coconut source)
import prelude.Text.Megaparsec.Char.Lexer as L  #25 (line in Coconut source)


class _coconut_union_Expr(_coconut.union_base):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Lit], _coconut.typing.Type[Var], _coconut.typing.Type[Lam], _coconut.typing.Type[App], _coconut.typing.Type[Op], _coconut.typing.Type[If], _coconut.typing.Type[Let]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Expr]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Lit', 'Var', 'Lam', 'App', 'Op', 'If', 'Let')  #28 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Expr'))(_coconut_union_Expr)  #28 (line in Coconut source)
class Lit(_coconut_union_Expr, _coconut.typing.NamedTuple("Lit", [("value", 'int')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('value',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        value: int  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #29 (line in Coconut source)
class Var(_coconut_union_Expr, _coconut.typing.NamedTuple("Var", [("name", 'str')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('name',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        name: str  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #30 (line in Coconut source)
class Lam(_coconut_union_Expr, _coconut.typing.NamedTuple("Lam", [("param", 'str'), ("body", 'Expr')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('param', 'body')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        param: str  #31 (line in Coconut source)
        body: Expr  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (param, body,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('param', 'body'))  #31 (line in Coconut source)
class App(_coconut_union_Expr, _coconut.typing.NamedTuple("App", [("func", 'Expr'), ("arg", 'Expr')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        func: Expr  #32 (line in Coconut source)
        arg: Expr  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #32 (line in Coconut source)
class Op(_coconut_union_Expr, _coconut.typing.NamedTuple("Op", [("op", 'str'), ("left", 'Expr'), ("right", 'Expr')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('op', 'left', 'right')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        op: str  #33 (line in Coconut source)
        left: Expr  #33 (line in Coconut source)
        right: Expr  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, left, right,) = _coconut.data_field_getters(3)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'left', 'right'))  #33 (line in Coconut source)
class If(_coconut_union_Expr, _coconut.typing.NamedTuple("If", [("cond", 'Expr'), ("yes", 'Expr'), ("no", 'Expr')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('cond', 'yes', 'no')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        cond: Expr  #34 (line in Coconut source)
        yes: Expr  #34 (line in Coconut source)
        no: Expr  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cond, yes, no,) = _coconut.data_field_getters(3)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cond', 'yes', 'no'))  #34 (line in Coconut source)
class Let(_coconut_union_Expr, _coconut.typing.NamedTuple("Let", [("name", 'str'), ("value", 'Expr'), ("body", 'Expr')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('name', 'value', 'body')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        name: str  #35 (line in Coconut source)
        value: Expr  #35 (line in Coconut source)
        body: Expr  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, value, body,) = _coconut.data_field_getters(3)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'value', 'body'))  #35 (line in Coconut source)


# Parsing

if TYPE_CHECKING:  #28 (line in Coconut source)
    Expr = Lit | Var | Lam | App | Op | If | Let  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_Expr.__union_variants__ = (Lit, Var, Lam, App, Op, If, Let)  #28 (line in Coconut source)
    _coconut_union_Expr.__union__ = _coconut_union_Expr  #28 (line in Coconut source)
    Expr = _coconut_union_Expr  #28 (line in Coconut source)

sc = L.space(space1, L.skipLineComment("--"), L.skipBlockComment("{-", "-}"))  #40 (line in Coconut source)
symbol = _coconut_partial(L.symbol, sc)  #41 (line in Coconut source)
lexeme = _coconut_partial(L.lexeme, sc)  #42 (line in Coconut source)
parens = _coconut_partial(between, symbol("("), symbol(")"))  #43 (line in Coconut source)

keywords = {"let", "in", "if", "then", "else"}  #45 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def keyword(word: str) -> Parsec[str]:  #47 (line in Coconut source)
    return _coconut_tail_call_of(lexeme)(attempt((_coconut_op_U3c_U2a)(string(word), notFollowedBy(alphaNumChar))))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keyword)  #47 (line in Coconut source)


@do  #50 (line in Coconut source)
async def name() -> Parsec[str]:  #51 (line in Coconut source)
    word = await takeWhile1P(Just("letter"), isAlpha)  #52 (line in Coconut source)
    if word in keywords:  #53 (line in Coconut source)
        return fail("keyword {_coconut_format_0} cannot be a variable".format(_coconut_format_0=(word)))  #54 (line in Coconut source)
    return pure(word)  #55 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(name)  #50 (line in Coconut source)


identifier = (_coconut_op_U3c_U3f_U3e)(lexeme(attempt(name())), "variable")  #58 (line in Coconut source)


@lazy  #61 (line in Coconut source)
@do  #62 (line in Coconut source)
async def expr() -> Parsec[Expr]:  #63 (line in Coconut source)
    return (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(letIn, ifThenElse), lam), operators)  #64 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(expr)  #61 (line in Coconut source)


@do  #67 (line in Coconut source)
async def let_() -> Parsec[Expr]:  #68 (line in Coconut source)
    x = await ((_coconut_op_U2a_U3e)(keyword("let"), identifier))  #69 (line in Coconut source)
    value = await ((_coconut_op_U2a_U3e)(symbol("="), expr))  #70 (line in Coconut source)
    body = await ((_coconut_op_U2a_U3e)(keyword("in"), expr))  #71 (line in Coconut source)
    return pure(Let(x, value, body))  #72 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(let_)  #67 (line in Coconut source)


@do  #75 (line in Coconut source)
async def if_() -> Parsec[Expr]:  #76 (line in Coconut source)
    cond = await ((_coconut_op_U2a_U3e)(keyword("if"), expr))  #77 (line in Coconut source)
    yes = await ((_coconut_op_U2a_U3e)(keyword("then"), expr))  #78 (line in Coconut source)
    no = await ((_coconut_op_U2a_U3e)(keyword("else"), expr))  #79 (line in Coconut source)
    return pure(If(cond, yes, no))  #80 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(if_)  #75 (line in Coconut source)


@do  #83 (line in Coconut source)
async def lam_() -> Parsec[Expr]:  #84 (line in Coconut source)
    params = await ((_coconut_op_U2a_U3e)(symbol("\\"), some(identifier)))  #85 (line in Coconut source)
    body = await ((_coconut_op_U2a_U3e)(symbol("->"), expr))  #86 (line in Coconut source)
    return pure(foldr(Lam, body, params))  #87 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(lam_)  #83 (line in Coconut source)


letIn, ifThenElse, lam = let_(), if_(), lam_()  #90 (line in Coconut source)

atom = (_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(parens(expr), ((_coconut_op_U3c_U24_U3e)(Lit, lexeme(L.decimal)))), ((_coconut_op_U3c_U24_U3e)(Var, identifier)))  #92 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def binary(op: str):  #94 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U24))(_coconut_partial(Op, op), symbol(op))  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(binary)  #94 (line in Coconut source)


operators = makeExprParser((_coconut_op_U3c_U24_U3e)(_coconut_partial(foldl1, App), some(atom)), [  #96 (line in Coconut source)
    [InfixL(binary("*")),],  #97 (line in Coconut source)
    [InfixL(binary("+")), InfixL(binary("-"))],  #98 (line in Coconut source)
    [InfixN(binary("==")),]])  #99 (line in Coconut source)

# Evaluation

if TYPE_CHECKING:  #104 (line in Coconut source)
    Value: _coconut.typing.TypeAlias = '_coconut.typing.Union[int, (_coconut.typing.Callable[[Value], Eval[Value]])]'  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    Value = _coconut_type_alias('Value', '_coconut.typing.Union[int, (_coconut.typing.Callable[[Value], Eval[Value]])]', _coconut.globals())  #104 (line in Coconut source)

if TYPE_CHECKING:  #105 (line in Coconut source)
    Env: _coconut.typing.TypeAlias = 'T.Mapping[str, Value]'  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    Env = _coconut_type_alias('Env', 'T.Mapping[str, Value]', _coconut.globals())  #105 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #106 (line in Coconut source)
if TYPE_CHECKING:  #106 (line in Coconut source)
    Eval: _coconut.typing.TypeAlias = 'RWST[Env, T.Any, int, Either[str, T.Any], _coconut_typevar_A_0]'  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    Eval = _coconut_type_alias('Eval', 'RWST[Env, T.Any, int, Either[str, T.Any], _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #106 (line in Coconut source)


ops = {"+": (_coconut.operator.add), "-": (_coconut_minus), "*": (_coconut.operator.mul), "==": lambda a, b: int(a == b)}  #108 (line in Coconut source)


@do  #111 (line in Coconut source)
async def ev(e: Expr) -> Eval[Value]:  #112 (line in Coconut source)
    await modify(_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))  #113 (line in Coconut source)
    env = await ask  #114 (line in Coconut source)
    _coconut_case_match_to_0 = e  #115 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #116 (line in Coconut source)
    if TYPE_CHECKING:  #116 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #116 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_sentinel  #116 (line in Coconut source)
        value = _coconut_sentinel  #116 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Lit):  #116 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Lit and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Lit, 'Lit', 1)  #116 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #116 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_0[0]  #116 (line in Coconut source)
            _coconut_case_match_check_0 = True  #116 (line in Coconut source)
    if _coconut_case_match_check_0:  #116 (line in Coconut source)
        value = _coconut_match_set_name_value  #116 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #116 (line in Coconut source)
        return pure(value)  #117 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #118 (line in Coconut source)
        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #118 (line in Coconut source)
            _coconut_match_set_name_name_ = _coconut_sentinel  #118 (line in Coconut source)
            name_ = _coconut_sentinel  #118 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Var):  #118 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Var and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Var, 'Var', 1)  #118 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #118 (line in Coconut source)
                _coconut_match_set_name_name_ = _coconut_match_temp_1[0]  #118 (line in Coconut source)
                _coconut_case_match_check_0 = True  #118 (line in Coconut source)
        if _coconut_case_match_check_0:  #118 (line in Coconut source)
            name_ = _coconut_match_set_name_name_  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #118 (line in Coconut source)
            return maybe(throwError("no variable {_coconut_format_0}".format(_coconut_format_0=(name_))), pure, Map.lookup(name_, env))  #119 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #120 (line in Coconut source)
        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #120 (line in Coconut source)
            _coconut_match_set_name_param = _coconut_sentinel  #120 (line in Coconut source)
            _coconut_match_set_name_inside = _coconut_sentinel  #120 (line in Coconut source)
            param = _coconut_sentinel  #120 (line in Coconut source)
            inside = _coconut_sentinel  #120 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Lam):  #120 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Lam and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, Lam, 'Lam', 2)  #120 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #120 (line in Coconut source)
                _coconut_match_set_name_param = _coconut_match_temp_2[0]  #120 (line in Coconut source)
                _coconut_match_set_name_inside = _coconut_match_temp_2[1]  #120 (line in Coconut source)
                _coconut_case_match_check_0 = True  #120 (line in Coconut source)
        if _coconut_case_match_check_0:  #120 (line in Coconut source)
            param = _coconut_match_set_name_param  #120 (line in Coconut source)
            inside = _coconut_match_set_name_inside  #120 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #120 (line in Coconut source)
            return pure(lambda x: local(lambda _: Map.insert(param, x, env), ev(inside)))  #121 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #122 (line in Coconut source)
        if TYPE_CHECKING:  #122 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #122 (line in Coconut source)
            _coconut_match_set_name_f = _coconut_sentinel  #122 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #122 (line in Coconut source)
            f = _coconut_sentinel  #122 (line in Coconut source)
            x = _coconut_sentinel  #122 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, App):  #122 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is App and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, App, 'App', 2)  #122 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #122 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_3[0]  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[1]  #122 (line in Coconut source)
                _coconut_case_match_check_0 = True  #122 (line in Coconut source)
        if _coconut_case_match_check_0:  #122 (line in Coconut source)
            f = _coconut_match_set_name_f  #122 (line in Coconut source)
            x = _coconut_match_set_name_x  #122 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #122 (line in Coconut source)
            func = await ev(f)  #123 (line in Coconut source)
            arg = await ev(x)  #124 (line in Coconut source)
            return func(arg) if callable(func) else throwError("{_coconut_format_0} isn't a function".format(_coconut_format_0=(func)))  #125 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #126 (line in Coconut source)
            _coconut_match_set_name_op = _coconut_sentinel  #126 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #126 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_sentinel  #126 (line in Coconut source)
            op = _coconut_sentinel  #126 (line in Coconut source)
            a = _coconut_sentinel  #126 (line in Coconut source)
            b = _coconut_sentinel  #126 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Op):  #126 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Op and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, Op, 'Op', 3)  #126 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #126 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_4[0]  #126 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_4[1]  #126 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_4[2]  #126 (line in Coconut source)
                _coconut_case_match_check_0 = True  #126 (line in Coconut source)
        if _coconut_case_match_check_0:  #126 (line in Coconut source)
            op = _coconut_match_set_name_op  #126 (line in Coconut source)
            a = _coconut_match_set_name_a  #126 (line in Coconut source)
            b = _coconut_match_set_name_b  #126 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
            left = await ev(a)  #127 (line in Coconut source)
            right = await ev(b)  #128 (line in Coconut source)
            return pure(ops[op](left, right))  #129 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
        if TYPE_CHECKING:  #130 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_sentinel  #130 (line in Coconut source)
            _coconut_match_set_name_yes = _coconut_sentinel  #130 (line in Coconut source)
            _coconut_match_set_name_no = _coconut_sentinel  #130 (line in Coconut source)
            c = _coconut_sentinel  #130 (line in Coconut source)
            yes = _coconut_sentinel  #130 (line in Coconut source)
            no = _coconut_sentinel  #130 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, If):  #130 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is If and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, If, 'If', 3)  #130 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #130 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_5[0]  #130 (line in Coconut source)
                _coconut_match_set_name_yes = _coconut_match_temp_5[1]  #130 (line in Coconut source)
                _coconut_match_set_name_no = _coconut_match_temp_5[2]  #130 (line in Coconut source)
                _coconut_case_match_check_0 = True  #130 (line in Coconut source)
        if _coconut_case_match_check_0:  #130 (line in Coconut source)
            c = _coconut_match_set_name_c  #130 (line in Coconut source)
            yes = _coconut_match_set_name_yes  #130 (line in Coconut source)
            no = _coconut_match_set_name_no  #130 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
            cond = await ev(c)  #131 (line in Coconut source)
            return ev(yes if cond else no)  #132 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #133 (line in Coconut source)
        if TYPE_CHECKING:  #133 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #133 (line in Coconut source)
            _coconut_match_set_name_name_ = _coconut_sentinel  #133 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #133 (line in Coconut source)
            _coconut_match_set_name_body = _coconut_sentinel  #133 (line in Coconut source)
            name_ = _coconut_sentinel  #133 (line in Coconut source)
            v = _coconut_sentinel  #133 (line in Coconut source)
            body = _coconut_sentinel  #133 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Let):  #133 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Let and _coconut.len(_coconut_case_match_to_0) == 3 else _coconut_match_data_fields(_coconut_case_match_to_0, Let, 'Let', 3)  #133 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #133 (line in Coconut source)
                _coconut_match_set_name_name_ = _coconut_match_temp_6[0]  #133 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_6[1]  #133 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_6[2]  #133 (line in Coconut source)
                _coconut_case_match_check_0 = True  #133 (line in Coconut source)
        if _coconut_case_match_check_0:  #133 (line in Coconut source)
            name_ = _coconut_match_set_name_name_  #133 (line in Coconut source)
            v = _coconut_match_set_name_v  #133 (line in Coconut source)
            body = _coconut_match_set_name_body  #133 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #133 (line in Coconut source)
            val = await ev(v)  #134 (line in Coconut source)
            return local(_coconut_partial(Map.insert, name_, val), ev(body))  #135 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #115 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Lit) or _coconut.isinstance(_coconut_case_match_to_0, Var) or _coconut.isinstance(_coconut_case_match_to_0, Lam) or _coconut.isinstance(_coconut_case_match_to_0, App) or _coconut.isinstance(_coconut_case_match_to_0, Op) or _coconut.isinstance(_coconut_case_match_to_0, If) or _coconut.isinstance(_coconut_case_match_to_0, Let):  #115 (line in Coconut source)
                _coconut.match_already_handled()  #115 (line in Coconut source)
            else:  #115 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #115 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ev)  #111 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def run(source: str) -> Either[str, (_coconut.typing.Tuple[Value, int])]:  #138 (line in Coconut source)
    """The value of a program, and how many steps it took, or what's wrong with it."""  #139 (line in Coconut source)
    _coconut_case_match_to_1 = parse((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(sc, expr), end), "input", source)  #140 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #141 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #141 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_sentinel  #141 (line in Coconut source)
        err = _coconut_sentinel  #141 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Left):  #141 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  #141 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #141 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_7[0]  #141 (line in Coconut source)
            _coconut_case_match_check_1 = True  #141 (line in Coconut source)
    if _coconut_case_match_check_1:  #141 (line in Coconut source)
        err = _coconut_match_set_name_err  #141 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #141 (line in Coconut source)
        return _coconut_tail_call_of(Left)(errorBundlePretty(err))  #141 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #142 (line in Coconut source)
            _coconut_match_set_name_e = _coconut_sentinel  #142 (line in Coconut source)
            e = _coconut_sentinel  #142 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Right):  #142 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  #142 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #142 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_8[0]  #142 (line in Coconut source)
                _coconut_case_match_check_1 = True  #142 (line in Coconut source)
        if _coconut_case_match_check_1:  #142 (line in Coconut source)
            e = _coconut_match_set_name_e  #142 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #142 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((v, steps)) for [v, steps, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #143 (line in Coconut source)
            else:  #143 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #143 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)
                    _coconut_match_check_0 = False  #143 (line in Coconut source)
                    if TYPE_CHECKING:  #143 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_sentinel  #143 (line in Coconut source)
                        _coconut_match_set_name_steps = _coconut_sentinel  #143 (line in Coconut source)
                        v = _coconut_sentinel  #143 (line in Coconut source)
                        steps = _coconut_sentinel  #143 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #143 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 3):  #143 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_9[0]  #143 (line in Coconut source)
                            _coconut_match_set_name_steps = _coconut_match_temp_9[1]  #143 (line in Coconut source)
                            if not _coconut_match_kwargs:  #143 (line in Coconut source)
                                _coconut_match_check_0 = True  #143 (line in Coconut source)
                    if _coconut_match_check_0:  #143 (line in Coconut source)
                        v = _coconut_match_set_name_v  #143 (line in Coconut source)
                        steps = _coconut_match_set_name_steps  #143 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #143 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right(e) = either(Left, Right, fmap((def ((v, steps, _)) => (v, steps)), runRWST(ev(e), Map.empty, 0)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #143 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #143 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case Right(e) = either(Left, Right, fmap((def ((v, steps, _)) => (v, steps)), runRWST(ev(e), Map.empty, 0)))', _coconut_match_args)  #143 (line in Coconut source)
                    return (v, steps)  #143 (line in Coconut source)

            return _coconut_tail_call_of(either)(Left, Right, fmap((((lambda _coconut_lambda_arg_0: ([((v, steps)) for [v, steps, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), runRWST(ev(e), Map.empty, 0)))  #142 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #140 (line in Coconut source)
        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #140 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Left) or _coconut.isinstance(_coconut_case_match_to_1, Right):  #140 (line in Coconut source)
                _coconut.match_already_handled()  #140 (line in Coconut source)
            else:  #140 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #140 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #140 (line in Coconut source)

    raise _coconut_MatchError('match parse(sc *> expr <* end, "input", source):', _coconut_case_match_to_1)  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def report(source: str) -> str:  #145 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([("= {_coconut_format_0}, in {_coconut_format_1} steps".format(_coconut_format_0=(v), _coconut_format_1=(steps))) for [v, steps] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #146 (line in Coconut source)
    else:  #146 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #146 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
            _coconut_match_check_1 = False  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #146 (line in Coconut source)
                _coconut_match_set_name_steps = _coconut_sentinel  #146 (line in Coconut source)
                v = _coconut_sentinel  #146 (line in Coconut source)
                steps = _coconut_sentinel  #146 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
            if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #146 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #146 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_10[0]  #146 (line in Coconut source)
                    _coconut_match_set_name_steps = _coconut_match_temp_10[1]  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                v = _coconut_match_set_name_v  #146 (line in Coconut source)
                steps = _coconut_match_set_name_steps  #146 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #146 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'either(ident, (def ((v, steps)) => f"= {v}, in {steps} steps"), run(source))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
            if _coconut_match_check_1 is False:  #146 (line in Coconut source)
                raise _coconut_FunctionMatchError('either(ident, (def ((v, steps)) => f"= {v}, in {steps} steps"), run(source))', _coconut_match_args)  #146 (line in Coconut source)
            return "= {_coconut_format_0}, in {_coconut_format_1} steps".format(_coconut_format_0=(v), _coconut_format_1=(steps))  #146 (line in Coconut source)

    return _coconut_tail_call_of(either)(ident, (((lambda _coconut_lambda_arg_0: ([("= {_coconut_format_0}, in {_coconut_format_1} steps".format(_coconut_format_0=(v), _coconut_format_1=(steps))) for [v, steps] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), run(source))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(report)  #145 (line in Coconut source)


if __name__ == "__main__":  #149 (line in Coconut source)
    unsafePerformIO(putStrLn(report(" ".join(sys.argv[1:]))))  #150 (line in Coconut source)
