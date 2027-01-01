#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x574a8d18

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Math/MFSolve.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Math.MFSolve (the mfsolve package): solves equations like METAFONT does, one
after another, whatever order they come in. Equations are linear, or become
linear once enough is known, and there can be sines and cosines in them, which
can be solved for both an angle and an amplitude.

    x, y = makeVariable("x"), makeVariable("y")

    @do
    async def equations() -> MFSolver[str, Unit]:
        await (2 * x + y === 5)
        return x - y === 1

    showVars(execSolver(equations(), noDeps))
    # x = 2.0
    # y = 1.0

Variables can be anything that can be hashed and compared. Haskell's
SimpleVar is for strs that are shown without quotes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)
import math as _math  #23 (line in Coconut source)

from prelude.base.classes import asActionOf  #25 (line in Coconut source)
from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import pure  #25 (line in Coconut source)
from prelude.base.deriving import deriving  #26 (line in Coconut source)
from prelude.base.deriving import Ord  #26 (line in Coconut source)
from prelude.base.do_notation import do  #27 (line in Coconut source)
from prelude.base.io import IO  #28 (line in Coconut source)
from prelude.base.io import putStrLn  #28 (line in Coconut source)
from prelude.base.num import acos  #29 (line in Coconut source)
from prelude.base.num import acosh  #29 (line in Coconut source)
from prelude.base.num import asin  #29 (line in Coconut source)
from prelude.base.num import asinh  #29 (line in Coconut source)
from prelude.base.num import atan  #29 (line in Coconut source)
from prelude.base.num import atanh  #29 (line in Coconut source)
from prelude.base.num import cos  #29 (line in Coconut source)
from prelude.base.num import cosh  #29 (line in Coconut source)
from prelude.base.num import exp  #29 (line in Coconut source)
from prelude.base.num import FloatingNumber  #29 (line in Coconut source)
from prelude.base.num import log  #29 (line in Coconut source)
from prelude.base.num import recip  #29 (line in Coconut source)
from prelude.base.num import signum  #29 (line in Coconut source)
from prelude.base.num import sin  #29 (line in Coconut source)
from prelude.base.num import sinh  #29 (line in Coconut source)
from prelude.base.num import tan  #29 (line in Coconut source)
from prelude.base.num import tanh  #29 (line in Coconut source)
from prelude.base.show import show  #48 (line in Coconut source)
from prelude.base.types import Either  #49 (line in Coconut source)
from prelude.base.types import error  #49 (line in Coconut source)
from prelude.base.types import Left  #49 (line in Coconut source)
from prelude.base.types import Right  #49 (line in Coconut source)
from prelude.base.types import Unit  #49 (line in Coconut source)
from prelude.Control.Monad.Except import catchError  #50 (line in Coconut source)
from prelude.Control.Monad.Except import throwError  #50 (line in Coconut source)
from prelude.Control.Monad.Identity import Identity  #51 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #52 (line in Coconut source)
from prelude.Control.Monad.State import get  #53 (line in Coconut source)
from prelude.Control.Monad.State import gets  #53 (line in Coconut source)
from prelude.Control.Monad.State import put  #53 (line in Coconut source)
from prelude.Control.Monad.State import runStateT  #53 (line in Coconut source)
from prelude.Control.Monad.State import StateT  #53 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #54 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #54 (line in Coconut source)


# expressions as trees:


class BinaryOp(_coconut.NamedTuple("BinaryOp", [("name", 'str')])):  #60 (line in Coconut source)
    """
    data BinaryOp = Add | Mul
    """  #63 (line in Coconut source)

    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('name',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        name: str  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    def __show__(self) -> str:  #65 (line in Coconut source)
        return self.name  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #65 (line in Coconut source)

Add = BinaryOp("+")  #68 (line in Coconut source)
Mul = BinaryOp("*")  #69 (line in Coconut source)


class UnaryOp(_coconut.NamedTuple("UnaryOp", [("name", 'str')])):  #72 (line in Coconut source)
    """
    data UnaryOp = Sin | Cos | Abs | Recip | Signum | Exp | Log | Cosh | Atanh
        | Tan | Tanh | Sinh | Asin | Acos | Asinh | Acosh | Atan
    """  #76 (line in Coconut source)

    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('name',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        name: str  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

    def __show__(self) -> str:  #78 (line in Coconut source)
        return self.name  #78 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #78 (line in Coconut source)

Sin = UnaryOp("sin")  #81 (line in Coconut source)
Cos = UnaryOp("cos")  #82 (line in Coconut source)
Abs = UnaryOp("abs")  #83 (line in Coconut source)
Recip = UnaryOp("1/")  #84 (line in Coconut source)
Signum = UnaryOp("sign")  #85 (line in Coconut source)
Exp = UnaryOp("exp")  #86 (line in Coconut source)
Log = UnaryOp("log")  #87 (line in Coconut source)
Cosh = UnaryOp("cosh")  #88 (line in Coconut source)
Atanh = UnaryOp("atanh")  #89 (line in Coconut source)
Tan = UnaryOp("tan")  #90 (line in Coconut source)
Tanh = UnaryOp("tanh")  #91 (line in Coconut source)
Sinh = UnaryOp("sinh")  #92 (line in Coconut source)
Asin = UnaryOp("asin")  #93 (line in Coconut source)
Acos = UnaryOp("acos")  #94 (line in Coconut source)
Asinh = UnaryOp("asinh")  #95 (line in Coconut source)
Acosh = UnaryOp("acosh")  #96 (line in Coconut source)
Atan = UnaryOp("atan")  #97 (line in Coconut source)

_FUNCTIONS: T.Mapping[UnaryOp, _coconut.typing.Callable[[T.Any], T.Any]] = _coconut_frozendict({Sin: sin,  #99 (line in Coconut source)
    Cos: cos,  #101 (line in Coconut source)
    Abs: abs,  #102 (line in Coconut source)
    Recip: recip,  #103 (line in Coconut source)
    Signum: signum,  #104 (line in Coconut source)
    Exp: exp,  #105 (line in Coconut source)
    Log: log,  #106 (line in Coconut source)
    Cosh: cosh,  #107 (line in Coconut source)
    Atanh: atanh,  #108 (line in Coconut source)
    Tan: tan,  #109 (line in Coconut source)
    Tanh: tanh,  #110 (line in Coconut source)
    Sinh: sinh,  #111 (line in Coconut source)
    Asin: asin,  #112 (line in Coconut source)
    Acos: acos,  #113 (line in Coconut source)
    Asinh: asinh,  #114 (line in Coconut source)
    Acosh: acosh,  #115 (line in Coconut source)
    Atan: atan})  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


@deriving(Ord)  #120 (line in Coconut source)
class SimpleVar(_coconut.NamedTuple("SimpleVar", [("name", 'str')])):  #121 (line in Coconut source)
    """
    newtype SimpleVar = SimpleVar String
    """  #124 (line in Coconut source)

    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('name',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        name: str  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)

    def __show__(self) -> str:  #126 (line in Coconut source)
        return self.name  #126 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #126 (line in Coconut source)

class _coconut_union_SimpleExpr(_coconut.union_base):  #129 (line in Coconut source)
    """
    data SimpleExpr v n = SEBin BinaryOp (SimpleExpr v n) (SimpleExpr v n)
        | SEUn UnaryOp (SimpleExpr v n) | Var v | Const n
    """  #133 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    if TYPE_CHECKING:  #129 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SEBin], _coconut.typing.Type[SEUn], _coconut.typing.Type[Var], _coconut.typing.Type[Const]], ...]]'  #129 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SimpleExpr]]'  #129 (line in Coconut source)
    else:  #129 (line in Coconut source)
        _coconut_union_variants = ('SEBin', 'SEUn', 'Var', 'Const')  #129 (line in Coconut source)

    @_coconut_tco  #140 (line in Coconut source)
    def __show__(self: SimpleExpr) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #140 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(self)  #140 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #129 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SimpleExpr = _coconut.class_named(_coconut_py_str('SimpleExpr'))(_coconut_union_SimpleExpr)  #129 (line in Coconut source)
class SEBin(_coconut_union_SimpleExpr, _coconut.NamedTuple("SEBin", [("op", 'BinaryOp'), ("x", 'SimpleExpr'), ("y", 'SimpleExpr')]), _coconut.union_variant):  #134 (line in Coconut source)
    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('op', 'x', 'y')  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        op: BinaryOp  #134 (line in Coconut source)
        x: SimpleExpr  #134 (line in Coconut source)
        y: SimpleExpr  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, x, y,) = _coconut.data_field_getters(3)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'x', 'y'))  #134 (line in Coconut source)
class SEUn(_coconut_union_SimpleExpr, _coconut.NamedTuple("SEUn", [("op", 'UnaryOp'), ("x", 'SimpleExpr')]), _coconut.union_variant):  #135 (line in Coconut source)
    __slots__ = ()  #135 (line in Coconut source)
    _coconut_is_data = True  #135 (line in Coconut source)
    __match_args__ = ('op', 'x')  #135 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #135 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #135 (line in Coconut source)
    def __eq__(self, other):  #135 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #135 (line in Coconut source)
    def __hash__(self):  #135 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #135 (line in Coconut source)
    if not TYPE_CHECKING:  #135 (line in Coconut source)
        op: UnaryOp  #135 (line in Coconut source)
        x: SimpleExpr  #135 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #135 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #135 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #135 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #135 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #135 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, x,) = _coconut.data_field_getters(2)  #135 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #135 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'x'))  #135 (line in Coconut source)
class Var(_coconut_union_SimpleExpr, _coconut.NamedTuple("Var", [("var", 'T.Any')]), _coconut.union_variant):  #136 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('var',)  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        var: T.Any  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #136 (line in Coconut source)
class Const(_coconut_union_SimpleExpr, _coconut.NamedTuple("Const", [("value", 'float')]), _coconut.union_variant):  #137 (line in Coconut source)
    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('value',)  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        value: float  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #137 (line in Coconut source)

if TYPE_CHECKING:  #129 (line in Coconut source)
    SimpleExpr: _coconut.typing.TypeAlias = SEBin | SEUn | Var | Const  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    _coconut_union_SimpleExpr.__union_variants__ = (SEBin, SEUn, Var, Const)  #129 (line in Coconut source)
    _coconut_union_SimpleExpr.__union__ = _coconut_union_SimpleExpr  #129 (line in Coconut source)
    SimpleExpr = _coconut_union_SimpleExpr  #129 (line in Coconut source)

if TYPE_CHECKING:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    def _shown(e: SimpleExpr) -> str:  #143 (line in Coconut source)

        if _coconut.isinstance(e, Var):  #145 (line in Coconut source)
            v = e.var  #145 (line in Coconut source)
            return _var_name(v)  #145 (line in Coconut source)
        if _coconut.isinstance(e, Const):  #146 (line in Coconut source)
            _coconut_case_n_0 = e.value  #146 (line in Coconut source)
            return show(_coconut_case_n_0)  #146 (line in Coconut source)
        if _coconut.isinstance(e, SEBin) and _coconut.isinstance(e.y, SEBin) and _coconut.isinstance(e.y.x, Const) and _coconut.bool():  #147 (line in Coconut source)
            _coconut_case_x_0 = e.x  #147 (line in Coconut source)
            _coconut_case_n_1 = e.y.x.value  #147 (line in Coconut source)
            _coconut_case_y_0 = e.y.y  #147 (line in Coconut source)
            if _coconut_case_n_1 < 0:  #147 (line in Coconut source)
                return f"{_shown(_coconut_case_x_0)} - {_shown(SEBin(Mul, Const(-_coconut_case_n_1), _coconut_case_y_0))}"  #148 (line in Coconut source)
        if _coconut.isinstance(e, SEBin) and _coconut.bool():  #149 (line in Coconut source)
            _coconut_case_x_1 = e.x  #149 (line in Coconut source)
            _coconut_case_y_1 = e.y  #149 (line in Coconut source)
            return f"{_shown(_coconut_case_x_1)} + {_shown(_coconut_case_y_1)}"  #149 (line in Coconut source)
        if _coconut.isinstance(e, SEBin) and _coconut.isinstance(e.x, Const) and e.x.value == 1 and _coconut.bool():  #150 (line in Coconut source)
            _coconut_case_y_2 = e.y  #150 (line in Coconut source)
            return _shown(_coconut_case_y_2)  #150 (line in Coconut source)
        if _coconut.isinstance(e, SEBin) and _coconut.isinstance(e.y, Const) and e.y.value == 1 and _coconut.bool():  #151 (line in Coconut source)
            _coconut_case_x_2 = e.x  #151 (line in Coconut source)
            return _shown(_coconut_case_x_2)  #151 (line in Coconut source)
        if _coconut.isinstance(e, SEBin) and _coconut.isinstance(e.y, SEUn) and _coconut.bool():  #152 (line in Coconut source)
            _coconut_case_x_3 = e.x  #152 (line in Coconut source)
            _coconut_case_y_3 = e.y.x  #152 (line in Coconut source)
            return f"{_within(_coconut_case_x_3, Add)}/{_within(_coconut_case_y_3, Add, Mul)}"  #152 (line in Coconut source)
        if _coconut.isinstance(e, SEBin):  #153 (line in Coconut source)
            _coconut_case_x_4 = e.x  #153 (line in Coconut source)
            _coconut_case_y_4 = e.y  #153 (line in Coconut source)
            return f"{_within(_coconut_case_x_4, Add)}*{_within(_coconut_case_y_4, Add)}"  #153 (line in Coconut source)
        if _coconut.isinstance(e, SEUn) and _coconut.isinstance(e.x, SEBin) and _coconut.isinstance(e.x.x, SEUn) and _coconut.bool():  #154 (line in Coconut source)
            _coconut_case_x_5 = e.x.x.x  #154 (line in Coconut source)
            _coconut_case_y_5 = e.x.y  #154 (line in Coconut source)
            return f"{_within(_coconut_case_x_5, Add, Mul)}**{_within(_coconut_case_y_5, Add, Mul)}"  #155 (line in Coconut source)
        if _coconut.isinstance(e, SEUn):  #156 (line in Coconut source)
            op = e.op  #156 (line in Coconut source)
            _coconut_case_x_6 = e.x  #156 (line in Coconut source)
            return f"{op.name}({_shown(_coconut_case_x_6)})"  #156 (line in Coconut source)


        raise _coconut.NotImplementedError  #143 (line in Coconut source)
else:  #143 (line in Coconut source)
    @_coconut_tco  #143 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'SimpleExpr', "return": 'str'})  #143 (line in Coconut source)
    def _shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #143 (line in Coconut source)

        while True:  #143 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #143 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #143 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #143 (line in Coconut source)
            if not _coconut_match_check_0:  #145 (line in Coconut source)
                if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #145 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Var):  #145 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Var and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Var, 'Var', 1)  #145 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #145 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_1[0]  #145 (line in Coconut source)
                            if not _coconut_match_kwargs:  #145 (line in Coconut source)
                                _coconut_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)
                    v = _coconut_match_set_name_v  #145 (line in Coconut source)

                    return _coconut_tail_call_of(_var_name)(v)  #145 (line in Coconut source)

            if not _coconut_match_check_0:  #146 (line in Coconut source)
                if _coconut_match_args_len == 1:  #146 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #146 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Const):  #146 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Const and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Const, 'Const', 1)  #146 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #146 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_3[0]  #146 (line in Coconut source)
                            if not _coconut_match_kwargs:  #146 (line in Coconut source)
                                _coconut_match_check_0 = True  #146 (line in Coconut source)
                if _coconut_match_check_0:  #146 (line in Coconut source)
                    n = _coconut_match_set_name_n  #146 (line in Coconut source)

                    return _coconut_tail_call_of(show)(n)  #146 (line in Coconut source)

            if not _coconut_match_check_0:  #147 (line in Coconut source)
                if not TYPE_CHECKING:  #147 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], SEBin)) if _coconut_match_args_len == 1 else False  #147 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #147 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #147 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[0]  #147 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, SEBin)):  #147 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is SEBin and _coconut.len(_coconut_match_temp_4) == 3 else _coconut_match_data_fields(_coconut_match_temp_4, SEBin, 'SEBin', 3)  #147 (line in Coconut source)
                            if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] == Add):  #147 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_5[1]  #147 (line in Coconut source)
                                _coconut_match_temp_6 = _coconut_match_temp_5[2]  #147 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_6, SEBin):  #147 (line in Coconut source)
                                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is SEBin and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, SEBin, 'SEBin', 3)  #147 (line in Coconut source)
                                    if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_7[0] == Mul):  #147 (line in Coconut source)
                                        _coconut_match_temp_8 = _coconut_match_temp_7[1]  #147 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_7[2]  #147 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_match_temp_8, Const):  #147 (line in Coconut source)
                                            _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Const and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Const, 'Const', 1)  #147 (line in Coconut source)
                                            if _coconut_match_temp_9 is not None:  #147 (line in Coconut source)
                                                _coconut_match_set_name_n = _coconut_match_temp_9[0]  #147 (line in Coconut source)
                                                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                                                    _coconut_match_check_0 = True  #147 (line in Coconut source)
                    if _coconut_match_check_0:  #147 (line in Coconut source)
                        x = _coconut_match_set_name_x  #147 (line in Coconut source)
                        n = _coconut_match_set_name_n  #147 (line in Coconut source)
                        y = _coconut_match_set_name_y  #147 (line in Coconut source)
                        if n < 0:  #147 (line in Coconut source)

                            return f"{_shown(x)} - {_shown(SEBin(Mul, Const(-n), y))}"  #148 (line in Coconut source)
                        else:  #147 (line in Coconut source)
                            _coconut_match_check_0 = False  #147 (line in Coconut source)
                            if not TYPE_CHECKING:  #147 (line in Coconut source)
                                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], SEBin)) if _coconut_match_args_len == 1 else False  #147 (line in Coconut source)

            if not _coconut_match_check_0:  #149 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #149 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[0]  #149 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, SEBin)):  #149 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is SEBin and _coconut.len(_coconut_match_temp_10) == 3 else _coconut_match_data_fields(_coconut_match_temp_10, SEBin, 'SEBin', 3)  #149 (line in Coconut source)
                            if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_11[0] == Add):  #149 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_11[1]  #149 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_11[2]  #149 (line in Coconut source)
                                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                    _coconut_match_check_0 = True  #149 (line in Coconut source)
                    if _coconut_match_check_0:  #149 (line in Coconut source)
                        x = _coconut_match_set_name_x  #149 (line in Coconut source)
                        y = _coconut_match_set_name_y  #149 (line in Coconut source)

                        return f"{_shown(x)} + {_shown(y)}"  #149 (line in Coconut source)

            if not _coconut_match_check_0:  #150 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #150 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_args[0]  #150 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, SEBin)):  #150 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is SEBin and _coconut.len(_coconut_match_temp_12) == 3 else _coconut_match_data_fields(_coconut_match_temp_12, SEBin, 'SEBin', 3)  #150 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #150 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_temp_13[1]  #150 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_13[2]  #150 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_14, Const):  #150 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Const and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, Const, 'Const', 1)  #150 (line in Coconut source)
                                    if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_15[0] == 1):  #150 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                                            _coconut_match_check_0 = True  #150 (line in Coconut source)
                    if _coconut_match_check_0:  #150 (line in Coconut source)
                        y = _coconut_match_set_name_y  #150 (line in Coconut source)

                        try:  #150 (line in Coconut source)
                            _coconut_tre_check_0 = _shown is _coconut_recursive_func_0  #150 (line in Coconut source)
                        except _coconut.NameError:  #150 (line in Coconut source)
                            _coconut_tre_check_0 = False  #150 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #150 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (y,), {}  #150 (line in Coconut source)
                            continue  #150 (line in Coconut source)
                        else:  #150 (line in Coconut source)
                            return _coconut_tail_call_of(_shown)(y)  #150 (line in Coconut source)


            if not _coconut_match_check_0:  #151 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #151 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_args[0]  #151 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_16, SEBin)):  #151 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is SEBin and _coconut.len(_coconut_match_temp_16) == 3 else _coconut_match_data_fields(_coconut_match_temp_16, SEBin, 'SEBin', 3)  #151 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #151 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_17[1]  #151 (line in Coconut source)
                                _coconut_match_temp_18 = _coconut_match_temp_17[2]  #151 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_18, Const):  #151 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Const and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Const, 'Const', 1)  #151 (line in Coconut source)
                                    if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_19[0] == 1):  #151 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                                            _coconut_match_check_0 = True  #151 (line in Coconut source)
                    if _coconut_match_check_0:  #151 (line in Coconut source)
                        x = _coconut_match_set_name_x  #151 (line in Coconut source)

                        try:  #151 (line in Coconut source)
                            _coconut_tre_check_0 = _shown is _coconut_recursive_func_0  #151 (line in Coconut source)
                        except _coconut.NameError:  #151 (line in Coconut source)
                            _coconut_tre_check_0 = False  #151 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #151 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #151 (line in Coconut source)
                            continue  #151 (line in Coconut source)
                        else:  #151 (line in Coconut source)
                            return _coconut_tail_call_of(_shown)(x)  #151 (line in Coconut source)


            if not _coconut_match_check_0:  #152 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #152 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_args[0]  #152 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_20, SEBin)):  #152 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is SEBin and _coconut.len(_coconut_match_temp_20) == 3 else _coconut_match_data_fields(_coconut_match_temp_20, SEBin, 'SEBin', 3)  #152 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #152 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_21[1]  #152 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_temp_21[2]  #152 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_22, SEUn):  #152 (line in Coconut source)
                                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is SEUn and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, SEUn, 'SEUn', 2)  #152 (line in Coconut source)
                                    if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_23[0] == Recip):  #152 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_23[1]  #152 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                            _coconut_match_check_0 = True  #152 (line in Coconut source)
                    if _coconut_match_check_0:  #152 (line in Coconut source)
                        x = _coconut_match_set_name_x  #152 (line in Coconut source)
                        y = _coconut_match_set_name_y  #152 (line in Coconut source)

                        return f"{_within(x, Add)}/{_within(y, Add, Mul)}"  #152 (line in Coconut source)

            if not _coconut_match_check_0:  #153 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #153 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[0]  #153 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_24, SEBin)):  #153 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is SEBin and _coconut.len(_coconut_match_temp_24) == 3 else _coconut_match_data_fields(_coconut_match_temp_24, SEBin, 'SEBin', 3)  #153 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #153 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_25[1]  #153 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_25[2]  #153 (line in Coconut source)
                                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                                    _coconut_match_check_0 = True  #153 (line in Coconut source)
                    if _coconut_match_check_0:  #153 (line in Coconut source)
                        x = _coconut_match_set_name_x  #153 (line in Coconut source)
                        y = _coconut_match_set_name_y  #153 (line in Coconut source)

                        return f"{_within(x, Add)}*{_within(y, Add)}"  #153 (line in Coconut source)

            if not _coconut_match_check_0:  #154 (line in Coconut source)
                if not TYPE_CHECKING:  #154 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], SEUn)) if _coconut_match_args_len == 1 else False  #154 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #154 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[0]  #154 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, SEUn)):  #154 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is SEUn and _coconut.len(_coconut_match_temp_26) == 2 else _coconut_match_data_fields(_coconut_match_temp_26, SEUn, 'SEUn', 2)  #154 (line in Coconut source)
                            if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_27[0] == Exp):  #154 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut_match_temp_27[1]  #154 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_28, SEBin):  #154 (line in Coconut source)
                                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is SEBin and _coconut.len(_coconut_match_temp_28) == 3 else _coconut_match_data_fields(_coconut_match_temp_28, SEBin, 'SEBin', 3)  #154 (line in Coconut source)
                                    if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_29[0] == Mul):  #154 (line in Coconut source)
                                        _coconut_match_temp_30 = _coconut_match_temp_29[1]  #154 (line in Coconut source)
                                        _coconut_match_set_name_y = _coconut_match_temp_29[2]  #154 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_match_temp_30, SEUn):  #154 (line in Coconut source)
                                            _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is SEUn and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, SEUn, 'SEUn', 2)  #154 (line in Coconut source)
                                            if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_31[0] == Log):  #154 (line in Coconut source)
                                                _coconut_match_set_name_x = _coconut_match_temp_31[1]  #154 (line in Coconut source)
                                                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                                                    _coconut_match_check_0 = True  #154 (line in Coconut source)
                    if _coconut_match_check_0:  #154 (line in Coconut source)
                        x = _coconut_match_set_name_x  #154 (line in Coconut source)
                        y = _coconut_match_set_name_y  #154 (line in Coconut source)

                        return f"{_within(x, Add, Mul)}**{_within(y, Add, Mul)}"  #155 (line in Coconut source)

            if not _coconut_match_check_0:  #156 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #156 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[0]  #156 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_32, SEUn)):  #156 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is SEUn and _coconut.len(_coconut_match_temp_32) == 2 else _coconut_match_data_fields(_coconut_match_temp_32, SEUn, 'SEUn', 2)  #156 (line in Coconut source)
                            if _coconut_match_temp_33 is not None:  #156 (line in Coconut source)
                                _coconut_match_set_name_op = _coconut_match_temp_33[0]  #156 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_33[1]  #156 (line in Coconut source)
                                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                                    _coconut_match_check_0 = True  #156 (line in Coconut source)
                    if _coconut_match_check_0:  #156 (line in Coconut source)
                        op = _coconut_match_set_name_op  #156 (line in Coconut source)
                        x = _coconut_match_set_name_x  #156 (line in Coconut source)

                        return f"{op.name}({_shown(x)})"  #156 (line in Coconut source)



            if _coconut_match_check_0 is False:  #143 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _shown', _coconut_match_args, _coconut_match_kwargs)  #143 (line in Coconut source)
            return None  #143 (line in Coconut source)

    _coconut_recursive_func_0 = _shown  #143 (line in Coconut source)



@_coconut_tco  #159 (line in Coconut source)
def _var_name(v: T.Any) -> str:  #159 (line in Coconut source)
    if (_coconut.isinstance)(v, str):  #159 (line in Coconut source)
        return v  #159 (line in Coconut source)
    return _coconut_tail_call_of(show)(v)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_var_name)  #159 (line in Coconut source)


if TYPE_CHECKING:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def _within(e: SimpleExpr, *ops: BinaryOp) -> str:  #162 (line in Coconut source)
        """An expression in parentheses, if it's one of some operators."""  #162 (line in Coconut source)

        if _coconut.isinstance(e, SEBin):  #165 (line in Coconut source)
            op = e.op  #165 (line in Coconut source)
            _coconut_case_e_0 = e  #165 (line in Coconut source)
            if op in ops:  #165 (line in Coconut source)
                return f"({_shown(_coconut_case_e_0)})"  #165 (line in Coconut source)
        return _shown(e)  #166 (line in Coconut source)


else:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    @_coconut_match_params('0 e, *ops', {"e": 'SimpleExpr', "ops": 'BinaryOp', "return": 'str'})  #162 (line in Coconut source)
    def _within(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)
        """An expression in parentheses, if it's one of some operators."""  #162 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #162 (line in Coconut source)
        if not _coconut_match_check_1:  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #165 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #165 (line in Coconut source)
                _coconut_match_set_name_ops = _coconut_match_args[1:]  #165 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, SEBin):  #165 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_34  #165 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is SEBin and _coconut.len(_coconut_match_temp_34) == 3 else _coconut_match_data_fields(_coconut_match_temp_34, SEBin, 'SEBin', 3)  #165 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_35[0]  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                e = _coconut_match_set_name_e  #165 (line in Coconut source)
                op = _coconut_match_set_name_op  #165 (line in Coconut source)
                ops = _coconut_match_set_name_ops  #165 (line in Coconut source)
                if op in ops:  #165 (line in Coconut source)

                    return f"({_shown(e)})"  #165 (line in Coconut source)
                else:  #165 (line in Coconut source)
                    _coconut_match_check_1 = False  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #166 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_36  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                e = _coconut_match_set_name_e  #166 (line in Coconut source)

                return _coconut_tail_call_of(_shown)(e)  #166 (line in Coconut source)



        if _coconut_match_check_1 is False:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _within', _coconut_match_args, _coconut_match_kwargs)  #162 (line in Coconut source)




@_coconut_tco  #169 (line in Coconut source)
def evalSimple(g: _coconut.typing.Callable[[float], T.Any], s: _coconut.typing.Callable[[T.Any], T.Any], e: SimpleExpr) -> T.Any:  #169 (line in Coconut source)
    """
    evalSimple :: Floating m => (n -> m) -> (v -> m) -> SimpleExpr v n -> m
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(_evaluated)(  #173 (line in Coconut source)
        g,  #174 (line in Coconut source)
        s,  #175 (line in Coconut source)
        lambda op, x, y: x + y if op == Add else x * y,  #176 (line in Coconut source)
        lambda op, x: _FUNCTIONS[op](x),  #177 (line in Coconut source)
        e)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalSimple)  #169 (line in Coconut source)


if TYPE_CHECKING:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def _evaluated(constant: _coconut.typing.Callable[[float], T.Any], variable: _coconut.typing.Callable[[T.Any], T.Any], binary: _coconut.typing.Callable[[BinaryOp, T.Any, T.Any], T.Any], unary: _coconut.typing.Callable[[UnaryOp, T.Any], T.Any], e: SimpleExpr) -> T.Any:  #182 (line in Coconut source)
        """A fold of an expression."""  #182 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #182 (line in Coconut source)
            if _coconut.isinstance(e, Const) or _coconut.isinstance(e, Var) or _coconut.isinstance(e, SEBin) or _coconut.isinstance(e, SEUn):  #182 (line in Coconut source)
                pass  #182 (line in Coconut source)
            else:  #182 (line in Coconut source)
                _coconut.match_must_be_total(e)  #182 (line in Coconut source)
        if _coconut.isinstance(e, Const):  #191 (line in Coconut source)
            n = e.value  #191 (line in Coconut source)
            _coconut_case_g_0 = constant  #191 (line in Coconut source)
            return _coconut_case_g_0(n)  #191 (line in Coconut source)
        if _coconut.isinstance(e, Var):  #192 (line in Coconut source)
            v = e.var  #192 (line in Coconut source)
            _coconut_case_s_0 = variable  #192 (line in Coconut source)
            return _coconut_case_s_0(v)  #192 (line in Coconut source)
        if _coconut.isinstance(e, SEBin):  #193 (line in Coconut source)
            _coconut_case_op_0 = e.op  #193 (line in Coconut source)
            _coconut_case_x_7 = e.x  #193 (line in Coconut source)
            y = e.y  #193 (line in Coconut source)
            _coconut_case_g_1 = constant  #194 (line in Coconut source)
            _coconut_case_s_1 = variable  #194 (line in Coconut source)
            _coconut_case_b_0 = binary  #194 (line in Coconut source)
            _coconut_case_u_0 = unary  #194 (line in Coconut source)
            return _coconut_case_b_0(_coconut_case_op_0, _evaluated(_coconut_case_g_1, _coconut_case_s_1, _coconut_case_b_0, _coconut_case_u_0, _coconut_case_x_7), _evaluated(_coconut_case_g_1, _coconut_case_s_1, _coconut_case_b_0, _coconut_case_u_0, y))  #194 (line in Coconut source)
        if _coconut.isinstance(e, SEUn):  #196 (line in Coconut source)
            _coconut_case_op_1 = e.op  #196 (line in Coconut source)
            _coconut_case_x_8 = e.x  #196 (line in Coconut source)
            _coconut_case_g_2 = constant  #196 (line in Coconut source)
            _coconut_case_s_2 = variable  #196 (line in Coconut source)
            _coconut_case_b_1 = binary  #196 (line in Coconut source)
            _coconut_case_u_1 = unary  #196 (line in Coconut source)
            return _coconut_case_u_1(_coconut_case_op_1, _evaluated(_coconut_case_g_2, _coconut_case_s_2, _coconut_case_b_1, _coconut_case_u_1, _coconut_case_x_8))  #196 (line in Coconut source)


        raise _coconut.NotImplementedError  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    @_coconut_match_params('5 constant, variable, binary, unary, e', {"constant": '_coconut.typing.Callable[[float], T.Any]', "variable": '_coconut.typing.Callable[[T.Any], T.Any]', "binary": '_coconut.typing.Callable[[BinaryOp, T.Any, T.Any], T.Any]', "unary": '_coconut.typing.Callable[[UnaryOp, T.Any], T.Any]', "e": 'SimpleExpr', "return": 'T.Any'})  #182 (line in Coconut source)
    def _evaluated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
        """A fold of an expression."""  #182 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        if not _coconut_match_check_2:  #191 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("g" not in _coconut_match_kwargs):  #191 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #191 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[4]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Const):  #191 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_37 if _coconut_type(_coconut_match_temp_37) is Const and _coconut.len(_coconut_match_temp_37) == 1 else _coconut_match_data_fields(_coconut_match_temp_37, Const, 'Const', 1)  #191 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_38[0]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                g = _coconut_match_set_name_g  #191 (line in Coconut source)
                n = _coconut_match_set_name_n  #191 (line in Coconut source)

                return _coconut_tail_call_of(g)(n)  #191 (line in Coconut source)

        if not _coconut_match_check_2:  #192 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("s" not in _coconut_match_kwargs):  #192 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #192 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[4]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Var):  #192 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_temp_39 if _coconut_type(_coconut_match_temp_39) is Var and _coconut.len(_coconut_match_temp_39) == 1 else _coconut_match_data_fields(_coconut_match_temp_39, Var, 'Var', 1)  #192 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #192 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_40[0]  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_2 = True  #192 (line in Coconut source)
            if _coconut_match_check_2:  #192 (line in Coconut source)
                s = _coconut_match_set_name_s  #192 (line in Coconut source)
                v = _coconut_match_set_name_v  #192 (line in Coconut source)

                return _coconut_tail_call_of(s)(v)  #192 (line in Coconut source)

        if not _coconut_match_check_2:  #193 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("g" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs) and ("b" not in _coconut_match_kwargs) and ("u" not in _coconut_match_kwargs):  #193 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #193 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #193 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_args[2]  #193 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_args[3]  #193 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[4]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, SEBin):  #193 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_temp_41 if _coconut_type(_coconut_match_temp_41) is SEBin and _coconut.len(_coconut_match_temp_41) == 3 else _coconut_match_data_fields(_coconut_match_temp_41, SEBin, 'SEBin', 3)  #193 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_42[0]  #193 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_42[1]  #193 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_42[2]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_2 = True  #193 (line in Coconut source)
            if _coconut_match_check_2:  #193 (line in Coconut source)
                g = _coconut_match_set_name_g  #193 (line in Coconut source)
                s = _coconut_match_set_name_s  #193 (line in Coconut source)
                b = _coconut_match_set_name_b  #193 (line in Coconut source)
                u = _coconut_match_set_name_u  #193 (line in Coconut source)
                op = _coconut_match_set_name_op  #193 (line in Coconut source)
                x = _coconut_match_set_name_x  #193 (line in Coconut source)
                y = _coconut_match_set_name_y  #193 (line in Coconut source)

                return _coconut_tail_call_of(b)(  #193 (line in Coconut source)
                    op, _evaluated(g, s, b, u, x), _evaluated(g, s, b, u, y))  #194 (line in Coconut source)

        if not _coconut_match_check_2:  #196 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("g" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs) and ("b" not in _coconut_match_kwargs) and ("u" not in _coconut_match_kwargs):  #196 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_match_args[0]  #196 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #196 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_args[2]  #196 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_args[3]  #196 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[4]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_43, SEUn):  #196 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_temp_43 if _coconut_type(_coconut_match_temp_43) is SEUn and _coconut.len(_coconut_match_temp_43) == 2 else _coconut_match_data_fields(_coconut_match_temp_43, SEUn, 'SEUn', 2)  #196 (line in Coconut source)
                    if _coconut_match_temp_44 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_44[0]  #196 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_44[1]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_match_check_2:  #196 (line in Coconut source)
                g = _coconut_match_set_name_g  #196 (line in Coconut source)
                s = _coconut_match_set_name_s  #196 (line in Coconut source)
                b = _coconut_match_set_name_b  #196 (line in Coconut source)
                u = _coconut_match_set_name_u  #196 (line in Coconut source)
                op = _coconut_match_set_name_op  #196 (line in Coconut source)
                x = _coconut_match_set_name_x  #196 (line in Coconut source)

                return _coconut_tail_call_of(u)(op, _evaluated(g, s, b, u, x))  #196 (line in Coconut source)



        if _coconut_match_check_2 is False:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _evaluated', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)




@_coconut_tco  #199 (line in Coconut source)
def evalExpr(s: _coconut.typing.Callable[[T.Any], float], e: SimpleExpr) -> float:  #199 (line in Coconut source)
    """
    evalExpr :: Floating n => (v -> n) -> SimpleExpr v n -> n
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(evalSimple)(ident, s, e)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalExpr)  #199 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def fromSimple(e: SimpleExpr) -> Expr:  #206 (line in Coconut source)
    """
    fromSimple :: SimpleExpr v n -> Expr v n
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(evalSimple)(makeConstant, makeVariable, e)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSimple)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def mapSimple(f: _coconut.typing.Callable[[float], float], g: _coconut.typing.Callable[[T.Any], T.Any], e: SimpleExpr) -> SimpleExpr:  #213 (line in Coconut source)
    """
    mapSimple :: (n -> m) -> (v -> u) -> SimpleExpr v n -> SimpleExpr u m
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(_evaluated)(_coconut_base_compose(f, (Const, 0, False)), _coconut_base_compose(g, (Var, 0, False)), SEBin, SEUn, e)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSimple)  #213 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def mapExpr(f: _coconut.typing.Callable[[float], float], g: _coconut.typing.Callable[[T.Any], T.Any], e: Expr) -> Expr:  #220 (line in Coconut source)
    """
    mapExpr :: (n -> m) -> (v -> u) -> Expr v n -> Expr u m
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(fromSimple)(mapSimple(f, g, toSimple(e)))  #224 (line in Coconut source)


# expressions that are ready for solving:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapExpr)  #220 (line in Coconut source)


if TYPE_CHECKING:  #230 (line in Coconut source)
    _Terms = _coconut.TypeAliasType("_Terms", '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, float])]')  # type: _coconut.typing.TypeAlias  #230 (line in Coconut source)
else:  #230 (line in Coconut source)
    _Terms = _coconut_type_alias('_Terms', '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, float])]', _coconut.globals())  #230 (line in Coconut source)



class LinExpr(_coconut.NamedTuple("LinExpr", [("constant", 'float'), ("terms", '_Terms')])):  #233 (line in Coconut source)
    """
    data LinExpr v n = LinExpr n [(v, n)]
    -- a constant and multiples of variables, in the order of the variables
    """  #237 (line in Coconut source)


    #: -- a_1*sin(theta + alpha_1) + ..., as theta's variables, and each alpha with its amplitude
    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('constant', 'terms')  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        constant: float  #233 (line in Coconut source)
        terms: _Terms  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (constant, terms,) = _coconut.data_field_getters(2)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('constant', 'terms'))  #233 (line in Coconut source)

if TYPE_CHECKING:  #241 (line in Coconut source)
    _TrigTerm = _coconut.TypeAliasType("_TrigTerm", '(_coconut.typing.Tuple[_Terms, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, LinExpr])]])')  # type: _coconut.typing.TypeAlias  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    _TrigTerm = _coconut_type_alias('_TrigTerm', '(_coconut.typing.Tuple[_Terms, _coconut.typing.Sequence[(_coconut.typing.Tuple[float, LinExpr])]])', _coconut.globals())  #241 (line in Coconut source)



class _coconut_union_NonLinExpr(_coconut.union_base):  #244 (line in Coconut source)
    """
    data NonLinExpr v n = UnaryApp UnaryOp (Expr v n) | MulExp (Expr v n) (Expr v n) | SinExp (Expr v n)
    """  #247 (line in Coconut source)
    __slots__ = ()  #244 (line in Coconut source)
    if TYPE_CHECKING:  #244 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UnaryApp], _coconut.typing.Type[MulExp], _coconut.typing.Type[SinExp]], ...]]'  #244 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NonLinExpr]]'  #244 (line in Coconut source)
    else:  #244 (line in Coconut source)
        _coconut_union_variants = ('UnaryApp', 'MulExp', 'SinExp')  #244 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_NonLinExpr = _coconut.class_named(_coconut_py_str('NonLinExpr'))(_coconut_union_NonLinExpr)  #244 (line in Coconut source)
class UnaryApp(_coconut_union_NonLinExpr, _coconut.NamedTuple("UnaryApp", [("op", 'UnaryOp'), ("x", 'Expr')]), _coconut.union_variant):  #248 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('op', 'x')  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        op: UnaryOp  #248 (line in Coconut source)
        x: Expr  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, x,) = _coconut.data_field_getters(2)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'x'))  #248 (line in Coconut source)
class MulExp(_coconut_union_NonLinExpr, _coconut.NamedTuple("MulExp", [("x", 'Expr'), ("y", 'Expr')]), _coconut.union_variant):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('x', 'y')  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        x: Expr  #249 (line in Coconut source)
        y: Expr  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #249 (line in Coconut source)
class SinExp(_coconut_union_NonLinExpr, _coconut.NamedTuple("SinExp", [("x", 'Expr')]), _coconut.union_variant):  #250 (line in Coconut source)
    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ('x',)  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        x: Expr  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #250 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    NonLinExpr: _coconut.typing.TypeAlias = UnaryApp | MulExp | SinExp  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    _coconut_union_NonLinExpr.__union_variants__ = (UnaryApp, MulExp, SinExp)  #244 (line in Coconut source)
    _coconut_union_NonLinExpr.__union__ = _coconut_union_NonLinExpr  #244 (line in Coconut source)
    NonLinExpr = _coconut_union_NonLinExpr  #244 (line in Coconut source)

if TYPE_CHECKING:  #253 (line in Coconut source)
    class _coconut_data_fields_Expr(_coconut.data_ops, _coconut.NamedTuple("Expr", [("linear", 'LinExpr'), ("trig", '_coconut.typing.Sequence[_TrigTerm]'), ("nonlinear", '_coconut.typing.Sequence[NonLinExpr]')])):  #253 (line in Coconut source)
        pass  #253 (line in Coconut source)
else:  #253 (line in Coconut source)
    _coconut_data_fields_Expr = _coconut.NamedTuple("Expr", [("linear", 'LinExpr'), ("trig", '_coconut.typing.Sequence[_TrigTerm]'), ("nonlinear", '_coconut.typing.Sequence[NonLinExpr]')])  #253 (line in Coconut source)
class Expr(  #253 (line in Coconut source)
    _coconut_data_fields_Expr, FloatingNumber):  #257 (line in Coconut source)
    """
    data Expr v n
    -- the sum of a linear part, sines with variables in their angles, and
    --  anything else. Numbers can be used as expressions too
    """  #262 (line in Coconut source)

    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('linear', 'trig', 'nonlinear')  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        linear: LinExpr  #253 (line in Coconut source)
        trig: _coconut.typing.Sequence[_TrigTerm]  #253 (line in Coconut source)
        nonlinear: _coconut.typing.Sequence[NonLinExpr]  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (linear, trig, nonlinear,) = _coconut.data_field_getters(3)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #253 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #253 (line in Coconut source)
        __iter_getitem__ = None  #253 (line in Coconut source)
    def __new__(cls,  #253 (line in Coconut source)
        linear: LinExpr,  #254 (line in Coconut source)
        trig: _coconut.typing.Sequence[_TrigTerm]=(),  #255 (line in Coconut source)
        nonlinear: _coconut.typing.Sequence[NonLinExpr]=()):  #256 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (linear, trig, nonlinear))  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #253 (line in Coconut source)
        _field_defaults = {"trig": __new__.__defaults__[0], "nonlinear": __new__.__defaults__[1]}  #253 (line in Coconut source)

    def __add__(self, other: T.Any) -> Expr:  #264 (line in Coconut source)
        (x, trig1, nl1), (y, trig2, nl2) = self, _expr(other)  #265 (line in Coconut source)
        return Expr(_add_linear(x, y), _merge(_add_sines, trig1, trig2), (*nl1, *nl2))  #266 (line in Coconut source)


    def __radd__(self, other: T.Any) -> Expr:  #268 (line in Coconut source)
        return _expr(other) + self  #268 (line in Coconut source)


    @_coconut_tco  #270 (line in Coconut source)
    def __mul__(self, other: T.Any) -> Expr:  #270 (line in Coconut source)
        return _coconut_tail_call_of(_multiply)(self, _expr(other))  #270 (line in Coconut source)


    @_coconut_tco  #272 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> Expr:  #272 (line in Coconut source)
        return _coconut_tail_call_of(_multiply)(_expr(other), self)  #272 (line in Coconut source)


    def __neg__(self) -> Expr:  #274 (line in Coconut source)
        return -1 * self  #274 (line in Coconut source)


    def __sub__(self, other: T.Any) -> Expr:  #276 (line in Coconut source)
        return self + -_expr(other)  #276 (line in Coconut source)


    def __rsub__(self, other: T.Any) -> Expr:  #278 (line in Coconut source)
        return _expr(other) + -self  #278 (line in Coconut source)


    def __truediv__(self, other: T.Any) -> Expr:  #280 (line in Coconut source)
        return self * _unary(Recip, _expr(other))  #280 (line in Coconut source)


    def __rtruediv__(self, other: T.Any) -> Expr:  #282 (line in Coconut source)
        return _expr(other) * _unary(Recip, self)  #282 (line in Coconut source)


    @_coconut_tco  #284 (line in Coconut source)
    def __pow__(self, power: T.Any) -> Expr:  #284 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Exp, _unary(Log, self) * power)  #284 (line in Coconut source)


    @_coconut_tco  #286 (line in Coconut source)
    def __rpow__(self, base: T.Any) -> Expr:  #286 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(  #286 (line in Coconut source)
            Exp, _unary(Log, _expr(base)) * self)  #287 (line in Coconut source)


    @_coconut_tco  #290 (line in Coconut source)
    def __abs__(self) -> Expr:  #290 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Abs, self)  #290 (line in Coconut source)


    @_coconut_tco  #292 (line in Coconut source)
    def __signum__(self) -> Expr:  #292 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Signum, self)  #292 (line in Coconut source)


    @_coconut_tco  #294 (line in Coconut source)
    def __exp__(self) -> Expr:  #294 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Exp, self)  #294 (line in Coconut source)


    @_coconut_tco  #296 (line in Coconut source)
    def __log__(self) -> Expr:  #296 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Log, self)  #296 (line in Coconut source)


    @_coconut_tco  #298 (line in Coconut source)
    def __sin__(self) -> Expr:  #298 (line in Coconut source)
        return _coconut_tail_call_of(_sine)(self)  #298 (line in Coconut source)


    @_coconut_tco  #300 (line in Coconut source)
    def __cos__(self) -> Expr:  #300 (line in Coconut source)
        return _coconut_tail_call_of(_sine)(self + _math.pi / 2)  #300 (line in Coconut source)


    @_coconut_tco  #302 (line in Coconut source)
    def __tan__(self) -> Expr:  #302 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Tan, self)  #302 (line in Coconut source)


    @_coconut_tco  #304 (line in Coconut source)
    def __asin__(self) -> Expr:  #304 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Asin, self)  #304 (line in Coconut source)


    @_coconut_tco  #306 (line in Coconut source)
    def __acos__(self) -> Expr:  #306 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Acos, self)  #306 (line in Coconut source)


    @_coconut_tco  #308 (line in Coconut source)
    def __atan__(self) -> Expr:  #308 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Atan, self)  #308 (line in Coconut source)


    @_coconut_tco  #310 (line in Coconut source)
    def __sinh__(self) -> Expr:  #310 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Sinh, self)  #310 (line in Coconut source)


    @_coconut_tco  #312 (line in Coconut source)
    def __cosh__(self) -> Expr:  #312 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Cosh, self)  #312 (line in Coconut source)


    @_coconut_tco  #314 (line in Coconut source)
    def __tanh__(self) -> Expr:  #314 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Tanh, self)  #314 (line in Coconut source)


    @_coconut_tco  #316 (line in Coconut source)
    def __asinh__(self) -> Expr:  #316 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Asinh, self)  #316 (line in Coconut source)


    @_coconut_tco  #318 (line in Coconut source)
    def __acosh__(self) -> Expr:  #318 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Acosh, self)  #318 (line in Coconut source)


    @_coconut_tco  #320 (line in Coconut source)
    def __atanh__(self) -> Expr:  #320 (line in Coconut source)
        return _coconut_tail_call_of(_unary)(Atanh, self)  #320 (line in Coconut source)


    @_coconut_tco  #322 (line in Coconut source)
    def __show__(self) -> str:  #322 (line in Coconut source)
        return _coconut_tail_call_of(_shown)(toSimple(self))  #322 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('linear', 'trig', 'nonlinear'))  #322 (line in Coconut source)

if TYPE_CHECKING:  #325 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    def _expr(x: T.Any) -> Expr:  #325 (line in Coconut source)

        if _coconut.isinstance(x, Expr):  #327 (line in Coconut source)
            _coconut_case_x_9 = x  #327 (line in Coconut source)
            return _coconut_case_x_9  #327 (line in Coconut source)
        return makeConstant(x)  #328 (line in Coconut source)


else:  #325 (line in Coconut source)
    @_coconut_tco  #325 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Expr'})  #325 (line in Coconut source)
    def _expr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #325 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #325 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #325 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #325 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #325 (line in Coconut source)
        if not _coconut_match_check_3:  #327 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #327 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #327 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #327 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Expr):  #327 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_45  #327 (line in Coconut source)
                    if not _coconut_match_kwargs:  #327 (line in Coconut source)
                        _coconut_match_check_3 = True  #327 (line in Coconut source)
            if _coconut_match_check_3:  #327 (line in Coconut source)
                x = _coconut_match_set_name_x  #327 (line in Coconut source)

                return x  #327 (line in Coconut source)

        if not _coconut_match_check_3:  #328 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #328 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #328 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #328 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_46  #328 (line in Coconut source)
                if not _coconut_match_kwargs:  #328 (line in Coconut source)
                    _coconut_match_check_3 = True  #328 (line in Coconut source)
            if _coconut_match_check_3:  #328 (line in Coconut source)
                x = _coconut_match_set_name_x  #328 (line in Coconut source)

                return _coconut_tail_call_of(makeConstant)(x)  #328 (line in Coconut source)



        if _coconut_match_check_3 is False:  #325 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expr', _coconut_match_args, _coconut_match_kwargs)  #325 (line in Coconut source)




def makeConstant(n: float) -> Expr:  #331 (line in Coconut source)
    """
    makeConstant :: n -> Expr v n
    """  #334 (line in Coconut source)
    return Expr(LinExpr(n, ()))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeConstant)  #331 (line in Coconut source)


def makeVariable(v: T.Any) -> Expr:  #338 (line in Coconut source)
    """
    makeVariable :: Num n => v -> Expr v n
    """  #341 (line in Coconut source)
    return Expr(LinExpr(0, ((v, 1),)))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeVariable)  #338 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def toSimple(e: Expr) -> SimpleExpr:  #345 (line in Coconut source)
    """
    toSimple :: Expr v n -> SimpleExpr v n
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_simple_sum)([  #349 (line in Coconut source)
            _linear_to_simple(e.linear),  #351 (line in Coconut source)
            _simple_sum([  #352 (line in Coconut source)
                SEBin(  #353 (line in Coconut source)
                    Mul,  #354 (line in Coconut source)
                    _linear_to_simple(amplitude),  #355 (line in Coconut source)
                    SEUn(Sin, _linear_to_simple(LinExpr(alpha, theta))))  #356 (line in Coconut source)
                for theta, sines in e.trig  #358 (line in Coconut source)
                for alpha, amplitude in sines]),  #359 (line in Coconut source)
            _simple_sum(map(_nonlinear_to_simple, e.nonlinear))])  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSimple)  #345 (line in Coconut source)


def _simple_sum(es: _coconut.typing.Iterable[SimpleExpr]) -> SimpleExpr:  #366 (line in Coconut source)
    """What's zero is left out."""  #367 (line in Coconut source)
    _coconut_where_parts_0 = [e for e in es if e != Const(0)]  #369 (line in Coconut source)


    return reduce(lambda x, y: SEBin(Add, x, y), _coconut_where_parts_0) if _coconut_where_parts_0 else Const(0)  #368 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple_sum)  #366 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def _linear_to_simple(x: LinExpr) -> SimpleExpr:  #372 (line in Coconut source)
    return _coconut_tail_call_of(_simple_sum)([  #372 (line in Coconut source)
        Const(x.constant),  #373 (line in Coconut source)
        *(Var(v) if c == 1 else SEBin(Mul, Const(c), Var(v)) for v, c in x.terms)])  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linear_to_simple)  #372 (line in Coconut source)


if TYPE_CHECKING:  #378 (line in Coconut source)
    def _nonlinear_to_simple(e: NonLinExpr) -> SimpleExpr:  #378 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #378 (line in Coconut source)
            if _coconut.isinstance(e, UnaryApp) or _coconut.isinstance(e, MulExp) or _coconut.isinstance(e, SinExp):  #378 (line in Coconut source)
                pass  #378 (line in Coconut source)
            else:  #378 (line in Coconut source)
                _coconut.match_must_be_total(e)  #378 (line in Coconut source)
        if _coconut.isinstance(e, UnaryApp):  #380 (line in Coconut source)
            op = e.op  #380 (line in Coconut source)
            _coconut_case_e_1 = e.x  #380 (line in Coconut source)
            return SEUn(op, toSimple(_coconut_case_e_1))  #380 (line in Coconut source)
        if _coconut.isinstance(e, MulExp):  #381 (line in Coconut source)
            x = e.x  #381 (line in Coconut source)
            y = e.y  #381 (line in Coconut source)
            return SEBin(Mul, toSimple(x), toSimple(y))  #381 (line in Coconut source)
        if _coconut.isinstance(e, SinExp):  #382 (line in Coconut source)
            _coconut_case_e_2 = e.x  #382 (line in Coconut source)
            return SEUn(Sin, toSimple(_coconut_case_e_2))  #382 (line in Coconut source)


        raise _coconut.NotImplementedError  #378 (line in Coconut source)
else:  #378 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'NonLinExpr', "return": 'SimpleExpr'})  #378 (line in Coconut source)
    def _nonlinear_to_simple(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #378 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #378 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #378 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #378 (line in Coconut source)
        if not _coconut_match_check_4:  #380 (line in Coconut source)
            if _coconut_match_args_len == 1:  #380 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #380 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, UnaryApp):  #380 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is UnaryApp and _coconut.len(_coconut_match_temp_47) == 2 else _coconut_match_data_fields(_coconut_match_temp_47, UnaryApp, 'UnaryApp', 2)  #380 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #380 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_48[0]  #380 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_48[1]  #380 (line in Coconut source)
                        if not _coconut_match_kwargs:  #380 (line in Coconut source)
                            _coconut_match_check_4 = True  #380 (line in Coconut source)
            if _coconut_match_check_4:  #380 (line in Coconut source)
                op = _coconut_match_set_name_op  #380 (line in Coconut source)
                e = _coconut_match_set_name_e  #380 (line in Coconut source)

                return SEUn(op, toSimple(e))  #380 (line in Coconut source)

        if not _coconut_match_check_4:  #381 (line in Coconut source)
            if _coconut_match_args_len == 1:  #381 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #381 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, MulExp):  #381 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is MulExp and _coconut.len(_coconut_match_temp_49) == 2 else _coconut_match_data_fields(_coconut_match_temp_49, MulExp, 'MulExp', 2)  #381 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #381 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_50[0]  #381 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_50[1]  #381 (line in Coconut source)
                        if not _coconut_match_kwargs:  #381 (line in Coconut source)
                            _coconut_match_check_4 = True  #381 (line in Coconut source)
            if _coconut_match_check_4:  #381 (line in Coconut source)
                x = _coconut_match_set_name_x  #381 (line in Coconut source)
                y = _coconut_match_set_name_y  #381 (line in Coconut source)

                return SEBin(Mul, toSimple(x), toSimple(y))  #381 (line in Coconut source)

        if not _coconut_match_check_4:  #382 (line in Coconut source)
            if _coconut_match_args_len == 1:  #382 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, SinExp):  #382 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is SinExp and _coconut.len(_coconut_match_temp_51) == 1 else _coconut_match_data_fields(_coconut_match_temp_51, SinExp, 'SinExp', 1)  #382 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #382 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_52[0]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_4 = True  #382 (line in Coconut source)
            if _coconut_match_check_4:  #382 (line in Coconut source)
                e = _coconut_match_set_name_e  #382 (line in Coconut source)

                return SEUn(Sin, toSimple(e))  #382 (line in Coconut source)



        if _coconut_match_check_4 is False:  #378 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _nonlinear_to_simple', _coconut_match_args, _coconut_match_kwargs)  #378 (line in Coconut source)




@_coconut_tco  #385 (line in Coconut source)
def hasVar(v: T.Any, e: Expr) -> bool:  #385 (line in Coconut source)
    """
    hasVar :: v -> Expr v t -> Bool
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(_evaluated)(const(False), (_coconut_complex_partial(_coconut.operator.eq, {1: v}, 2, ())), lambda op, x, y: x or y, lambda op, x: x, toSimple(e))  #389 (line in Coconut source)


# arithmetic:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasVar)  #385 (line in Coconut source)


def _merge(  #395 (line in Coconut source)
    join: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #396 (line in Coconut source)
    xs: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])],  #397 (line in Coconut source)
    ys: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, T.Any])]:  #398 (line in Coconut source)
    """Adds lists that are in the order of their keys."""  #400 (line in Coconut source)
    there, others = dict(xs), dict(ys)  #401 (line in Coconut source)
    return tuple((  #402 (line in Coconut source)
            (k,  #404 (line in Coconut source)
            join(there[k], others[k])  #405 (line in Coconut source)
            if k in there and k in others  #406 (line in Coconut source)
            else there[k] if k in there else others[k])  #407 (line in Coconut source)
        for k in sorted({**there, **others})))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merge)  #395 (line in Coconut source)


def _add_linear(x: LinExpr, y: LinExpr) -> LinExpr:  #413 (line in Coconut source)
    return LinExpr(  #413 (line in Coconut source)
        x.constant + y.constant,  #414 (line in Coconut source)
        tuple(((v, c) for v, c in _merge((_coconut.operator.add), x.terms, y.terms) if c)))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_linear)  #413 (line in Coconut source)


def _scaled(c: float, x: LinExpr) -> LinExpr:  #419 (line in Coconut source)
    return LinExpr(  #419 (line in Coconut source)
        c * x.constant, tuple(((v, c * d) for v, d in x.terms)))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scaled)  #419 (line in Coconut source)


def _add_sines(xs: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, LinExpr])], ys: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, LinExpr])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[float, LinExpr])]:  #424 (line in Coconut source)
    return reduce(lambda done, x: _add_sine(x, done), reversed(xs), ys)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_sines)  #424 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def _add_sine(x: (_coconut.typing.Tuple[float, LinExpr]), ys: _coconut.typing.Sequence[(_coconut.typing.Tuple[float, LinExpr])]) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[float, LinExpr])]:  #428 (line in Coconut source)
    """Adds a sine to others with the same variables in their angles."""  #429 (line in Coconut source)
    while True:  #428 (line in Coconut source)
        if not ys:  #430 (line in Coconut source)
            return (x,)  #431 (line in Coconut source)
        y, *rest = ys  #432 (line in Coconut source)
        both = _one_sine(x, y)  #433 (line in Coconut source)
        if both is None:  #434 (line in Coconut source)
            return (y, *_add_sine(x, tuple(rest)))  #435 (line in Coconut source)
        if both[1] == LinExpr(0, ()):  #438 (line in Coconut source)
            return tuple(rest)  #438 (line in Coconut source)
        try:  #439 (line in Coconut source)
            _coconut_tre_check_0 = _add_sine is _coconut_recursive_func_1  #439 (line in Coconut source)
        except _coconut.NameError:  #439 (line in Coconut source)
            _coconut_tre_check_0 = False  #439 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #439 (line in Coconut source)
            (x, ys,) = (both, tuple(rest),)  #439 (line in Coconut source)
            continue  #439 (line in Coconut source)
        else:  #439 (line in Coconut source)
            return _coconut_tail_call_of(_add_sine)(both, tuple(rest))  #439 (line in Coconut source)
        return None  #428 (line in Coconut source)


_coconut_recursive_func_1 = _add_sine  #428 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_sine)  #428 (line in Coconut source)


def _one_sine(x: (_coconut.typing.Tuple[float, LinExpr]), y: (_coconut.typing.Tuple[float, LinExpr])) -> _coconut.typing.Optional[(_coconut.typing.Tuple[float, LinExpr])]:  #443 (line in Coconut source)
    """Two sines as one, if their amplitudes are multiples of each other."""  #444 (line in Coconut source)
    (alpha, n), (beta, m) = x, y  #445 (line in Coconut source)
    if alpha == beta:  #446 (line in Coconut source)
        return (alpha, _add_linear(n, m))  #447 (line in Coconut source)
    r = _ratio(n, m)  #448 (line in Coconut source)
    if r is None:  #449 (line in Coconut source)
        return None  #450 (line in Coconut source)
    up = r * _math.sin(alpha) + _math.sin(beta)  #451 (line in Coconut source)
    along = r * _math.cos(alpha) + _math.cos(beta)  #452 (line in Coconut source)
    return (_math.atan2(up, along), _scaled(_math.hypot(up, along), m))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_sine)  #443 (line in Coconut source)


def _ratio(x: LinExpr, y: LinExpr) -> _coconut.typing.Optional[float]:  #456 (line in Coconut source)
    """What one is when it's divided by the other, if that's a number."""  #457 (line in Coconut source)
    _coconut_where_xs_0, _coconut_where_ys_0 = [(None, x.constant), *x.terms], [(None, y.constant), *y.terms]  #464 (line in Coconut source)
    _coconut_where_r_0 = next((c / d for (_, c), (_, d) in zip(_coconut_where_xs_0, _coconut_where_ys_0) if c and d), 0)  #465 (line in Coconut source)


    return (_coconut_where_r_0 if  #458 (line in Coconut source)
        [v for v, _ in _coconut_where_xs_0] == [v for v, _ in _coconut_where_ys_0]  #460 (line in Coconut source)
        and all((abs(c - d * _coconut_where_r_0) <= abs(c) * 2e-50 for (_, c), (_, d) in zip(_coconut_where_xs_0, _coconut_where_ys_0)))  #461 (line in Coconut source)
        else None)  #462 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ratio)  #456 (line in Coconut source)


if TYPE_CHECKING:  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    def _multiply(x: Expr, y: Expr) -> Expr:  #468 (line in Coconut source)

        if _coconut.isinstance(x, Expr) and _coconut.isinstance(x.linear, LinExpr) and _coconut.isinstance(x.linear.terms, _coconut.abc.Sequence) and not _coconut.isinstance(x.linear.terms, (_coconut.str, _coconut.bytes)) and _coconut.len(x.linear.terms) == 0 and _coconut.isinstance(x.trig, _coconut.abc.Sequence) and not _coconut.isinstance(x.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(x.trig) == 0 and _coconut.isinstance(x.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(x.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(x.nonlinear) == 0 and _coconut.isinstance(y, Expr) and _coconut.isinstance(y.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(y.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(y.nonlinear) == 0 and _coconut.bool():  #470 (line in Coconut source)
            _coconut_case_c_0 = x.linear.constant  #470 (line in Coconut source)
            _coconut_case_lin_0 = y.linear  #470 (line in Coconut source)
            _coconut_case_trig_0 = y.trig  #470 (line in Coconut source)
            return Expr(  #470 (line in Coconut source)
                _scaled(_coconut_case_c_0, _coconut_case_lin_0),  #471 (line in Coconut source)
                tuple(  #472 (line in Coconut source)
                    ((theta, tuple(((alpha, _scaled(_coconut_case_c_0, n)) for alpha, n in sines)))  #473 (line in Coconut source)
                    for theta, sines in _coconut_case_trig_0)) if _coconut_case_c_0 else ())  #474 (line in Coconut source)
        if _coconut.isinstance(x, Expr) and _coconut.isinstance(x.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(x.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(x.nonlinear) == 0 and _coconut.isinstance(y, Expr) and _coconut.isinstance(y.linear, LinExpr) and _coconut.isinstance(y.linear.terms, _coconut.abc.Sequence) and not _coconut.isinstance(y.linear.terms, (_coconut.str, _coconut.bytes)) and _coconut.len(y.linear.terms) == 0 and _coconut.isinstance(y.trig, _coconut.abc.Sequence) and not _coconut.isinstance(y.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(y.trig) == 0 and _coconut.isinstance(y.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(y.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(y.nonlinear) == 0 and _coconut.bool():  #477 (line in Coconut source)
            _coconut_case_x_10 = x  #477 (line in Coconut source)
            _coconut_case_c_1 = y  #477 (line in Coconut source)
            return _multiply(_coconut_case_c_1, _coconut_case_x_10)  #477 (line in Coconut source)
        if _coconut.isinstance(x, Expr) and _coconut.isinstance(x.trig, _coconut.abc.Sequence) and not _coconut.isinstance(x.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(x.trig) == 0 and _coconut.isinstance(x.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(x.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(x.nonlinear) == 0 and _coconut.isinstance(y, Expr) and _coconut.isinstance(y.linear, LinExpr) and _coconut.isinstance(y.linear.terms, _coconut.abc.Sequence) and not _coconut.isinstance(y.linear.terms, (_coconut.str, _coconut.bytes)) and _coconut.len(y.linear.terms) == 0 and _coconut.isinstance(y.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(y.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(y.nonlinear) == 0 and _coconut.bool():  #478 (line in Coconut source)
            _coconut_case_lin_1 = x.linear  #478 (line in Coconut source)
            _coconut_case_c_2 = y.linear.constant  #478 (line in Coconut source)
            _coconut_case_trig_1 = y.trig  #478 (line in Coconut source)
            return _times_sines(_coconut_case_lin_1, _coconut_case_c_2, _coconut_case_trig_1)  #478 (line in Coconut source)
        if _coconut.isinstance(x, Expr) and _coconut.isinstance(x.linear, LinExpr) and _coconut.isinstance(x.linear.terms, _coconut.abc.Sequence) and not _coconut.isinstance(x.linear.terms, (_coconut.str, _coconut.bytes)) and _coconut.len(x.linear.terms) == 0 and _coconut.isinstance(x.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(x.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(x.nonlinear) == 0 and _coconut.isinstance(y, Expr) and _coconut.isinstance(y.trig, _coconut.abc.Sequence) and not _coconut.isinstance(y.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(y.trig) == 0 and _coconut.isinstance(y.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(y.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(y.nonlinear) == 0 and _coconut.bool():  #479 (line in Coconut source)
            _coconut_case_c_3 = x.linear.constant  #479 (line in Coconut source)
            _coconut_case_trig_2 = x.trig  #479 (line in Coconut source)
            _coconut_case_lin_2 = y.linear  #479 (line in Coconut source)
            return _times_sines(_coconut_case_lin_2, _coconut_case_c_3, _coconut_case_trig_2)  #479 (line in Coconut source)
        return Expr(LinExpr(0, ()), (), (MulExp(x, y),))  #480 (line in Coconut source)


else:  #468 (line in Coconut source)
    @_coconut_tco  #468 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Expr', "y": 'Expr', "return": 'Expr'})  #468 (line in Coconut source)
    def _multiply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #468 (line in Coconut source)

        while True:  #468 (line in Coconut source)
            _coconut_match_check_5 = False  # type: _coconut.bool  #468 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #468 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #468 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #468 (line in Coconut source)
            if not _coconut_match_check_5:  #470 (line in Coconut source)
                if not TYPE_CHECKING:  #470 (line in Coconut source)
                    _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Expr)) if _coconut_match_args_len == 2 else False  #470 (line in Coconut source)
                    _coconut_case_fact_3 = (_coconut.isinstance(_coconut_match_args[1], Expr)) if _coconut_case_fact_2 else False  #470 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_3:  #470 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #470 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_args[0]  #470 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_args[1]  #470 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_53, Expr))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_54, Expr))):  #470 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut_match_data_fields(_coconut_match_temp_53, Expr, 'Expr', 3)  #470 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_54, Expr, 'Expr', 3)  #470 (line in Coconut source)
                            if (_coconut_match_temp_55 is not None) and (_coconut_match_temp_56 is not None):  #470 (line in Coconut source)
                                _coconut_match_temp_57 = _coconut_match_temp_55[0]  #470 (line in Coconut source)
                                _coconut_match_temp_58 = _coconut_match_temp_55[1]  #470 (line in Coconut source)
                                _coconut_match_temp_59 = _coconut_match_temp_55[2]  #470 (line in Coconut source)
                                _coconut_match_set_name_lin = _coconut_match_temp_56[0]  #470 (line in Coconut source)
                                _coconut_match_set_name_trig = _coconut_match_temp_56[1]  #470 (line in Coconut source)
                                _coconut_match_temp_60 = _coconut_match_temp_56[2]  #470 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_57, LinExpr)) and ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_58, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_58) == 0) and ((_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list) or _coconut.isinstance(_coconut_match_temp_59, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_59, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_59) == 0) and ((_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list) or _coconut.isinstance(_coconut_match_temp_60, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_60, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_60) == 0):  #470 (line in Coconut source)
                                    _coconut_match_temp_61 = _coconut_match_temp_57 if _coconut_type(_coconut_match_temp_57) is LinExpr and _coconut.len(_coconut_match_temp_57) == 2 else _coconut_match_data_fields(_coconut_match_temp_57, LinExpr, 'LinExpr', 2)  #470 (line in Coconut source)
                                    if _coconut_match_temp_61 is not None:  #470 (line in Coconut source)
                                        _coconut_match_set_name_c = _coconut_match_temp_61[0]  #470 (line in Coconut source)
                                        _coconut_match_temp_62 = _coconut_match_temp_61[1]  #470 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list) or _coconut.isinstance(_coconut_match_temp_62, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_62, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_62) == 0):  #470 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #470 (line in Coconut source)
                                                _coconut_match_check_5 = True  #470 (line in Coconut source)
                    if _coconut_match_check_5:  #470 (line in Coconut source)
                        c = _coconut_match_set_name_c  #470 (line in Coconut source)
                        lin = _coconut_match_set_name_lin  #470 (line in Coconut source)
                        trig = _coconut_match_set_name_trig  #470 (line in Coconut source)
                        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_62, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_62, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_59, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_59, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_59, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_60, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_60, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_60, _coconut.str_like_types)):  #470 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Expr(LinExpr(c, ()), (), ()), Expr(lin, trig, ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #470 (line in Coconut source)

                        return Expr(  #470 (line in Coconut source)
                            _scaled(c, lin),  #471 (line in Coconut source)
                            tuple(  #472 (line in Coconut source)
                                ((theta, tuple(((alpha, _scaled(c, n)) for alpha, n in sines)))  #473 (line in Coconut source)
                                for theta, sines in trig))  #474 (line in Coconut source)
                            if c else ())  #475 (line in Coconut source)

            if not _coconut_match_check_5:  #477 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #477 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("c" in _coconut_match_kwargs)):  #477 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #477 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("c")  #477 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_63, Expr)) and (_coconut.isinstance(_coconut_match_temp_64, Expr)):  #477 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_63  #477 (line in Coconut source)
                        _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_63, Expr, 'Expr', 3)  #477 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_64  #477 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_64, Expr, 'Expr', 3)  #477 (line in Coconut source)
                        if (_coconut_match_temp_65 is not None) and (_coconut_match_temp_66 is not None):  #477 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut_match_temp_65[2]  #477 (line in Coconut source)
                            _coconut_match_temp_68 = _coconut_match_temp_66[0]  #477 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut_match_temp_66[1]  #477 (line in Coconut source)
                            _coconut_match_temp_70 = _coconut_match_temp_66[2]  #477 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list) or _coconut.isinstance(_coconut_match_temp_67, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_67, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_67) == 0) and (_coconut.isinstance(_coconut_match_temp_68, LinExpr)) and ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_69, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_69) == 0) and ((_coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_70, _coconut.list) or _coconut.isinstance(_coconut_match_temp_70, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_70, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_70) == 0):  #477 (line in Coconut source)
                                _coconut_match_temp_71 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is LinExpr and _coconut.len(_coconut_match_temp_68) == 2 else _coconut_match_data_fields(_coconut_match_temp_68, LinExpr, 'LinExpr', 2)  #477 (line in Coconut source)
                                if _coconut_match_temp_71 is not None:  #477 (line in Coconut source)
                                    _coconut_match_temp_72 = _coconut_match_temp_71[1]  #477 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list) or _coconut.isinstance(_coconut_match_temp_72, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_72, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_72) == 0):  #477 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #477 (line in Coconut source)
                                            _coconut_match_check_5 = True  #477 (line in Coconut source)
                if _coconut_match_check_5:  #477 (line in Coconut source)
                    x = _coconut_match_set_name_x  #477 (line in Coconut source)
                    c = _coconut_match_set_name_c  #477 (line in Coconut source)
                    if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_67, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_67, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_72, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_72, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_70, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_70, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_70, _coconut.str_like_types)):  #477 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Expr(_, _, ()) as x, Expr(LinExpr(_, ()), (), ()) as c)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #477 (line in Coconut source)

                    try:  #477 (line in Coconut source)
                        _coconut_tre_check_0 = _multiply is _coconut_recursive_func_2  #477 (line in Coconut source)
                    except _coconut.NameError:  #477 (line in Coconut source)
                        _coconut_tre_check_0 = False  #477 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #477 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (c, x,), {}  #477 (line in Coconut source)
                        continue  #477 (line in Coconut source)
                    else:  #477 (line in Coconut source)
                        return _coconut_tail_call_of(_multiply)(c, x)  #477 (line in Coconut source)


            if not _coconut_match_check_5:  #478 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_3:  #478 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #478 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #478 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_args[0]  #478 (line in Coconut source)
                        _coconut_match_temp_74 = _coconut_match_args[1]  #478 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_73, Expr))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_74, Expr))):  #478 (line in Coconut source)
                            _coconut_match_temp_75 = _coconut_match_data_fields(_coconut_match_temp_73, Expr, 'Expr', 3)  #478 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut_match_data_fields(_coconut_match_temp_74, Expr, 'Expr', 3)  #478 (line in Coconut source)
                            if (_coconut_match_temp_75 is not None) and (_coconut_match_temp_76 is not None):  #478 (line in Coconut source)
                                _coconut_match_set_name_lin = _coconut_match_temp_75[0]  #478 (line in Coconut source)
                                _coconut_match_temp_77 = _coconut_match_temp_75[1]  #478 (line in Coconut source)
                                _coconut_match_temp_78 = _coconut_match_temp_75[2]  #478 (line in Coconut source)
                                _coconut_match_temp_79 = _coconut_match_temp_76[0]  #478 (line in Coconut source)
                                _coconut_match_set_name_trig = _coconut_match_temp_76[1]  #478 (line in Coconut source)
                                _coconut_match_temp_80 = _coconut_match_temp_76[2]  #478 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_77, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_77, _coconut.list) or _coconut.isinstance(_coconut_match_temp_77, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_77, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_77) == 0) and ((_coconut.isinstance(_coconut_match_temp_78, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_78, _coconut.list) or _coconut.isinstance(_coconut_match_temp_78, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_78, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_78) == 0) and (_coconut.isinstance(_coconut_match_temp_79, LinExpr)) and ((_coconut.isinstance(_coconut_match_temp_80, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_80, _coconut.list) or _coconut.isinstance(_coconut_match_temp_80, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_80, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_80) == 0):  #478 (line in Coconut source)
                                    _coconut_match_temp_81 = _coconut_match_temp_79 if _coconut_type(_coconut_match_temp_79) is LinExpr and _coconut.len(_coconut_match_temp_79) == 2 else _coconut_match_data_fields(_coconut_match_temp_79, LinExpr, 'LinExpr', 2)  #478 (line in Coconut source)
                                    if _coconut_match_temp_81 is not None:  #478 (line in Coconut source)
                                        _coconut_match_set_name_c = _coconut_match_temp_81[0]  #478 (line in Coconut source)
                                        _coconut_match_temp_82 = _coconut_match_temp_81[1]  #478 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list) or _coconut.isinstance(_coconut_match_temp_82, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_82, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_82) == 0):  #478 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #478 (line in Coconut source)
                                                _coconut_match_check_5 = True  #478 (line in Coconut source)
                    if _coconut_match_check_5:  #478 (line in Coconut source)
                        lin = _coconut_match_set_name_lin  #478 (line in Coconut source)
                        c = _coconut_match_set_name_c  #478 (line in Coconut source)
                        trig = _coconut_match_set_name_trig  #478 (line in Coconut source)
                        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_77, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_77, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_77, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_78, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_78, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_78, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_82, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_82, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_82, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_80, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_80, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_80, _coconut.str_like_types)):  #478 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Expr(lin, (), ()), Expr(LinExpr(c, ()), trig, ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #478 (line in Coconut source)

                        return _coconut_tail_call_of(_times_sines)(lin, c, trig)  #478 (line in Coconut source)

            if not _coconut_match_check_5:  #479 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_3:  #479 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #479 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #479 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut_match_args[0]  #479 (line in Coconut source)
                        _coconut_match_temp_84 = _coconut_match_args[1]  #479 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_83, Expr))) and ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_84, Expr))):  #479 (line in Coconut source)
                            _coconut_match_temp_85 = _coconut_match_data_fields(_coconut_match_temp_83, Expr, 'Expr', 3)  #479 (line in Coconut source)
                            _coconut_match_temp_86 = _coconut_match_data_fields(_coconut_match_temp_84, Expr, 'Expr', 3)  #479 (line in Coconut source)
                            if (_coconut_match_temp_85 is not None) and (_coconut_match_temp_86 is not None):  #479 (line in Coconut source)
                                _coconut_match_temp_87 = _coconut_match_temp_85[0]  #479 (line in Coconut source)
                                _coconut_match_set_name_trig = _coconut_match_temp_85[1]  #479 (line in Coconut source)
                                _coconut_match_temp_88 = _coconut_match_temp_85[2]  #479 (line in Coconut source)
                                _coconut_match_set_name_lin = _coconut_match_temp_86[0]  #479 (line in Coconut source)
                                _coconut_match_temp_89 = _coconut_match_temp_86[1]  #479 (line in Coconut source)
                                _coconut_match_temp_90 = _coconut_match_temp_86[2]  #479 (line in Coconut source)
                                if (_coconut.isinstance(_coconut_match_temp_87, LinExpr)) and ((_coconut.isinstance(_coconut_match_temp_88, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_88, _coconut.list) or _coconut.isinstance(_coconut_match_temp_88, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_88, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_88) == 0) and ((_coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_89, _coconut.list) or _coconut.isinstance(_coconut_match_temp_89, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_89, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_89) == 0) and ((_coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_90, _coconut.list) or _coconut.isinstance(_coconut_match_temp_90, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_90, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_90) == 0):  #479 (line in Coconut source)
                                    _coconut_match_temp_91 = _coconut_match_temp_87 if _coconut_type(_coconut_match_temp_87) is LinExpr and _coconut.len(_coconut_match_temp_87) == 2 else _coconut_match_data_fields(_coconut_match_temp_87, LinExpr, 'LinExpr', 2)  #479 (line in Coconut source)
                                    if _coconut_match_temp_91 is not None:  #479 (line in Coconut source)
                                        _coconut_match_set_name_c = _coconut_match_temp_91[0]  #479 (line in Coconut source)
                                        _coconut_match_temp_92 = _coconut_match_temp_91[1]  #479 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list) or _coconut.isinstance(_coconut_match_temp_92, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_92, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_92) == 0):  #479 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #479 (line in Coconut source)
                                                _coconut_match_check_5 = True  #479 (line in Coconut source)
                    if _coconut_match_check_5:  #479 (line in Coconut source)
                        c = _coconut_match_set_name_c  #479 (line in Coconut source)
                        trig = _coconut_match_set_name_trig  #479 (line in Coconut source)
                        lin = _coconut_match_set_name_lin  #479 (line in Coconut source)
                        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_92, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_92, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_92, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_88, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_88, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_88, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_89, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_89, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_89, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_90, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_90, _coconut.str_like_types)):  #479 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Expr(LinExpr(c, ()), trig, ()), Expr(lin, (), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #479 (line in Coconut source)

                        return _coconut_tail_call_of(_times_sines)(lin, c, trig)  #479 (line in Coconut source)

            if not _coconut_match_check_5:  #480 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #480 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #480 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #480 (line in Coconut source)
                    _coconut_match_temp_94 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #480 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_93  #480 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_94  #480 (line in Coconut source)
                    if not _coconut_match_kwargs:  #480 (line in Coconut source)
                        _coconut_match_check_5 = True  #480 (line in Coconut source)
                if _coconut_match_check_5:  #480 (line in Coconut source)
                    x = _coconut_match_set_name_x  #480 (line in Coconut source)
                    y = _coconut_match_set_name_y  #480 (line in Coconut source)

                    return Expr(LinExpr(0, ()), (), (MulExp(x, y),))  #480 (line in Coconut source)



            if _coconut_match_check_5 is False:  #468 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _multiply', _coconut_match_args, _coconut_match_kwargs)  #468 (line in Coconut source)
            return None  #468 (line in Coconut source)

    _coconut_recursive_func_2 = _multiply  #468 (line in Coconut source)



def _times_sines(lin: LinExpr, c: float, trig: _coconut.typing.Sequence[_TrigTerm]) -> Expr:  #483 (line in Coconut source)
    return reduce(  #483 (line in Coconut source)
        (_coconut.operator.add), (  #484 (line in Coconut source)
            _times_sine(lin, theta, alpha, amplitude)  #486 (line in Coconut source)
            for theta, sines in trig  #487 (line in Coconut source)
            for alpha, amplitude in sines),  #488 (line in Coconut source)
        Expr(_scaled(c, lin)))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_times_sines)  #483 (line in Coconut source)


if TYPE_CHECKING:  #494 (line in Coconut source)
    @_coconut_tco  #494 (line in Coconut source)
    def _times_sine(lin: LinExpr, theta: _Terms, alpha: float, amplitude: LinExpr) -> Expr:  #494 (line in Coconut source)

        if _coconut.isinstance(amplitude, LinExpr) and _coconut.isinstance(amplitude.terms, _coconut.abc.Sequence) and not _coconut.isinstance(amplitude.terms, (_coconut.str, _coconut.bytes)) and _coconut.len(amplitude.terms) == 0 and _coconut.bool():  #496 (line in Coconut source)
            c = amplitude.constant  #496 (line in Coconut source)
            return _one_term(theta, alpha, _scaled(c, lin))  #496 (line in Coconut source)
        return Expr(  #497 (line in Coconut source)
            LinExpr(0, ()), (), (MulExp(_one_term(theta, alpha, amplitude), Expr(lin)),))  #498 (line in Coconut source)


else:  #494 (line in Coconut source)
    @_coconut_tco  #494 (line in Coconut source)
    @_coconut_match_params('0 lin, theta, alpha, amplitude', {"lin": 'LinExpr', "theta": '_Terms', "alpha": 'float', "amplitude": 'LinExpr', "return": 'Expr'})  #494 (line in Coconut source)
    def _times_sine(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #494 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #494 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #494 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #494 (line in Coconut source)
        if not _coconut_match_check_6:  #496 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("lin" not in _coconut_match_kwargs) and ("theta" not in _coconut_match_kwargs) and ("alpha" not in _coconut_match_kwargs):  #496 (line in Coconut source)
                _coconut_match_set_name_lin = _coconut_match_args[0]  #496 (line in Coconut source)
                _coconut_match_set_name_theta = _coconut_match_args[1]  #496 (line in Coconut source)
                _coconut_match_set_name_alpha = _coconut_match_args[2]  #496 (line in Coconut source)
                _coconut_match_temp_95 = _coconut_match_args[3]  #496 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_95, LinExpr):  #496 (line in Coconut source)
                    _coconut_match_temp_96 = _coconut_match_temp_95 if _coconut_type(_coconut_match_temp_95) is LinExpr and _coconut.len(_coconut_match_temp_95) == 2 else _coconut_match_data_fields(_coconut_match_temp_95, LinExpr, 'LinExpr', 2)  #496 (line in Coconut source)
                    if _coconut_match_temp_96 is not None:  #496 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_96[0]  #496 (line in Coconut source)
                        _coconut_match_temp_97 = _coconut_match_temp_96[1]  #496 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list) or _coconut.isinstance(_coconut_match_temp_97, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_97, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_97) == 0):  #496 (line in Coconut source)
                            if not _coconut_match_kwargs:  #496 (line in Coconut source)
                                _coconut_match_check_6 = True  #496 (line in Coconut source)
            if _coconut_match_check_6:  #496 (line in Coconut source)
                lin = _coconut_match_set_name_lin  #496 (line in Coconut source)
                theta = _coconut_match_set_name_theta  #496 (line in Coconut source)
                alpha = _coconut_match_set_name_alpha  #496 (line in Coconut source)
                c = _coconut_match_set_name_c  #496 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_97, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_97, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_97, _coconut.str_like_types)):  #496 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(lin, theta, alpha, LinExpr(c, ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #496 (line in Coconut source)

                return _coconut_tail_call_of(_one_term)(theta, alpha, _scaled(c, lin))  #496 (line in Coconut source)

        if not _coconut_match_check_6:  #497 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("lin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("theta" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("alpha" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("amplitude" in _coconut_match_kwargs)):  #497 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("lin")  #497 (line in Coconut source)
                _coconut_match_temp_99 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("theta")  #497 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("alpha")  #497 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("amplitude")  #497 (line in Coconut source)
                _coconut_match_set_name_lin = _coconut_match_temp_98  #497 (line in Coconut source)
                _coconut_match_set_name_theta = _coconut_match_temp_99  #497 (line in Coconut source)
                _coconut_match_set_name_alpha = _coconut_match_temp_100  #497 (line in Coconut source)
                _coconut_match_set_name_amplitude = _coconut_match_temp_101  #497 (line in Coconut source)
                if not _coconut_match_kwargs:  #497 (line in Coconut source)
                    _coconut_match_check_6 = True  #497 (line in Coconut source)
            if _coconut_match_check_6:  #497 (line in Coconut source)
                lin = _coconut_match_set_name_lin  #497 (line in Coconut source)
                theta = _coconut_match_set_name_theta  #497 (line in Coconut source)
                alpha = _coconut_match_set_name_alpha  #497 (line in Coconut source)
                amplitude = _coconut_match_set_name_amplitude  #497 (line in Coconut source)

                return Expr(  #497 (line in Coconut source)
                    LinExpr(0, ()), (), (MulExp(_one_term(theta, alpha, amplitude), Expr(lin)),))  #498 (line in Coconut source)



        if _coconut_match_check_6 is False:  #494 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _times_sine', _coconut_match_args, _coconut_match_kwargs)  #494 (line in Coconut source)




def _one_term(theta: _Terms, alpha: float, amplitude: LinExpr) -> Expr:  #502 (line in Coconut source)
    return Expr(LinExpr(0, ()), ((theta, ((alpha, amplitude),)),))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_term)  #502 (line in Coconut source)


if TYPE_CHECKING:  #506 (line in Coconut source)
    @_coconut_tco  #506 (line in Coconut source)
    def _sine(x: Expr) -> Expr:  #506 (line in Coconut source)

        if _coconut.isinstance(x, Expr) and _coconut.isinstance(x.linear, LinExpr) and _coconut.isinstance(x.linear.terms, _coconut.abc.Sequence) and not _coconut.isinstance(x.linear.terms, (_coconut.str, _coconut.bytes)) and _coconut.len(x.linear.terms) == 0 and _coconut.isinstance(x.trig, _coconut.abc.Sequence) and not _coconut.isinstance(x.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(x.trig) == 0 and _coconut.isinstance(x.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(x.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(x.nonlinear) == 0 and _coconut.bool():  #508 (line in Coconut source)
            _coconut_case_c_4 = x.linear.constant  #508 (line in Coconut source)
            return makeConstant(_math.sin(_coconut_case_c_4))  #508 (line in Coconut source)
        if _coconut.isinstance(x, Expr) and _coconut.isinstance(x.linear, LinExpr) and _coconut.isinstance(x.trig, _coconut.abc.Sequence) and not _coconut.isinstance(x.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(x.trig) == 0 and _coconut.isinstance(x.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(x.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(x.nonlinear) == 0 and _coconut.bool():  #509 (line in Coconut source)
            _coconut_case_c_5 = x.linear.constant  #509 (line in Coconut source)
            theta = x.linear.terms  #509 (line in Coconut source)
            return _one_term(theta, _coconut_case_c_5, LinExpr(1, ()))  #509 (line in Coconut source)
        return Expr(LinExpr(0, ()), (), (SinExp(x),))  #510 (line in Coconut source)


else:  #506 (line in Coconut source)
    @_coconut_tco  #506 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Expr', "return": 'Expr'})  #506 (line in Coconut source)
    def _sine(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #506 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #506 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #506 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #506 (line in Coconut source)
        if not _coconut_match_check_7:  #508 (line in Coconut source)
            if not TYPE_CHECKING:  #508 (line in Coconut source)
                _coconut_case_fact_4 = (_coconut.isinstance(_coconut_match_args[0], Expr)) if _coconut_match_args_len == 1 else False  #508 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4:  #508 (line in Coconut source)
                if _coconut_match_args_len == 1:  #508 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_match_args[0]  #508 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_102, Expr)):  #508 (line in Coconut source)
                        _coconut_match_temp_103 = _coconut_match_data_fields(_coconut_match_temp_102, Expr, 'Expr', 3)  #508 (line in Coconut source)
                        if _coconut_match_temp_103 is not None:  #508 (line in Coconut source)
                            _coconut_match_temp_104 = _coconut_match_temp_103[0]  #508 (line in Coconut source)
                            _coconut_match_temp_105 = _coconut_match_temp_103[1]  #508 (line in Coconut source)
                            _coconut_match_temp_106 = _coconut_match_temp_103[2]  #508 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_104, LinExpr)) and ((_coconut.isinstance(_coconut_match_temp_105, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_105, _coconut.list) or _coconut.isinstance(_coconut_match_temp_105, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_105, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_105) == 0) and ((_coconut.isinstance(_coconut_match_temp_106, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_106, _coconut.list) or _coconut.isinstance(_coconut_match_temp_106, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_106, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_106) == 0):  #508 (line in Coconut source)
                                _coconut_match_temp_107 = _coconut_match_temp_104 if _coconut_type(_coconut_match_temp_104) is LinExpr and _coconut.len(_coconut_match_temp_104) == 2 else _coconut_match_data_fields(_coconut_match_temp_104, LinExpr, 'LinExpr', 2)  #508 (line in Coconut source)
                                if _coconut_match_temp_107 is not None:  #508 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_107[0]  #508 (line in Coconut source)
                                    _coconut_match_temp_108 = _coconut_match_temp_107[1]  #508 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_108, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_108, _coconut.list) or _coconut.isinstance(_coconut_match_temp_108, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_108, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_108) == 0):  #508 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #508 (line in Coconut source)
                                            _coconut_match_check_7 = True  #508 (line in Coconut source)
                if _coconut_match_check_7:  #508 (line in Coconut source)
                    c = _coconut_match_set_name_c  #508 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_108, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_108, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_108, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_105, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_105, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_105, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_106, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_106, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_106, _coconut.str_like_types)):  #508 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Expr(LinExpr(c, ()), (), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #508 (line in Coconut source)

                    return _coconut_tail_call_of(makeConstant)(_math.sin(c))  #508 (line in Coconut source)

        if not _coconut_match_check_7:  #509 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_4:  #509 (line in Coconut source)
                if _coconut_match_args_len == 1:  #509 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_args[0]  #509 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_109, Expr)):  #509 (line in Coconut source)
                        _coconut_match_temp_110 = _coconut_match_data_fields(_coconut_match_temp_109, Expr, 'Expr', 3)  #509 (line in Coconut source)
                        if _coconut_match_temp_110 is not None:  #509 (line in Coconut source)
                            _coconut_match_temp_111 = _coconut_match_temp_110[0]  #509 (line in Coconut source)
                            _coconut_match_temp_112 = _coconut_match_temp_110[1]  #509 (line in Coconut source)
                            _coconut_match_temp_113 = _coconut_match_temp_110[2]  #509 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_111, LinExpr)) and ((_coconut.isinstance(_coconut_match_temp_112, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_112, _coconut.list) or _coconut.isinstance(_coconut_match_temp_112, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_112, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_112) == 0) and ((_coconut.isinstance(_coconut_match_temp_113, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_113, _coconut.list) or _coconut.isinstance(_coconut_match_temp_113, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_113, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_113) == 0):  #509 (line in Coconut source)
                                _coconut_match_temp_114 = _coconut_match_temp_111 if _coconut_type(_coconut_match_temp_111) is LinExpr and _coconut.len(_coconut_match_temp_111) == 2 else _coconut_match_data_fields(_coconut_match_temp_111, LinExpr, 'LinExpr', 2)  #509 (line in Coconut source)
                                if _coconut_match_temp_114 is not None:  #509 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_114[0]  #509 (line in Coconut source)
                                    _coconut_match_set_name_theta = _coconut_match_temp_114[1]  #509 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #509 (line in Coconut source)
                                        _coconut_match_check_7 = True  #509 (line in Coconut source)
                if _coconut_match_check_7:  #509 (line in Coconut source)
                    c = _coconut_match_set_name_c  #509 (line in Coconut source)
                    theta = _coconut_match_set_name_theta  #509 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_112, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_112, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_112, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_113, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_113, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_113, _coconut.str_like_types)):  #509 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Expr(LinExpr(c, theta), (), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #509 (line in Coconut source)

                    return _coconut_tail_call_of(_one_term)(theta, c, LinExpr(1, ()))  #509 (line in Coconut source)

        if not _coconut_match_check_7:  #510 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #510 (line in Coconut source)
                _coconut_match_temp_115 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #510 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_115  #510 (line in Coconut source)
                if not _coconut_match_kwargs:  #510 (line in Coconut source)
                    _coconut_match_check_7 = True  #510 (line in Coconut source)
            if _coconut_match_check_7:  #510 (line in Coconut source)
                x = _coconut_match_set_name_x  #510 (line in Coconut source)

                return Expr(LinExpr(0, ()), (), (SinExp(x),))  #510 (line in Coconut source)



        if _coconut_match_check_7 is False:  #506 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sine', _coconut_match_args, _coconut_match_kwargs)  #506 (line in Coconut source)




if TYPE_CHECKING:  #513 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    def _unary(op: UnaryOp, x: Expr) -> Expr:  #513 (line in Coconut source)

        if _coconut.isinstance(x, Expr) and _coconut.isinstance(x.linear, LinExpr) and _coconut.isinstance(x.linear.terms, _coconut.abc.Sequence) and not _coconut.isinstance(x.linear.terms, (_coconut.str, _coconut.bytes)) and _coconut.len(x.linear.terms) == 0 and _coconut.isinstance(x.trig, _coconut.abc.Sequence) and not _coconut.isinstance(x.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(x.trig) == 0 and _coconut.isinstance(x.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(x.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(x.nonlinear) == 0 and _coconut.bool():  #515 (line in Coconut source)
            c = x.linear.constant  #515 (line in Coconut source)
            return makeConstant(_FUNCTIONS[op](c))  #515 (line in Coconut source)
        return Expr(LinExpr(0, ()), (), (UnaryApp(op, x),))  #516 (line in Coconut source)


# putting expressions in variables' places:


else:  #513 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    @_coconut_match_params('0 op, x', {"op": 'UnaryOp', "x": 'Expr', "return": 'Expr'})  #513 (line in Coconut source)
    def _unary(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #513 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #513 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #513 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #513 (line in Coconut source)
        if not _coconut_match_check_8:  #515 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("op" not in _coconut_match_kwargs):  #515 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_args[0]  #515 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[1]  #515 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_116, Expr):  #515 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_data_fields(_coconut_match_temp_116, Expr, 'Expr', 3)  #515 (line in Coconut source)
                    if _coconut_match_temp_117 is not None:  #515 (line in Coconut source)
                        _coconut_match_temp_118 = _coconut_match_temp_117[0]  #515 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut_match_temp_117[1]  #515 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut_match_temp_117[2]  #515 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_118, LinExpr)) and ((_coconut.isinstance(_coconut_match_temp_119, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_119, _coconut.list) or _coconut.isinstance(_coconut_match_temp_119, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_119, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_119) == 0) and ((_coconut.isinstance(_coconut_match_temp_120, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_120, _coconut.list) or _coconut.isinstance(_coconut_match_temp_120, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_120, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_120) == 0):  #515 (line in Coconut source)
                            _coconut_match_temp_121 = _coconut_match_temp_118 if _coconut_type(_coconut_match_temp_118) is LinExpr and _coconut.len(_coconut_match_temp_118) == 2 else _coconut_match_data_fields(_coconut_match_temp_118, LinExpr, 'LinExpr', 2)  #515 (line in Coconut source)
                            if _coconut_match_temp_121 is not None:  #515 (line in Coconut source)
                                _coconut_match_set_name_c = _coconut_match_temp_121[0]  #515 (line in Coconut source)
                                _coconut_match_temp_122 = _coconut_match_temp_121[1]  #515 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list) or _coconut.isinstance(_coconut_match_temp_122, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_122, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_122) == 0):  #515 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #515 (line in Coconut source)
                                        _coconut_match_check_8 = True  #515 (line in Coconut source)
            if _coconut_match_check_8:  #515 (line in Coconut source)
                op = _coconut_match_set_name_op  #515 (line in Coconut source)
                c = _coconut_match_set_name_c  #515 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_122, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_122, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_119, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_119, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_119, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_120, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_120, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_120, _coconut.str_like_types)):  #515 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(op, Expr(LinExpr(c, ()), (), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #515 (line in Coconut source)

                return _coconut_tail_call_of(makeConstant)(_FUNCTIONS[op](c))  #515 (line in Coconut source)

        if not _coconut_match_check_8:  #516 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("op" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #516 (line in Coconut source)
                _coconut_match_temp_123 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("op")  #516 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #516 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_temp_123  #516 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_124  #516 (line in Coconut source)
                if not _coconut_match_kwargs:  #516 (line in Coconut source)
                    _coconut_match_check_8 = True  #516 (line in Coconut source)
            if _coconut_match_check_8:  #516 (line in Coconut source)
                op = _coconut_match_set_name_op  #516 (line in Coconut source)
                x = _coconut_match_set_name_x  #516 (line in Coconut source)

                return Expr(LinExpr(0, ()), (), (UnaryApp(op, x),))  #516 (line in Coconut source)






        if _coconut_match_check_8 is False:  #513 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unary', _coconut_match_args, _coconut_match_kwargs)  #513 (line in Coconut source)




if TYPE_CHECKING:  #522 (line in Coconut source)
    _Values = _coconut.TypeAliasType("_Values", 'T.Mapping[T.Any, LinExpr]')  # type: _coconut.typing.TypeAlias  #522 (line in Coconut source)
else:  #522 (line in Coconut source)
    _Values = _coconut_type_alias('_Values', 'T.Mapping[T.Any, LinExpr]', _coconut.globals())  #522 (line in Coconut source)



def _subst_linear(values: _Values, x: LinExpr) -> LinExpr:  #525 (line in Coconut source)
    return reduce(  #525 (line in Coconut source)
        _add_linear, (  #526 (line in Coconut source)
            _scaled(c, values[v]) if v in values else LinExpr(0, ((v, c),))  #528 (line in Coconut source)
            for v, c in x.terms),  #529 (line in Coconut source)
        LinExpr(x.constant, ()))  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subst_linear)  #525 (line in Coconut source)


def _subst(values: _Values, e: Expr) -> Expr:  #535 (line in Coconut source)
    return reduce(  #535 (line in Coconut source)
        (_coconut.operator.add), (*(  #536 (line in Coconut source)
                Expr(_subst_linear(values, amplitude))  #539 (line in Coconut source)
                * _sine(Expr(_subst_linear(values, LinExpr(alpha, theta))))  #540 (line in Coconut source)
                for theta, sines in e.trig  #541 (line in Coconut source)
                for alpha, amplitude in sines),  #542 (line in Coconut source)
            *(_subst_nonlinear(values, x) for x in e.nonlinear)),  #544 (line in Coconut source)
        Expr(_subst_linear(values, e.linear)))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_subst)  #535 (line in Coconut source)


if TYPE_CHECKING:  #550 (line in Coconut source)
    @_coconut_tco  #550 (line in Coconut source)
    def _subst_nonlinear(values: _Values, e: NonLinExpr) -> Expr:  #550 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #550 (line in Coconut source)
            if _coconut.isinstance(e, UnaryApp) or _coconut.isinstance(e, MulExp) or _coconut.isinstance(e, SinExp):  #550 (line in Coconut source)
                pass  #550 (line in Coconut source)
            else:  #550 (line in Coconut source)
                _coconut.match_must_be_total(e)  #550 (line in Coconut source)
        if _coconut.isinstance(e, UnaryApp):  #552 (line in Coconut source)
            op = e.op  #552 (line in Coconut source)
            _coconut_case_x_11 = e.x  #552 (line in Coconut source)
            return _unary(op, _subst(values, _coconut_case_x_11))  #552 (line in Coconut source)
        if _coconut.isinstance(e, MulExp):  #553 (line in Coconut source)
            _coconut_case_x_12 = e.x  #553 (line in Coconut source)
            y = e.y  #553 (line in Coconut source)
            return _subst(values, _coconut_case_x_12) * _subst(values, y)  #553 (line in Coconut source)
        if _coconut.isinstance(e, SinExp):  #554 (line in Coconut source)
            _coconut_case_x_13 = e.x  #554 (line in Coconut source)
            return _sine(_subst(values, _coconut_case_x_13))  #554 (line in Coconut source)


        # what's known from equations:


        raise _coconut.NotImplementedError  #550 (line in Coconut source)
else:  #550 (line in Coconut source)
    @_coconut_tco  #550 (line in Coconut source)
    @_coconut_match_params('2 values, e', {"values": '_Values', "e": 'NonLinExpr', "return": 'Expr'})  #550 (line in Coconut source)
    def _subst_nonlinear(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #550 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #550 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #550 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #550 (line in Coconut source)
        if not _coconut_match_check_9:  #552 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("values" not in _coconut_match_kwargs):  #552 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_args[0]  #552 (line in Coconut source)
                _coconut_match_temp_125 = _coconut_match_args[1]  #552 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_125, UnaryApp):  #552 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_match_temp_125 if _coconut_type(_coconut_match_temp_125) is UnaryApp and _coconut.len(_coconut_match_temp_125) == 2 else _coconut_match_data_fields(_coconut_match_temp_125, UnaryApp, 'UnaryApp', 2)  #552 (line in Coconut source)
                    if _coconut_match_temp_126 is not None:  #552 (line in Coconut source)
                        _coconut_match_set_name_op = _coconut_match_temp_126[0]  #552 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_126[1]  #552 (line in Coconut source)
                        if not _coconut_match_kwargs:  #552 (line in Coconut source)
                            _coconut_match_check_9 = True  #552 (line in Coconut source)
            if _coconut_match_check_9:  #552 (line in Coconut source)
                values = _coconut_match_set_name_values  #552 (line in Coconut source)
                op = _coconut_match_set_name_op  #552 (line in Coconut source)
                x = _coconut_match_set_name_x  #552 (line in Coconut source)

                return _coconut_tail_call_of(_unary)(op, _subst(values, x))  #552 (line in Coconut source)

        if not _coconut_match_check_9:  #553 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("values" not in _coconut_match_kwargs):  #553 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_args[0]  #553 (line in Coconut source)
                _coconut_match_temp_127 = _coconut_match_args[1]  #553 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_127, MulExp):  #553 (line in Coconut source)
                    _coconut_match_temp_128 = _coconut_match_temp_127 if _coconut_type(_coconut_match_temp_127) is MulExp and _coconut.len(_coconut_match_temp_127) == 2 else _coconut_match_data_fields(_coconut_match_temp_127, MulExp, 'MulExp', 2)  #553 (line in Coconut source)
                    if _coconut_match_temp_128 is not None:  #553 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_128[0]  #553 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_128[1]  #553 (line in Coconut source)
                        if not _coconut_match_kwargs:  #553 (line in Coconut source)
                            _coconut_match_check_9 = True  #553 (line in Coconut source)
            if _coconut_match_check_9:  #553 (line in Coconut source)
                values = _coconut_match_set_name_values  #553 (line in Coconut source)
                x = _coconut_match_set_name_x  #553 (line in Coconut source)
                y = _coconut_match_set_name_y  #553 (line in Coconut source)

                return _subst(values, x) * _subst(values, y)  #553 (line in Coconut source)

        if not _coconut_match_check_9:  #554 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("values" not in _coconut_match_kwargs):  #554 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_args[0]  #554 (line in Coconut source)
                _coconut_match_temp_129 = _coconut_match_args[1]  #554 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_129, SinExp):  #554 (line in Coconut source)
                    _coconut_match_temp_130 = _coconut_match_temp_129 if _coconut_type(_coconut_match_temp_129) is SinExp and _coconut.len(_coconut_match_temp_129) == 1 else _coconut_match_data_fields(_coconut_match_temp_129, SinExp, 'SinExp', 1)  #554 (line in Coconut source)
                    if _coconut_match_temp_130 is not None:  #554 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_130[0]  #554 (line in Coconut source)
                        if not _coconut_match_kwargs:  #554 (line in Coconut source)
                            _coconut_match_check_9 = True  #554 (line in Coconut source)
            if _coconut_match_check_9:  #554 (line in Coconut source)
                values = _coconut_match_set_name_values  #554 (line in Coconut source)
                x = _coconut_match_set_name_x  #554 (line in Coconut source)

                return _coconut_tail_call_of(_sine)(_subst(values, x))  #554 (line in Coconut source)






        if _coconut_match_check_9 is False:  #550 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _subst_nonlinear', _coconut_match_args, _coconut_match_kwargs)  #550 (line in Coconut source)




class Dependencies(_coconut.NamedTuple("Dependencies", [("linear", 'T.Mapping[T.Any, LinExpr]'), ("sines", '_coconut.typing.Sequence[(_coconut.typing.Tuple[_Terms, LinExpr, float, float])]'), ("sums", 'T.Mapping[_Terms, T.Mapping[T.Any, Expr]]'), ("nonlinear", '_coconut.typing.Sequence[Expr]')])):  #560 (line in Coconut source)
    """
    data Dependencies v n
    -- what variables are in terms of others that don't depend on anything;
    --  equations with only a sine, as theta, its amplitude, alpha, and the
    --  constant; others with a sine, as what one of their variables is, by
    --  the sine's theta; and expressions that are zero, but can't be solved yet
    """  #572 (line in Coconut source)

    __slots__ = ()  #560 (line in Coconut source)
    _coconut_is_data = True  #560 (line in Coconut source)
    __match_args__ = ('linear', 'sines', 'sums', 'nonlinear')  #560 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #560 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #560 (line in Coconut source)
    def __eq__(self, other):  #560 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #560 (line in Coconut source)
    def __hash__(self):  #560 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #560 (line in Coconut source)
    if not TYPE_CHECKING:  #560 (line in Coconut source)
        linear: T.Mapping[T.Any, LinExpr]  #560 (line in Coconut source)
        sines: _coconut.typing.Sequence[(_coconut.typing.Tuple[_Terms, LinExpr, float, float])]  #560 (line in Coconut source)
        sums: T.Mapping[_Terms, T.Mapping[T.Any, Expr]]  #560 (line in Coconut source)
        nonlinear: _coconut.typing.Sequence[Expr]  #560 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #560 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #560 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #560 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #560 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #560 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (linear, sines, sums, nonlinear,) = _coconut.data_field_getters(4)  #560 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #560 (line in Coconut source)

    def __show__(self) -> str:  #574 (line in Coconut source)
        return "".join(  #574 (line in Coconut source)
            [line + "\n"  #575 (line in Coconut source)
            for line in (  #576 (line in Coconut source)
                *(f"{_var_name(v)} = {show(Expr(e))}" for v, e in self.linear.items()),  #577 (line in Coconut source)
                *(show(e) + " = 0" for e in nonlinearEqs(self)))])  #578 (line in Coconut source)


    #: noDeps :: Dependencies v n

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('linear', 'sines', 'sums', 'nonlinear'))  #574 (line in Coconut source)

noDeps = Dependencies(_coconut_frozendict(), (), _coconut_frozendict(), ())  #584 (line in Coconut source)


class _coconut_union_DepError(_coconut.union_base):  #587 (line in Coconut source)
    """
    data DepError v n = UndefinedVar v | UnknownVar v n | InconsistentEq n (Expr v n) | RedundantEq (Expr v n)
    """  #590 (line in Coconut source)
    __slots__ = ()  #587 (line in Coconut source)
    if TYPE_CHECKING:  #587 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UndefinedVar], _coconut.typing.Type[UnknownVar], _coconut.typing.Type[InconsistentEq], _coconut.typing.Type[RedundantEq]], ...]]'  #587 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DepError]]'  #587 (line in Coconut source)
    else:  #587 (line in Coconut source)
        _coconut_union_variants = ('UndefinedVar', 'UnknownVar', 'InconsistentEq', 'RedundantEq')  #587 (line in Coconut source)

    @_coconut_tco  #597 (line in Coconut source)
    def __show__(self: DepError) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #597 (line in Coconut source)
        return _coconut_tail_call_of(_explained)(self)  #597 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #587 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DepError = _coconut.class_named(_coconut_py_str('DepError'))(_coconut_union_DepError)  #587 (line in Coconut source)
class UndefinedVar(_coconut_union_DepError, _coconut.NamedTuple("UndefinedVar", [("var", 'T.Any')]), _coconut.union_variant):  #591 (line in Coconut source)
    __slots__ = ()  #591 (line in Coconut source)
    _coconut_is_data = True  #591 (line in Coconut source)
    __match_args__ = ('var',)  #591 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #591 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #591 (line in Coconut source)
    def __eq__(self, other):  #591 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #591 (line in Coconut source)
    def __hash__(self):  #591 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #591 (line in Coconut source)
    if not TYPE_CHECKING:  #591 (line in Coconut source)
        var: T.Any  #591 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #591 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #591 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #591 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #591 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #591 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #591 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #591 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #591 (line in Coconut source)
class UnknownVar(_coconut_union_DepError, _coconut.NamedTuple("UnknownVar", [("var", 'T.Any'), ("value", 'float')]), _coconut.union_variant):  #592 (line in Coconut source)
    __slots__ = ()  #592 (line in Coconut source)
    _coconut_is_data = True  #592 (line in Coconut source)
    __match_args__ = ('var', 'value')  #592 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #592 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #592 (line in Coconut source)
    def __eq__(self, other):  #592 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #592 (line in Coconut source)
    def __hash__(self):  #592 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #592 (line in Coconut source)
    if not TYPE_CHECKING:  #592 (line in Coconut source)
        var: T.Any  #592 (line in Coconut source)
        value: float  #592 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #592 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #592 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #592 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #592 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #592 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var, value,) = _coconut.data_field_getters(2)  #592 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #592 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var', 'value'))  #592 (line in Coconut source)
class InconsistentEq(_coconut_union_DepError, _coconut.NamedTuple("InconsistentEq", [("off", 'float'), ("expr", 'Expr')]), _coconut.union_variant):  #593 (line in Coconut source)
    __slots__ = ()  #593 (line in Coconut source)
    _coconut_is_data = True  #593 (line in Coconut source)
    __match_args__ = ('off', 'expr')  #593 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #593 (line in Coconut source)
    def __eq__(self, other):  #593 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #593 (line in Coconut source)
    def __hash__(self):  #593 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #593 (line in Coconut source)
    if not TYPE_CHECKING:  #593 (line in Coconut source)
        off: float  #593 (line in Coconut source)
        expr: Expr  #593 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #593 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #593 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #593 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #593 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #593 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (off, expr,) = _coconut.data_field_getters(2)  #593 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #593 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('off', 'expr'))  #593 (line in Coconut source)
class RedundantEq(_coconut_union_DepError, _coconut.NamedTuple("RedundantEq", [("expr", 'Expr')]), _coconut.union_variant):  #594 (line in Coconut source)
    __slots__ = ()  #594 (line in Coconut source)
    _coconut_is_data = True  #594 (line in Coconut source)
    __match_args__ = ('expr',)  #594 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #594 (line in Coconut source)
    def __eq__(self, other):  #594 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #594 (line in Coconut source)
    def __hash__(self):  #594 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #594 (line in Coconut source)
    if not TYPE_CHECKING:  #594 (line in Coconut source)
        expr: Expr  #594 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #594 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #594 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #594 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #594 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #594 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (expr,) = _coconut.data_field_getters(1)  #594 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #594 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('expr',))  #594 (line in Coconut source)

if TYPE_CHECKING:  #587 (line in Coconut source)
    DepError: _coconut.typing.TypeAlias = UndefinedVar | UnknownVar | InconsistentEq | RedundantEq  #587 (line in Coconut source)
else:  #587 (line in Coconut source)
    _coconut_union_DepError.__union_variants__ = (UndefinedVar, UnknownVar, InconsistentEq, RedundantEq)  #587 (line in Coconut source)
    _coconut_union_DepError.__union__ = _coconut_union_DepError  #587 (line in Coconut source)
    DepError = _coconut_union_DepError  #587 (line in Coconut source)

if TYPE_CHECKING:  #600 (line in Coconut source)
    def _explained(e: DepError) -> str:  #600 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #600 (line in Coconut source)
            if _coconut.isinstance(e, UndefinedVar) or _coconut.isinstance(e, UnknownVar) or _coconut.isinstance(e, InconsistentEq) or _coconut.isinstance(e, RedundantEq):  #600 (line in Coconut source)
                pass  #600 (line in Coconut source)
            else:  #600 (line in Coconut source)
                _coconut.match_must_be_total(e)  #600 (line in Coconut source)
        if _coconut.isinstance(e, UndefinedVar):  #602 (line in Coconut source)
            _coconut_case_v_0 = e.var  #602 (line in Coconut source)
            return "Variable is undefined: " + _var_name(_coconut_case_v_0)  #602 (line in Coconut source)
        if _coconut.isinstance(e, UnknownVar):  #603 (line in Coconut source)
            _coconut_case_v_1 = e.var  #603 (line in Coconut source)
            n = e.value  #603 (line in Coconut source)
            return f"Value of variable not known: {_var_name(_coconut_case_v_1)} = {show(n)}"  #604 (line in Coconut source)
        if _coconut.isinstance(e, InconsistentEq):  #605 (line in Coconut source)
            off = e.off  #605 (line in Coconut source)
            _coconut_case_e_3 = e.expr  #605 (line in Coconut source)
            return f"Inconsistent equations, off by {show(off)}.  original expression: {show(_coconut_case_e_3)}"  #606 (line in Coconut source)
        if _coconut.isinstance(e, RedundantEq):  #607 (line in Coconut source)
            _coconut_case_e_4 = e.expr  #607 (line in Coconut source)
            return "Redundant Equation: " + show(_coconut_case_e_4)  #607 (line in Coconut source)


        raise _coconut.NotImplementedError  #600 (line in Coconut source)
else:  #600 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'DepError', "return": 'str'})  #600 (line in Coconut source)
    def _explained(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #600 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #600 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #600 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #600 (line in Coconut source)
        if not _coconut_match_check_10:  #602 (line in Coconut source)
            if _coconut_match_args_len == 1:  #602 (line in Coconut source)
                _coconut_match_temp_131 = _coconut_match_args[0]  #602 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_131, UndefinedVar):  #602 (line in Coconut source)
                    _coconut_match_temp_132 = _coconut_match_temp_131 if _coconut_type(_coconut_match_temp_131) is UndefinedVar and _coconut.len(_coconut_match_temp_131) == 1 else _coconut_match_data_fields(_coconut_match_temp_131, UndefinedVar, 'UndefinedVar', 1)  #602 (line in Coconut source)
                    if _coconut_match_temp_132 is not None:  #602 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_132[0]  #602 (line in Coconut source)
                        if not _coconut_match_kwargs:  #602 (line in Coconut source)
                            _coconut_match_check_10 = True  #602 (line in Coconut source)
            if _coconut_match_check_10:  #602 (line in Coconut source)
                v = _coconut_match_set_name_v  #602 (line in Coconut source)

                return "Variable is undefined: " + _var_name(v)  #602 (line in Coconut source)

        if not _coconut_match_check_10:  #603 (line in Coconut source)
            if _coconut_match_args_len == 1:  #603 (line in Coconut source)
                _coconut_match_temp_133 = _coconut_match_args[0]  #603 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_133, UnknownVar):  #603 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_match_temp_133 if _coconut_type(_coconut_match_temp_133) is UnknownVar and _coconut.len(_coconut_match_temp_133) == 2 else _coconut_match_data_fields(_coconut_match_temp_133, UnknownVar, 'UnknownVar', 2)  #603 (line in Coconut source)
                    if _coconut_match_temp_134 is not None:  #603 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_134[0]  #603 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_134[1]  #603 (line in Coconut source)
                        if not _coconut_match_kwargs:  #603 (line in Coconut source)
                            _coconut_match_check_10 = True  #603 (line in Coconut source)
            if _coconut_match_check_10:  #603 (line in Coconut source)
                v = _coconut_match_set_name_v  #603 (line in Coconut source)
                n = _coconut_match_set_name_n  #603 (line in Coconut source)

                return f"Value of variable not known: {_var_name(v)} = {show(n)}"  #604 (line in Coconut source)

        if not _coconut_match_check_10:  #605 (line in Coconut source)
            if _coconut_match_args_len == 1:  #605 (line in Coconut source)
                _coconut_match_temp_135 = _coconut_match_args[0]  #605 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_135, InconsistentEq):  #605 (line in Coconut source)
                    _coconut_match_temp_136 = _coconut_match_temp_135 if _coconut_type(_coconut_match_temp_135) is InconsistentEq and _coconut.len(_coconut_match_temp_135) == 2 else _coconut_match_data_fields(_coconut_match_temp_135, InconsistentEq, 'InconsistentEq', 2)  #605 (line in Coconut source)
                    if _coconut_match_temp_136 is not None:  #605 (line in Coconut source)
                        _coconut_match_set_name_off = _coconut_match_temp_136[0]  #605 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_136[1]  #605 (line in Coconut source)
                        if not _coconut_match_kwargs:  #605 (line in Coconut source)
                            _coconut_match_check_10 = True  #605 (line in Coconut source)
            if _coconut_match_check_10:  #605 (line in Coconut source)
                off = _coconut_match_set_name_off  #605 (line in Coconut source)
                e = _coconut_match_set_name_e  #605 (line in Coconut source)

                return f"Inconsistent equations, off by {show(off)}.  original expression: {show(e)}"  #606 (line in Coconut source)

        if not _coconut_match_check_10:  #607 (line in Coconut source)
            if _coconut_match_args_len == 1:  #607 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[0]  #607 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_137, RedundantEq):  #607 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_temp_137 if _coconut_type(_coconut_match_temp_137) is RedundantEq and _coconut.len(_coconut_match_temp_137) == 1 else _coconut_match_data_fields(_coconut_match_temp_137, RedundantEq, 'RedundantEq', 1)  #607 (line in Coconut source)
                    if _coconut_match_temp_138 is not None:  #607 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_138[0]  #607 (line in Coconut source)
                        if not _coconut_match_kwargs:  #607 (line in Coconut source)
                            _coconut_match_check_10 = True  #607 (line in Coconut source)
            if _coconut_match_check_10:  #607 (line in Coconut source)
                e = _coconut_match_set_name_e  #607 (line in Coconut source)

                return "Redundant Equation: " + show(e)  #607 (line in Coconut source)



        if _coconut_match_check_10 is False:  #600 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _explained', _coconut_match_args, _coconut_match_kwargs)  #600 (line in Coconut source)




@_coconut_tco  #610 (line in Coconut source)
def _without(values: T.Mapping[T.Any, T.Any], v: T.Any) -> T.Mapping[T.Any, T.Any]:  #610 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(((k, x) for k, x in values.items() if k != v))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without)  #610 (line in Coconut source)


def _others(deps: Dependencies) -> T.List[Expr]:  #614 (line in Coconut source)
    return [*(Expr(amplitude) * _sine(Expr(LinExpr(alpha, theta))) + c  #616 (line in Coconut source)
            for theta, amplitude, alpha, c in deps.sines),  #617 (line in Coconut source)
        *(makeVariable(v) - e for known in deps.sums.values() for v, e in known.items()),  #619 (line in Coconut source)
        *deps.nonlinear]  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_others)  #614 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def nonlinearEqs(deps: Dependencies) -> T.List[Expr]:  #624 (line in Coconut source)
    """
    nonlinearEqs :: Dependencies v n -> [Expr v n]
    -- what has to be zero, but couldn't be solved
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(_others)(deps)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonlinearEqs)  #624 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def addEquation(deps: Dependencies, e: Expr) -> Either[DepError, Dependencies]:  #632 (line in Coconut source)
    """
    addEquation :: Dependencies v n -> Expr v n -> Either (DepError v n) (Dependencies v n)
    -- that some expression is zero
    """  #636 (line in Coconut source)
    return _coconut_tail_call_of(_add)(deps, e, _subst(deps.linear, e))  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addEquation)  #632 (line in Coconut source)


def _add_all(deps: Dependencies, es: _coconut.typing.Iterable[Expr]) -> Either[DepError, Dependencies]:  #640 (line in Coconut source)
    return reduce(  #640 (line in Coconut source)
        lambda so_far, e: (bind)(so_far, (lambda known: addEquation(known, e))), es, Right(deps))  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_all)  #640 (line in Coconut source)


if TYPE_CHECKING:  #645 (line in Coconut source)
    @_coconut_tco  #645 (line in Coconut source)
    def _add(deps: Dependencies, orig: Expr, e: Expr) -> Either[DepError, Dependencies]:  #645 (line in Coconut source)
        """Adds an equation, which is shown as the second argument if it's wrong."""  #645 (line in Coconut source)

        if _coconut.isinstance(e, Expr) and _coconut.isinstance(e.linear, LinExpr) and _coconut.isinstance(e.linear.terms, _coconut.abc.Sequence) and not _coconut.isinstance(e.linear.terms, (_coconut.str, _coconut.bytes)) and _coconut.len(e.linear.terms) == 0 and _coconut.isinstance(e.trig, _coconut.abc.Sequence) and not _coconut.isinstance(e.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(e.trig) == 0 and _coconut.isinstance(e.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(e.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(e.nonlinear) == 0 and _coconut.bool():  #648 (line in Coconut source)
            _coconut_case_c_6 = e.linear.constant  #648 (line in Coconut source)
            return Left(  #648 (line in Coconut source)
                RedundantEq(orig) if abs(_coconut_case_c_6) < 0.0001 else InconsistentEq(_coconut_case_c_6, orig))  #649 (line in Coconut source)
        if _coconut.isinstance(e, Expr) and _coconut.isinstance(e.trig, _coconut.abc.Sequence) and not _coconut.isinstance(e.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(e.trig) == 0 and _coconut.isinstance(e.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(e.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(e.nonlinear) == 0 and _coconut.bool():  #651 (line in Coconut source)
            _coconut_case_lin_3 = e.linear  #651 (line in Coconut source)
            _coconut_case_v_2, _, value = _solved_for_most(_coconut_case_lin_3)  #652 (line in Coconut source)
            _coconut_case_known_0 = frozendict(  #653 (line in Coconut source)
                ((k, _subst_linear(_coconut_frozendict({_coconut_case_v_2: value}), x)) for k, x in deps.linear.items()))  #654 (line in Coconut source)
            return _add_all(  #656 (line in Coconut source)
                Dependencies(_coconut_case_known_0 | _coconut_frozendict({_coconut_case_v_2: value}), (), _coconut_frozendict(), ()), _others(deps))  #657 (line in Coconut source)
        if _coconut.isinstance(e, Expr) and _coconut.isinstance(e.linear, LinExpr) and _coconut.isinstance(e.linear.terms, _coconut.abc.Sequence) and not _coconut.isinstance(e.linear.terms, (_coconut.str, _coconut.bytes)) and _coconut.len(e.linear.terms) == 0 and _coconut.isinstance(e.trig, _coconut.abc.Sequence) and not _coconut.isinstance(e.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(e.trig) == 1 and _coconut.isinstance(e.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(e.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(e.nonlinear) == 0 and _coconut.bool():  #659 (line in Coconut source)
            _coconut_case_item_0 = e.trig[0]  # pyright: ignore[reportGeneralTypeIssues]  #659 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #659 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #659 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #659 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #659 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #659 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #659 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #659 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #659 (line in Coconut source)
            _coconut_case_item_3 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #659 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, LinExpr)  #659 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3.terms, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3.terms, (_coconut.str, _coconut.bytes))  #659 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3.terms) == 0  #659 (line in Coconut source)
            _coconut_case_c_7 = e.linear.constant  #659 (line in Coconut source)
            _coconut_case_theta_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #659 (line in Coconut source)
            _coconut_case_alpha_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #659 (line in Coconut source)
            _coconut_case_n_2 = _coconut_case_item_3.constant  #663 (line in Coconut source)
            if abs(_coconut_case_c_7) <= abs(_coconut_case_n_2):  #663 (line in Coconut source)
                return _add(deps, orig, Expr(LinExpr(_coconut_case_alpha_0 - _math.asin(-_coconut_case_c_7 / _coconut_case_n_2), _coconut_case_theta_0)))  #664 (line in Coconut source)
        if _coconut.isinstance(e, Expr) and _coconut.isinstance(e.linear, LinExpr) and _coconut.isinstance(e.trig, _coconut.abc.Sequence) and not _coconut.isinstance(e.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(e.trig) == 1 and _coconut.isinstance(e.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(e.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(e.nonlinear) == 0 and _coconut.bool():  #668 (line in Coconut source)
            _coconut_case_item_4 = e.trig[0]  # pyright: ignore[reportGeneralTypeIssues]  #665 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #665 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #665 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #665 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #665 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #665 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #665 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #665 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #665 (line in Coconut source)
            _coconut_case_item_7 = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #665 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, LinExpr)  #668 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7.terms, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7.terms, (_coconut.str, _coconut.bytes))  #668 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7.terms) == 0  #668 (line in Coconut source)
            _coconut_case_c_8 = e.linear.constant  #668 (line in Coconut source)
            terms = e.linear.terms  #668 (line in Coconut source)
            _coconut_case_lin_4 = e.linear  #665 (line in Coconut source)
            _coconut_case_theta_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #665 (line in Coconut source)
            _coconut_case_alpha_1 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #665 (line in Coconut source)
            _coconut_case_n_3 = _coconut_case_item_7.constant  #669 (line in Coconut source)
            if terms:  #669 (line in Coconut source)
                _coconut_case_known_1 = deps.sums.get(_coconut_case_theta_1, _coconut_frozendict())  #671 (line in Coconut source)
                replaced = reduce(  #672 (line in Coconut source)
                    (_coconut.operator.add),  #673 (line in Coconut source)
                    (c2 * (_coconut_case_known_1[v] if v in _coconut_case_known_1 else makeVariable(v)) for v, c2 in terms),  #674 (line in Coconut source)
                    _coconut_case_c_8 + _coconut_case_n_3 * _sine(Expr(LinExpr(_coconut_case_alpha_1, _coconut_case_theta_1))))  #675 (line in Coconut source)
                again = _sine_and_more(replaced) if _coconut_case_known_1 else (_coconut_case_lin_4, _coconut_case_alpha_1, _coconut_case_n_3)  #677 (line in Coconut source)
                return (  #678 (line in Coconut source)
                    _add(deps, orig, replaced)  #679 (line in Coconut source)
                    if again is None  #680 (line in Coconut source)
                    else Right(_with_sum(deps, _coconut_case_theta_1, *again)))  #681 (line in Coconut source)
        if _coconut.isinstance(e, Expr) and _coconut.isinstance(e.linear, LinExpr) and _coconut.isinstance(e.linear.terms, _coconut.abc.Sequence) and not _coconut.isinstance(e.linear.terms, (_coconut.str, _coconut.bytes)) and _coconut.len(e.linear.terms) == 0 and _coconut.isinstance(e.trig, _coconut.abc.Sequence) and not _coconut.isinstance(e.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(e.trig) == 1 and _coconut.isinstance(e.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(e.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(e.nonlinear) == 0 and _coconut.bool():  #683 (line in Coconut source)
            _coconut_case_item_8 = e.trig[0]  # pyright: ignore[reportGeneralTypeIssues]  #683 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #683 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #683 (line in Coconut source)
            _coconut_case_item_9 = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #683 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #683 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 1  #683 (line in Coconut source)
            _coconut_case_item_10 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #683 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #683 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #683 (line in Coconut source)
            _coconut_case_x_14 = e.linear.constant  #683 (line in Coconut source)
            _coconut_case_theta_2 = _coconut_case_item_8[0]  # pyright: ignore[reportGeneralTypeIssues]  #683 (line in Coconut source)
            a = _coconut_case_item_10[0]  # pyright: ignore[reportGeneralTypeIssues]  #683 (line in Coconut source)
            _coconut_case_n_4 = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #683 (line in Coconut source)
            return _add_sine_equation(  #683 (line in Coconut source)
                deps, _coconut_case_theta_2, _coconut_case_n_4, a, _coconut_case_x_14)  #684 (line in Coconut source)
        return Right(deps._replace(nonlinear=(e, *deps.nonlinear)))  #686 (line in Coconut source)


else:  #645 (line in Coconut source)
    @_coconut_tco  #645 (line in Coconut source)
    @_coconut_match_params('0 deps, orig, e', {"deps": 'Dependencies', "orig": 'Expr', "e": 'Expr', "return": 'Either[DepError, Dependencies]'})  #645 (line in Coconut source)
    def _add(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #645 (line in Coconut source)
        """Adds an equation, which is shown as the second argument if it's wrong."""  #645 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #645 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #645 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #645 (line in Coconut source)
        if not _coconut_match_check_11:  #648 (line in Coconut source)
            if not TYPE_CHECKING:  #648 (line in Coconut source)
                _coconut_case_fact_5 = (_coconut.isinstance(_coconut_match_args[2], Expr)) if _coconut_match_args_len == 3 else False  #648 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5:  #648 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("orig" not in _coconut_match_kwargs):  #648 (line in Coconut source)
                    _coconut_match_set_name_orig = _coconut_match_args[1]  #648 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_args[2]  #648 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_139, Expr)):  #648 (line in Coconut source)
                        _coconut_match_temp_140 = _coconut_match_data_fields(_coconut_match_temp_139, Expr, 'Expr', 3)  #648 (line in Coconut source)
                        if _coconut_match_temp_140 is not None:  #648 (line in Coconut source)
                            _coconut_match_temp_141 = _coconut_match_temp_140[0]  #648 (line in Coconut source)
                            _coconut_match_temp_142 = _coconut_match_temp_140[1]  #648 (line in Coconut source)
                            _coconut_match_temp_143 = _coconut_match_temp_140[2]  #648 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_141, LinExpr)) and ((_coconut.isinstance(_coconut_match_temp_142, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_142, _coconut.list) or _coconut.isinstance(_coconut_match_temp_142, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_142, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_142) == 0) and ((_coconut.isinstance(_coconut_match_temp_143, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_143, _coconut.list) or _coconut.isinstance(_coconut_match_temp_143, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_143, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_143) == 0):  #648 (line in Coconut source)
                                _coconut_match_temp_144 = _coconut_match_temp_141 if _coconut_type(_coconut_match_temp_141) is LinExpr and _coconut.len(_coconut_match_temp_141) == 2 else _coconut_match_data_fields(_coconut_match_temp_141, LinExpr, 'LinExpr', 2)  #648 (line in Coconut source)
                                if _coconut_match_temp_144 is not None:  #648 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_144[0]  #648 (line in Coconut source)
                                    _coconut_match_temp_145 = _coconut_match_temp_144[1]  #648 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_145, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_145, _coconut.list) or _coconut.isinstance(_coconut_match_temp_145, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_145, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_145) == 0):  #648 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #648 (line in Coconut source)
                                            _coconut_match_check_11 = True  #648 (line in Coconut source)
                if _coconut_match_check_11:  #648 (line in Coconut source)
                    orig = _coconut_match_set_name_orig  #648 (line in Coconut source)
                    c = _coconut_match_set_name_c  #648 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_145, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_145, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_145, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_142, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_142, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_142, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_143, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_143, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_143, _coconut.str_like_types)):  #648 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, orig, Expr(LinExpr(c, ()), (), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #648 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(  #648 (line in Coconut source)
                        RedundantEq(orig) if abs(c) < 0.0001 else InconsistentEq(c, orig))  #649 (line in Coconut source)

        if not _coconut_match_check_11:  #651 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5:  #651 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("deps" not in _coconut_match_kwargs):  #651 (line in Coconut source)
                    _coconut_match_set_name_deps = _coconut_match_args[0]  #651 (line in Coconut source)
                    _coconut_match_temp_146 = _coconut_match_args[2]  #651 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_146, Expr)):  #651 (line in Coconut source)
                        _coconut_match_temp_147 = _coconut_match_data_fields(_coconut_match_temp_146, Expr, 'Expr', 3)  #651 (line in Coconut source)
                        if _coconut_match_temp_147 is not None:  #651 (line in Coconut source)
                            _coconut_match_set_name_lin = _coconut_match_temp_147[0]  #651 (line in Coconut source)
                            _coconut_match_temp_148 = _coconut_match_temp_147[1]  #651 (line in Coconut source)
                            _coconut_match_temp_149 = _coconut_match_temp_147[2]  #651 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list) or _coconut.isinstance(_coconut_match_temp_148, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_148, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_148) == 0) and ((_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list) or _coconut.isinstance(_coconut_match_temp_149, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_149, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_149) == 0):  #651 (line in Coconut source)
                                if not _coconut_match_kwargs:  #651 (line in Coconut source)
                                    _coconut_match_check_11 = True  #651 (line in Coconut source)
                if _coconut_match_check_11:  #651 (line in Coconut source)
                    deps = _coconut_match_set_name_deps  #651 (line in Coconut source)
                    lin = _coconut_match_set_name_lin  #651 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_148, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_148, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_149, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_149, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_149, _coconut.str_like_types)):  #651 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(deps, _, Expr(lin, (), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #651 (line in Coconut source)

                    v, _, value = _solved_for_most(lin)  #652 (line in Coconut source)
                    known = frozendict(  #653 (line in Coconut source)
                        ((k, _subst_linear(_coconut_frozendict({v: value}), x)) for k, x in deps.linear.items()))  #654 (line in Coconut source)
                    return _coconut_tail_call_of(_add_all)(  #656 (line in Coconut source)
                        Dependencies(known | _coconut_frozendict({v: value}), (), _coconut_frozendict(), ()), _others(deps))  #657 (line in Coconut source)

        if not _coconut_match_check_11:  #659 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5:  #659 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("deps" not in _coconut_match_kwargs) and ("orig" not in _coconut_match_kwargs):  #659 (line in Coconut source)
                    _coconut_match_set_name_deps = _coconut_match_args[0]  #659 (line in Coconut source)
                    _coconut_match_set_name_orig = _coconut_match_args[1]  #659 (line in Coconut source)
                    _coconut_match_temp_150 = _coconut_match_args[2]  #659 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_150, Expr)):  #659 (line in Coconut source)
                        _coconut_match_temp_151 = _coconut_match_data_fields(_coconut_match_temp_150, Expr, 'Expr', 3)  #659 (line in Coconut source)
                        if _coconut_match_temp_151 is not None:  #659 (line in Coconut source)
                            _coconut_match_temp_152 = _coconut_match_temp_151[0]  #659 (line in Coconut source)
                            _coconut_match_temp_153 = _coconut_match_temp_151[1]  #659 (line in Coconut source)
                            _coconut_match_temp_154 = _coconut_match_temp_151[2]  #659 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_152, LinExpr)) and ((_coconut.isinstance(_coconut_match_temp_153, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_153, _coconut.list) or _coconut.isinstance(_coconut_match_temp_153, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_153, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_153) == 1) and ((_coconut.isinstance(_coconut_match_temp_154, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_154, _coconut.list) or _coconut.isinstance(_coconut_match_temp_154, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_154, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_154) == 0):  #659 (line in Coconut source)
                                _coconut_match_temp_155 = _coconut_match_temp_152 if _coconut_type(_coconut_match_temp_152) is LinExpr and _coconut.len(_coconut_match_temp_152) == 2 else _coconut_match_data_fields(_coconut_match_temp_152, LinExpr, 'LinExpr', 2)  #659 (line in Coconut source)
                                _coconut_match_temp_156 = _coconut_match_temp_153[0]  #659 (line in Coconut source)
                                if (_coconut_match_temp_155 is not None) and ((_coconut.isinstance(_coconut_match_temp_156, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_156, _coconut.list) or _coconut.isinstance(_coconut_match_temp_156, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_156, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_156) == 2):  #659 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_155[0]  #659 (line in Coconut source)
                                    _coconut_match_temp_157 = _coconut_match_temp_155[1]  #659 (line in Coconut source)
                                    _coconut_match_set_name_theta = _coconut_match_temp_156[0]  #659 (line in Coconut source)
                                    _coconut_match_temp_158 = _coconut_match_temp_156[1]  #659 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_157, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_157, _coconut.list) or _coconut.isinstance(_coconut_match_temp_157, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_157, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_157) == 0) and ((_coconut.isinstance(_coconut_match_temp_158, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_158, _coconut.list) or _coconut.isinstance(_coconut_match_temp_158, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_158, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_158) == 1):  #659 (line in Coconut source)
                                        _coconut_match_temp_159 = _coconut_match_temp_158[0]  #659 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_159, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_159, _coconut.list) or _coconut.isinstance(_coconut_match_temp_159, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_159, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_159) == 2):  #659 (line in Coconut source)
                                            _coconut_match_set_name_alpha = _coconut_match_temp_159[0]  #659 (line in Coconut source)
                                            _coconut_match_temp_160 = _coconut_match_temp_159[1]  #659 (line in Coconut source)
                                            if _coconut.isinstance(_coconut_match_temp_160, LinExpr):  #659 (line in Coconut source)
                                                _coconut_match_temp_161 = _coconut_match_temp_160 if _coconut_type(_coconut_match_temp_160) is LinExpr and _coconut.len(_coconut_match_temp_160) == 2 else _coconut_match_data_fields(_coconut_match_temp_160, LinExpr, 'LinExpr', 2)  #659 (line in Coconut source)
                                                if _coconut_match_temp_161 is not None:  #659 (line in Coconut source)
                                                    _coconut_match_set_name_n = _coconut_match_temp_161[0]  #659 (line in Coconut source)
                                                    _coconut_match_temp_162 = _coconut_match_temp_161[1]  #659 (line in Coconut source)
                                                    if ((_coconut.isinstance(_coconut_match_temp_162, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_162, _coconut.list) or _coconut.isinstance(_coconut_match_temp_162, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_162, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_162) == 0):  #659 (line in Coconut source)
                                                        if not _coconut_match_kwargs:  #659 (line in Coconut source)
                                                            _coconut_match_check_11 = True  #659 (line in Coconut source)
                if _coconut_match_check_11:  #659 (line in Coconut source)
                    deps = _coconut_match_set_name_deps  #659 (line in Coconut source)
                    orig = _coconut_match_set_name_orig  #659 (line in Coconut source)
                    c = _coconut_match_set_name_c  #659 (line in Coconut source)
                    theta = _coconut_match_set_name_theta  #659 (line in Coconut source)
                    alpha = _coconut_match_set_name_alpha  #659 (line in Coconut source)
                    n = _coconut_match_set_name_n  #659 (line in Coconut source)
                    if abs(c) <= abs(n):  #663 (line in Coconut source)
                        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_157, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_157, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_157, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_153, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_153, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_153, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_156, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_156, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_156, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_158, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_158, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_158, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_159, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_159, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_159, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_162, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_162, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_162, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_154, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_154, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_154, _coconut.str_like_types)):  #659 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(deps, orig, Expr(LinExpr(c, ()), [(theta, [(alpha, LinExpr(n, ()))])], ()), if abs(c) <= abs(n))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #659 (line in Coconut source)

                        return _coconut_tail_call_of(_add)(deps, orig, Expr(LinExpr(alpha - _math.asin(-c / n), theta)))  #664 (line in Coconut source)
                    else:  #659 (line in Coconut source)
                        _coconut_match_check_11 = False  #659 (line in Coconut source)
                        if not TYPE_CHECKING:  #659 (line in Coconut source)
                            _coconut_case_fact_5 = (_coconut.isinstance(_coconut_match_args[2], Expr)) if _coconut_match_args_len == 3 else False  #659 (line in Coconut source)

        if not _coconut_match_check_11:  #665 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5:  #665 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("deps" not in _coconut_match_kwargs) and ("orig" not in _coconut_match_kwargs):  #665 (line in Coconut source)
                    _coconut_match_set_name_deps = _coconut_match_args[0]  #665 (line in Coconut source)
                    _coconut_match_set_name_orig = _coconut_match_args[1]  #665 (line in Coconut source)
                    _coconut_match_temp_163 = _coconut_match_args[2]  #665 (line in Coconut source)
                    if (not TYPE_CHECKING or  #665 (line in Coconut source)
                        _coconut.isinstance(_coconut_match_temp_163, Expr)):  #667 (line in Coconut source)
                        _coconut_match_temp_164 = _coconut_match_data_fields(_coconut_match_temp_163, Expr, 'Expr', 3)  #665 (line in Coconut source)
                        if _coconut_match_temp_164 is not None:  #665 (line in Coconut source)
                            _coconut_match_set_name_lin = _coconut_match_temp_164[0]  #665 (line in Coconut source)
                            _coconut_match_temp_165 = _coconut_match_temp_164[0]  #665 (line in Coconut source)
                            _coconut_match_temp_166 = _coconut_match_temp_164[1]  #665 (line in Coconut source)
                            _coconut_match_temp_167 = _coconut_match_temp_164[2]  #665 (line in Coconut source)
                            if (  #665 (line in Coconut source)
                                _coconut.isinstance(_coconut_match_temp_165, LinExpr)) and ((_coconut.isinstance(_coconut_match_temp_166, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_166, _coconut.list) or _coconut.isinstance(_coconut_match_temp_166, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_166, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_166) == 1) and ((_coconut.isinstance(_coconut_match_temp_167, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_167, _coconut.list) or _coconut.isinstance(_coconut_match_temp_167, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_167, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_167) == 0):  #668 (line in Coconut source)
                                _coconut_match_temp_168 = _coconut_match_temp_165 if _coconut_type(_coconut_match_temp_165) is LinExpr and _coconut.len(_coconut_match_temp_165) == 2 else _coconut_match_data_fields(_coconut_match_temp_165, LinExpr, 'LinExpr', 2)  #665 (line in Coconut source)
                                _coconut_match_temp_169 = _coconut_match_temp_166[0]  #665 (line in Coconut source)
                                if (_coconut_match_temp_168 is not None) and ((_coconut.isinstance(_coconut_match_temp_169, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_169, _coconut.list) or _coconut.isinstance(_coconut_match_temp_169, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_169, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_169) == 2):  #665 (line in Coconut source)
                                    _coconut_match_set_name_c = _coconut_match_temp_168[0]  #665 (line in Coconut source)
                                    _coconut_match_set_name_terms = _coconut_match_temp_168[1]  #665 (line in Coconut source)
                                    _coconut_match_set_name_theta = _coconut_match_temp_169[0]  #665 (line in Coconut source)
                                    _coconut_match_temp_170 = _coconut_match_temp_169[1]  #665 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_170, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_170, _coconut.list) or _coconut.isinstance(_coconut_match_temp_170, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_170, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_170) == 1):  #665 (line in Coconut source)
                                        _coconut_match_temp_171 = _coconut_match_temp_170[0]  #665 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_171, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_171, _coconut.list) or _coconut.isinstance(_coconut_match_temp_171, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_171, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_171) == 2):  #665 (line in Coconut source)
                                            _coconut_match_set_name_alpha = _coconut_match_temp_171[0]  #665 (line in Coconut source)
                                            _coconut_match_temp_172 = _coconut_match_temp_171[1]  #665 (line in Coconut source)
                                            if _coconut.isinstance(_coconut_match_temp_172, LinExpr):  #665 (line in Coconut source)
                                                _coconut_match_temp_173 = _coconut_match_temp_172 if _coconut_type(_coconut_match_temp_172) is LinExpr and _coconut.len(_coconut_match_temp_172) == 2 else _coconut_match_data_fields(_coconut_match_temp_172, LinExpr, 'LinExpr', 2)  #665 (line in Coconut source)
                                                if _coconut_match_temp_173 is not None:  #665 (line in Coconut source)
                                                    _coconut_match_set_name_n = _coconut_match_temp_173[0]  #665 (line in Coconut source)
                                                    _coconut_match_temp_174 = _coconut_match_temp_173[1]  #665 (line in Coconut source)
                                                    if ((_coconut.isinstance(_coconut_match_temp_174, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_174, _coconut.list) or _coconut.isinstance(_coconut_match_temp_174, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_174, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_174) == 0):  #665 (line in Coconut source)
                                                        if not _coconut_match_kwargs:  #665 (line in Coconut source)
                                                            _coconut_match_check_11 = True  #665 (line in Coconut source)
                if _coconut_match_check_11:  #665 (line in Coconut source)
                    deps = _coconut_match_set_name_deps  #665 (line in Coconut source)
                    orig = _coconut_match_set_name_orig  #665 (line in Coconut source)
                    lin = _coconut_match_set_name_lin  #665 (line in Coconut source)
                    c = _coconut_match_set_name_c  #665 (line in Coconut source)
                    terms = _coconut_match_set_name_terms  #665 (line in Coconut source)
                    theta = _coconut_match_set_name_theta  #665 (line in Coconut source)
                    alpha = _coconut_match_set_name_alpha  #665 (line in Coconut source)
                    n = _coconut_match_set_name_n  #665 (line in Coconut source)
                    if terms:  #669 (line in Coconut source)
                        if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_166, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_166, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_166, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_169, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_169, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_169, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_170, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_170, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_170, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_171, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_171, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_171, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_174, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_174, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_174, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_167, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_167, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_167, _coconut.str_like_types)):  #665 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(deps, orig, Expr(LinExpr(c, terms) as lin, [(theta, [(alpha, LinExpr(n, ()))])], ()), if terms)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #665 (line in Coconut source)

                        known = deps.sums.get(theta, _coconut_frozendict())  #671 (line in Coconut source)
                        replaced = reduce(  #672 (line in Coconut source)
                            (_coconut.operator.add),  #673 (line in Coconut source)
                            (c2 * (known[v] if v in known else makeVariable(v)) for v, c2 in terms),  #674 (line in Coconut source)
                            c + n * _sine(Expr(LinExpr(alpha, theta))))  #675 (line in Coconut source)
                        again = _sine_and_more(replaced) if known else (lin, alpha, n)  #677 (line in Coconut source)
                        if again is None:  #680 (line in Coconut source)
                            return _coconut_tail_call_of(_add)(deps, orig, replaced)  #679 (line in Coconut source)
                        return _coconut_tail_call_of(Right)(_with_sum(deps, theta, *again))  #681 (line in Coconut source)
                    else:  #665 (line in Coconut source)
                        _coconut_match_check_11 = False  #665 (line in Coconut source)
                        if not TYPE_CHECKING:  #665 (line in Coconut source)
                            _coconut_case_fact_5 = (_coconut.isinstance(_coconut_match_args[2],  #665 (line in Coconut source)
                                Expr)) if _coconut_match_args_len == 3 else False  #668 (line in Coconut source)

        if not _coconut_match_check_11:  #683 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_5:  #683 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("deps" not in _coconut_match_kwargs):  #683 (line in Coconut source)
                    _coconut_match_set_name_deps = _coconut_match_args[0]  #683 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut_match_args[2]  #683 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_175, Expr)):  #683 (line in Coconut source)
                        _coconut_match_temp_176 = _coconut_match_data_fields(_coconut_match_temp_175, Expr, 'Expr', 3)  #683 (line in Coconut source)
                        if _coconut_match_temp_176 is not None:  #683 (line in Coconut source)
                            _coconut_match_temp_177 = _coconut_match_temp_176[0]  #683 (line in Coconut source)
                            _coconut_match_temp_178 = _coconut_match_temp_176[1]  #683 (line in Coconut source)
                            _coconut_match_temp_179 = _coconut_match_temp_176[2]  #683 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_177, LinExpr)) and ((_coconut.isinstance(_coconut_match_temp_178, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_178, _coconut.list) or _coconut.isinstance(_coconut_match_temp_178, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_178, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_178) == 1) and ((_coconut.isinstance(_coconut_match_temp_179, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_179, _coconut.list) or _coconut.isinstance(_coconut_match_temp_179, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_179, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_179) == 0):  #683 (line in Coconut source)
                                _coconut_match_temp_180 = _coconut_match_temp_177 if _coconut_type(_coconut_match_temp_177) is LinExpr and _coconut.len(_coconut_match_temp_177) == 2 else _coconut_match_data_fields(_coconut_match_temp_177, LinExpr, 'LinExpr', 2)  #683 (line in Coconut source)
                                _coconut_match_temp_181 = _coconut_match_temp_178[0]  #683 (line in Coconut source)
                                if (_coconut_match_temp_180 is not None) and ((_coconut.isinstance(_coconut_match_temp_181, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_181, _coconut.list) or _coconut.isinstance(_coconut_match_temp_181, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_181, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_181) == 2):  #683 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_180[0]  #683 (line in Coconut source)
                                    _coconut_match_temp_182 = _coconut_match_temp_180[1]  #683 (line in Coconut source)
                                    _coconut_match_set_name_theta = _coconut_match_temp_181[0]  #683 (line in Coconut source)
                                    _coconut_match_temp_183 = _coconut_match_temp_181[1]  #683 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_182, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_182, _coconut.list) or _coconut.isinstance(_coconut_match_temp_182, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_182, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_182) == 0) and ((_coconut.isinstance(_coconut_match_temp_183, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_183, _coconut.list) or _coconut.isinstance(_coconut_match_temp_183, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_183, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_183) == 1):  #683 (line in Coconut source)
                                        _coconut_match_temp_184 = _coconut_match_temp_183[0]  #683 (line in Coconut source)
                                        if ((_coconut.isinstance(_coconut_match_temp_184, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_184, _coconut.list) or _coconut.isinstance(_coconut_match_temp_184, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_184, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_184) == 2):  #683 (line in Coconut source)
                                            _coconut_match_set_name_a = _coconut_match_temp_184[0]  #683 (line in Coconut source)
                                            _coconut_match_set_name_n = _coconut_match_temp_184[1]  #683 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #683 (line in Coconut source)
                                                _coconut_match_check_11 = True  #683 (line in Coconut source)
                if _coconut_match_check_11:  #683 (line in Coconut source)
                    deps = _coconut_match_set_name_deps  #683 (line in Coconut source)
                    x = _coconut_match_set_name_x  #683 (line in Coconut source)
                    theta = _coconut_match_set_name_theta  #683 (line in Coconut source)
                    a = _coconut_match_set_name_a  #683 (line in Coconut source)
                    n = _coconut_match_set_name_n  #683 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_182, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_182, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_182, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_178, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_178, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_178, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_181, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_181, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_181, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_183, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_183, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_183, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_184, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_184, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_184, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_179, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_179, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_179, _coconut.str_like_types)):  #683 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(deps, _, Expr(LinExpr(x, ()), [(theta, [(a, n)])], ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #683 (line in Coconut source)

                    return _coconut_tail_call_of(_add_sine_equation)(  #683 (line in Coconut source)
                        deps, theta, n, a, x)  #684 (line in Coconut source)

        if not _coconut_match_check_11:  #686 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("deps" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #686 (line in Coconut source)
                _coconut_match_set_name_deps = _coconut_match_args[0]  #686 (line in Coconut source)
                _coconut_match_temp_185 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #686 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_185  #686 (line in Coconut source)
                if not _coconut_match_kwargs:  #686 (line in Coconut source)
                    _coconut_match_check_11 = True  #686 (line in Coconut source)
            if _coconut_match_check_11:  #686 (line in Coconut source)
                deps = _coconut_match_set_name_deps  #686 (line in Coconut source)
                e = _coconut_match_set_name_e  #686 (line in Coconut source)

                return _coconut_tail_call_of(Right)(deps._replace(nonlinear=(e, *deps.nonlinear)))  #686 (line in Coconut source)



        if _coconut_match_check_11 is False:  #645 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _add', _coconut_match_args, _coconut_match_kwargs)  #645 (line in Coconut source)




if TYPE_CHECKING:  #689 (line in Coconut source)
    def _sine_and_more(e: Expr) -> _coconut.typing.Optional[(_coconut.typing.Tuple[LinExpr, float, float])]:  #689 (line in Coconut source)
        """What's in an expression of the kind that Dependencies has in its sums."""  #689 (line in Coconut source)

        if _coconut.isinstance(e, Expr) and _coconut.isinstance(e.trig, _coconut.abc.Sequence) and not _coconut.isinstance(e.trig, (_coconut.str, _coconut.bytes)) and _coconut.len(e.trig) == 1 and _coconut.isinstance(e.nonlinear, _coconut.abc.Sequence) and not _coconut.isinstance(e.nonlinear, (_coconut.str, _coconut.bytes)) and _coconut.len(e.nonlinear) == 0 and _coconut.bool():  #692 (line in Coconut source)
            _coconut_case_item_11 = e.trig[0]  # pyright: ignore[reportGeneralTypeIssues]  #692 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #692 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 2  #692 (line in Coconut source)
            _coconut_case_item_12 = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #692 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #692 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 1  #692 (line in Coconut source)
            _coconut_case_item_13 = _coconut_case_item_12[0]  # pyright: ignore[reportGeneralTypeIssues]  #692 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #692 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 2  #692 (line in Coconut source)
            _coconut_case_item_14 = _coconut_case_item_13[1]  # pyright: ignore[reportGeneralTypeIssues]  #692 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, LinExpr)  #692 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14.terms, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_14.terms, (_coconut.str, _coconut.bytes))  #692 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14.terms) == 0  #692 (line in Coconut source)
            lin = e.linear  #692 (line in Coconut source)
            alpha = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #692 (line in Coconut source)
            n = _coconut_case_item_14.constant  #692 (line in Coconut source)
            if lin.terms:  #692 (line in Coconut source)
                return (lin, alpha, n)  #692 (line in Coconut source)
        return None  #693 (line in Coconut source)


else:  #689 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[LinExpr, float, float])]'})  #689 (line in Coconut source)
    def _sine_and_more(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #689 (line in Coconut source)
        """What's in an expression of the kind that Dependencies has in its sums."""  #689 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #689 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #689 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #689 (line in Coconut source)
        if not _coconut_match_check_12:  #692 (line in Coconut source)
            if _coconut_match_args_len == 1:  #692 (line in Coconut source)
                _coconut_match_temp_186 = _coconut_match_args[0]  #692 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_186, Expr):  #692 (line in Coconut source)
                    _coconut_match_temp_187 = _coconut_match_data_fields(_coconut_match_temp_186, Expr, 'Expr', 3)  #692 (line in Coconut source)
                    if _coconut_match_temp_187 is not None:  #692 (line in Coconut source)
                        _coconut_match_set_name_lin = _coconut_match_temp_187[0]  #692 (line in Coconut source)
                        _coconut_match_temp_188 = _coconut_match_temp_187[1]  #692 (line in Coconut source)
                        _coconut_match_temp_189 = _coconut_match_temp_187[2]  #692 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_188, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_188, _coconut.list) or _coconut.isinstance(_coconut_match_temp_188, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_188, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_188) == 1) and ((_coconut.isinstance(_coconut_match_temp_189, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_189, _coconut.list) or _coconut.isinstance(_coconut_match_temp_189, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_189, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_189) == 0):  #692 (line in Coconut source)
                            _coconut_match_temp_190 = _coconut_match_temp_188[0]  #692 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_190, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_190, _coconut.list) or _coconut.isinstance(_coconut_match_temp_190, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_190, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_190) == 2):  #692 (line in Coconut source)
                                _coconut_match_temp_191 = _coconut_match_temp_190[1]  #692 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_191, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_191, _coconut.list) or _coconut.isinstance(_coconut_match_temp_191, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_191, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_191) == 1):  #692 (line in Coconut source)
                                    _coconut_match_temp_192 = _coconut_match_temp_191[0]  #692 (line in Coconut source)
                                    if ((_coconut.isinstance(_coconut_match_temp_192, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_192, _coconut.list) or _coconut.isinstance(_coconut_match_temp_192, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_192, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_192) == 2):  #692 (line in Coconut source)
                                        _coconut_match_set_name_alpha = _coconut_match_temp_192[0]  #692 (line in Coconut source)
                                        _coconut_match_temp_193 = _coconut_match_temp_192[1]  #692 (line in Coconut source)
                                        if _coconut.isinstance(_coconut_match_temp_193, LinExpr):  #692 (line in Coconut source)
                                            _coconut_match_temp_194 = _coconut_match_temp_193 if _coconut_type(_coconut_match_temp_193) is LinExpr and _coconut.len(_coconut_match_temp_193) == 2 else _coconut_match_data_fields(_coconut_match_temp_193, LinExpr, 'LinExpr', 2)  #692 (line in Coconut source)
                                            if _coconut_match_temp_194 is not None:  #692 (line in Coconut source)
                                                _coconut_match_set_name_n = _coconut_match_temp_194[0]  #692 (line in Coconut source)
                                                _coconut_match_temp_195 = _coconut_match_temp_194[1]  #692 (line in Coconut source)
                                                if ((_coconut.isinstance(_coconut_match_temp_195, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_195, _coconut.list) or _coconut.isinstance(_coconut_match_temp_195, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_195, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_195) == 0):  #692 (line in Coconut source)
                                                    if not _coconut_match_kwargs:  #692 (line in Coconut source)
                                                        _coconut_match_check_12 = True  #692 (line in Coconut source)
            if _coconut_match_check_12:  #692 (line in Coconut source)
                lin = _coconut_match_set_name_lin  #692 (line in Coconut source)
                alpha = _coconut_match_set_name_alpha  #692 (line in Coconut source)
                n = _coconut_match_set_name_n  #692 (line in Coconut source)
                if lin.terms:  #692 (line in Coconut source)
                    if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_188, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_188, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_188, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_190, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_190, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_190, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_191, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_191, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_191, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_192, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_192, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_192, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_195, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_195, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_195, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_189, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_189, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_189, _coconut.str_like_types)):  #692 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Expr(lin, [(_, [(alpha, LinExpr(n, ()))])], ()) if lin.terms)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #692 (line in Coconut source)

                    return (lin, alpha, n)  #692 (line in Coconut source)
                else:  #692 (line in Coconut source)
                    _coconut_match_check_12 = False  #692 (line in Coconut source)

        if not _coconut_match_check_12:  #693 (line in Coconut source)
            if _coconut_match_args_len == 1:  #693 (line in Coconut source)
                if not _coconut_match_kwargs:  #693 (line in Coconut source)
                    _coconut_match_check_12 = True  #693 (line in Coconut source)
            if _coconut_match_check_12:  #693 (line in Coconut source)

                return None  #693 (line in Coconut source)



        if _coconut_match_check_12 is False:  #689 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _sine_and_more', _coconut_match_args, _coconut_match_kwargs)  #689 (line in Coconut source)




@_coconut_tco  #696 (line in Coconut source)
def _with_sum(  #696 (line in Coconut source)
    deps: Dependencies,  #697 (line in Coconut source)
    theta: _Terms,  #698 (line in Coconut source)
    lin: LinExpr,  #699 (line in Coconut source)
    alpha: float,  #700 (line in Coconut source)
    n: float  #701 (line in Coconut source)
    ) -> Dependencies:  #702 (line in Coconut source)
    v, c, rest = _solved_for_most(lin)  #703 (line in Coconut source)
    value = Expr(rest, ((theta, ((alpha, LinExpr(-n / c, ())),)),))  #704 (line in Coconut source)
    return _coconut_tail_call_of(deps._replace)(  #705 (line in Coconut source)
        sums=frozendict({  #706 (line in Coconut source)
            **deps.sums, theta: frozendict({v: value, **deps.sums.get(theta, _coconut_frozendict())})}))  #707 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_sum)  #696 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def _add_sine_equation(  #712 (line in Coconut source)
    deps: Dependencies,  #713 (line in Coconut source)
    theta: _Terms,  #714 (line in Coconut source)
    n: LinExpr,  #715 (line in Coconut source)
    a: float,  #716 (line in Coconut source)
    x: float  #717 (line in Coconut source)
    ) -> Either[DepError, Dependencies]:  #718 (line in Coconut source)
    """
    n*sin(theta + a) + x = 0, which can be solved for both the angle and the
    amplitude with another equation like that, whose alpha is different enough.
    """  #722 (line in Coconut source)
    similar = [  #723 (line in Coconut source)
        (b, y / r, i)  #724 (line in Coconut source)
        for i, (t, m, b, y) in enumerate(deps.sines)  #725 (line in Coconut source)
        if t == theta  #726 (line in Coconut source)
        for r in (_ratio(m, n),)  #727 (line in Coconut source)
        if r and _apart_mod_pi(b, a) > _math.pi / 8]  #728 (line in Coconut source)
    if not similar:  #730 (line in Coconut source)
        return _coconut_tail_call_of(Right)(deps._replace(sines=((theta, n, a, x), *deps.sines)))  #731 (line in Coconut source)
    if TYPE_CHECKING:  #732 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_apart_mod_pi(b, a)) for [b, _coconut_wildcard, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #732 (line in Coconut source)
    else:  #732 (line in Coconut source)
        @_coconut_tco  #732 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #732 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #732 (line in Coconut source)
            if TYPE_CHECKING:  #732 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #732 (line in Coconut source)
                b = _coconut.unmatched  #732 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #732 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #732 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #732 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((b, _, _))', _coconut_match_args, _coconut_match_kwargs)  #732 (line in Coconut source)
            _coconut_match_temp_196 = _coconut_match_args[0]  #732 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_196, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_196, _coconut.list) or _coconut.isinstance(_coconut_match_temp_196, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_196, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_196) == 3)):  #732 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((b, _, _))', _coconut_match_args, _coconut_match_kwargs)  #732 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_196[0]  #732 (line in Coconut source)
            if _coconut_match_kwargs:  #732 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((b, _, _))', _coconut_match_args, _coconut_match_kwargs)  #732 (line in Coconut source)
            b = _coconut_match_set_name_b  #732 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_196, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_196, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_196, _coconut.str_like_types)):  #732 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((b, _, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #732 (line in Coconut source)
            return _coconut_tail_call_of(_apart_mod_pi)(b, a)  #732 (line in Coconut source)

    b, y, place = max(similar, key=((lambda _coconut_lambda_arg_0: ([(_apart_mod_pi(b, a)) for [b, _coconut_wildcard, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #732 (line in Coconut source)
    d = _math.sin(a - b)  #733 (line in Coconut source)
    e = y * _math.cos(a - b) - x  #734 (line in Coconut source)
    angle = (_math.pi / 2 if e == 0 else _math.atan(-y * d / e)) - b + (  #735 (line in Coconut source)
        _math.pi if d * e < 0 else 0)  #736 (line in Coconut source)
    amplitude = _math.sqrt(y * y + e * e / (d * d))  #738 (line in Coconut source)
    rest = (*deps.sines[:place], *deps.sines[place + 1:])  #739 (line in Coconut source)
    return _coconut_tail_call_of(_add_all)(  #740 (line in Coconut source)
        deps._replace(sines=rest),  #741 (line in Coconut source)
        [Expr(LinExpr(-angle, theta)), Expr(n) - amplitude])  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_sine_equation)  #712 (line in Coconut source)


def _apart_mod_pi(x: float, y: float) -> float:  #746 (line in Coconut source)
    return abs(_math.remainder(x - y, _math.pi))  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_apart_mod_pi)  #746 (line in Coconut source)


def _solved_for_most(x: LinExpr) -> (_coconut.typing.Tuple[T.Any, float, LinExpr]):  #749 (line in Coconut source)
    """Solves an equation for the variable with the largest coefficient."""  #750 (line in Coconut source)
    if TYPE_CHECKING:  #751 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(abs(c)) for [_coconut_wildcard, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #751 (line in Coconut source)
    else:  #751 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #751 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #751 (line in Coconut source)
            if TYPE_CHECKING:  #751 (line in Coconut source)
                _coconut_match_set_name_c = _coconut.unmatched  #751 (line in Coconut source)
                c = _coconut.unmatched  #751 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #751 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #751 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #751 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, c))', _coconut_match_args, _coconut_match_kwargs)  #751 (line in Coconut source)
            _coconut_match_temp_197 = _coconut_match_args[0]  #751 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_197, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_197, _coconut.list) or _coconut.isinstance(_coconut_match_temp_197, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_197, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_197) == 2)):  #751 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, c))', _coconut_match_args, _coconut_match_kwargs)  #751 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_197[1]  #751 (line in Coconut source)
            if _coconut_match_kwargs:  #751 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, c))', _coconut_match_args, _coconut_match_kwargs)  #751 (line in Coconut source)
            c = _coconut_match_set_name_c  #751 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_197, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_197, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_197, _coconut.str_like_types)):  #751 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #751 (line in Coconut source)
            return abs(c)  #751 (line in Coconut source)

    v, c = max(x.terms, key=((lambda _coconut_lambda_arg_0: ([(abs(c)) for [_coconut_wildcard, c] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))  #751 (line in Coconut source)
    return (  #752 (line in Coconut source)
        v,  #753 (line in Coconut source)
        c,  #754 (line in Coconut source)
        LinExpr(-x.constant / c, tuple(((w, -d / c) for w, d in x.terms if w != v))))  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solved_for_most)  #749 (line in Coconut source)


def _solved_for(v: T.Any, known: T.Any, x: LinExpr) -> (_coconut.typing.Tuple[float, LinExpr]):  #759 (line in Coconut source)
    """From known = x, what v is, and what it was multiplied by."""  #760 (line in Coconut source)
    c = dict(x.terms)[v]  #761 (line in Coconut source)
    return (  #762 (line in Coconut source)
        c,  #763 (line in Coconut source)
        _add_linear(  #764 (line in Coconut source)
            LinExpr(-x.constant / c, tuple(((w, -d / c) for w, d in x.terms if w != v))),  #765 (line in Coconut source)
            LinExpr(0, ((known, 1 / c),))))  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solved_for)  #759 (line in Coconut source)


def eliminate(deps: Dependencies, v: T.Any) -> (_coconut.typing.Tuple[Dependencies, T.List[Expr]]):  #771 (line in Coconut source)
    """
    eliminate :: Dependencies v n -> v -> (Dependencies v n, [Expr v n])
    -- forgets about a variable. The equations without it are still there, and
    --  the others are in the list
    """  #776 (line in Coconut source)
    if v in deps.linear:  #777 (line in Coconut source)
        return (  #778 (line in Coconut source)
            deps._replace(linear=_without(deps.linear, v)),  #779 (line in Coconut source)
            [Expr(deps.linear[v]) - makeVariable(v),])  #780 (line in Coconut source)
    dependent = next((k for k, x in deps.linear.items() if v in dict(x.terms)), None)  #782 (line in Coconut source)
    if dependent is not None:  #783 (line in Coconut source)
        _, value = _solved_for(v, dependent, deps.linear[dependent])  #784 (line in Coconut source)
        known = frozendict(  #785 (line in Coconut source)
            ((k, _subst_linear(_coconut_frozendict({v: value}), x))  #786 (line in Coconut source)
            for k, x in _without(deps.linear, dependent).items()))  #787 (line in Coconut source)
        return (  #789 (line in Coconut source)
            _re_added(  #790 (line in Coconut source)
                Dependencies(known, (), _coconut_frozendict(), ()),  #791 (line in Coconut source)
                [_subst(_coconut_frozendict({v: value}), e) for e in _others(deps)]),  #792 (line in Coconut source)
            [Expr(value) - makeVariable(v),])  #794 (line in Coconut source)
    split = {theta: _eliminate_sum(theta, xs, v) for theta, xs in deps.sums.items()}  #796 (line in Coconut source)
    rest = _others(deps._replace(sums=_coconut_frozendict()))  #797 (line in Coconut source)
    return (  #798 (line in Coconut source)
        _re_added(  #799 (line in Coconut source)
            Dependencies(  #800 (line in Coconut source)
                deps.linear, (),  #801 (line in Coconut source)
                frozendict(((theta, xs) for theta, (_, xs) in split.items() if xs)), ()),  #803 (line in Coconut source)
            [e for e in rest if not hasVar(v, e)]), [  #806 (line in Coconut source)
            *(e for e in rest if hasVar(v, e)),  #809 (line in Coconut source)
            *(e for es, _ in split.values() for e in es)])  #810 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eliminate)  #771 (line in Coconut source)


def _re_added(deps: Dependencies, es: _coconut.typing.Sequence[Expr]) -> Dependencies:  #815 (line in Coconut source)
    return reduce(lambda so_far, e: _or_same(_add(so_far, e, e), so_far), es, deps)  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_re_added)  #815 (line in Coconut source)


if TYPE_CHECKING:  #819 (line in Coconut source)
    def _or_same(x: Either[DepError, Dependencies], deps: Dependencies) -> Dependencies:  #819 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #819 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #819 (line in Coconut source)
                pass  #819 (line in Coconut source)
            else:  #819 (line in Coconut source)
                _coconut.match_must_be_total(x)  #819 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #821 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #822 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #821 (line in Coconut source)
            _coconut_case_deps_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #821 (line in Coconut source)
            return _coconut_case_deps_0  #821 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #822 (line in Coconut source)
            return deps  #822 (line in Coconut source)


        raise _coconut.NotImplementedError  #819 (line in Coconut source)
else:  #819 (line in Coconut source)
    @_coconut_match_params('1 x, deps', {"x": 'Either[DepError, Dependencies]', "deps": 'Dependencies', "return": 'Dependencies'})  #819 (line in Coconut source)
    def _or_same(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #819 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #819 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #819 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #819 (line in Coconut source)
        if not _coconut_match_check_13:  #821 (line in Coconut source)
            if _coconut_match_args_len == 2:  #821 (line in Coconut source)
                _coconut_match_temp_198 = _coconut_match_args[0]  #821 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_198, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #821 (line in Coconut source)
                    _coconut_match_temp_199 = _coconut_match_fields(_coconut_match_temp_198, Right, 'Right', 1)  # type: _coconut_matched_fields  #821 (line in Coconut source)
                    if _coconut_match_temp_199 is not None:  #821 (line in Coconut source)
                        _coconut_match_set_name_deps = _coconut_match_temp_199[0]  #821 (line in Coconut source)
                        if not _coconut_match_kwargs:  #821 (line in Coconut source)
                            _coconut_match_check_13 = True  #821 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_199 is None:  #821 (line in Coconut source)
                        _coconut_match_check_13 = None  #821 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_198, Right, 'Right', 1, ())  #821 (line in Coconut source)
            if _coconut_match_check_13:  #821 (line in Coconut source)
                deps = _coconut_match_set_name_deps  #821 (line in Coconut source)

                return deps  #821 (line in Coconut source)

        if not _coconut_match_check_13:  #822 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("deps" in _coconut_match_kwargs)):  #822 (line in Coconut source)
                _coconut_match_temp_200 = _coconut_match_args[0]  #822 (line in Coconut source)
                _coconut_match_temp_201 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("deps")  #822 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_200, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #822 (line in Coconut source)
                    _coconut_match_temp_202 = _coconut_match_fields(_coconut_match_temp_200, Left, 'Left', 1)  # type: _coconut_matched_fields  #822 (line in Coconut source)
                    _coconut_match_set_name_deps = _coconut_match_temp_201  #822 (line in Coconut source)
                    if _coconut_match_temp_202 is not None:  #822 (line in Coconut source)
                        if not _coconut_match_kwargs:  #822 (line in Coconut source)
                            _coconut_match_check_13 = True  #822 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_202 is None:  #822 (line in Coconut source)
                        _coconut_match_check_13 = None  #822 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_200, Left, 'Left', 1, ())  #822 (line in Coconut source)
            if _coconut_match_check_13:  #822 (line in Coconut source)
                deps = _coconut_match_set_name_deps  #822 (line in Coconut source)

                return deps  #822 (line in Coconut source)



        if not _coconut_match_check_13:  #819 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_same', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_13 is None and _coconut_match_left_out_0)  #819 (line in Coconut source)




def _eliminate_sum(  #825 (line in Coconut source)
    theta: _Terms,  #826 (line in Coconut source)
    known: T.Mapping[T.Any, Expr],  #827 (line in Coconut source)
    v: T.Any) -> (  #828 (line in Coconut source)
    _coconut.typing.Tuple[T.List[Expr], T.Mapping[T.Any, Expr]]):  #829 (line in Coconut source)
    if v in dict(theta):  #830 (line in Coconut source)
        return ([makeVariable(k) - e for k, e in known.items()], _coconut_frozendict())  #831 (line in Coconut source)
    if v in known:  #832 (line in Coconut source)
        return ([makeVariable(v) - known[v],], _without(known, v))  #833 (line in Coconut source)
    k = next((k for k, e in known.items() if hasVar(v, e)), None)  #834 (line in Coconut source)
    if k is None:  #835 (line in Coconut source)
        return ([], known)  #836 (line in Coconut source)
    c, lin = _solved_for(v, k, known[k].linear)  #837 (line in Coconut source)
    value = Expr(lin) - known[k]._replace(linear=LinExpr(0, ())) * (1 / c)  #838 (line in Coconut source)
    return (  #839 (line in Coconut source)
        [makeVariable(v) - value,],  #840 (line in Coconut source)
        frozendict((  #841 (line in Coconut source)
                (w,  #843 (line in Coconut source)
                reduce(  #844 (line in Coconut source)
                    (_coconut.operator.add), (  #845 (line in Coconut source)
                        d * (value if u == v else makeVariable(u))  #847 (line in Coconut source)
                        for u, d in e.linear.terms),  #848 (line in Coconut source)
                    Expr(LinExpr(e.linear.constant, ()), e.trig)))  #850 (line in Coconut source)
            for w, e in _without(known, k).items())))  #853 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_eliminate_sum)  #825 (line in Coconut source)


def varDefined(v: T.Any, deps: Dependencies) -> bool:  #858 (line in Coconut source)
    """
    varDefined :: v -> Dependencies v n -> Bool
    -- whether it's known at least in terms of others
    """  #862 (line in Coconut source)
    return v in deps.linear  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(varDefined)  #858 (line in Coconut source)


def dependendVars(deps: Dependencies) -> T.List[(_coconut.typing.Tuple[T.Any, LinExpr])]:  #866 (line in Coconut source)
    """
    dependendVars :: Dependencies v n -> [(v, LinExpr v n)]
    -- those that are only known in terms of others
    """  #870 (line in Coconut source)
    return [(v, e) for v, e in deps.linear.items() if e.terms]  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dependendVars)  #866 (line in Coconut source)


def knownVars(deps: Dependencies) -> T.List[(_coconut.typing.Tuple[T.Any, float])]:  #874 (line in Coconut source)
    """
    knownVars :: Dependencies v n -> [(v, n)]
    """  #877 (line in Coconut source)
    return [(v, e.constant) for v, e in deps.linear.items() if not e.terms]  #878 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(knownVars)  #874 (line in Coconut source)


@_coconut_tco  #881 (line in Coconut source)
def getKnown(v: T.Any, deps: Dependencies) -> Either[T.List[T.Any], float]:  #881 (line in Coconut source)
    """
    getKnown :: v -> Dependencies v n -> Either [v] n
    -- a variable's value, or else what it depends on
    """  #885 (line in Coconut source)
    value = deps.linear.get(v, LinExpr(0, ((v, 1),)))  #886 (line in Coconut source)
    if not value.terms:  #889 (line in Coconut source)
        return _coconut_tail_call_of(Right)(value.constant)  #888 (line in Coconut source)
    return _coconut_tail_call_of(Left)([w for w, _ in value.terms if v in deps.linear])  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getKnown)  #881 (line in Coconut source)


@_coconut_tco  #894 (line in Coconut source)
def showVars(x: Either[DepError, Dependencies]) -> IO[Unit]:  #894 (line in Coconut source)
    """
    showVars :: Either (DepError v n) (Dependencies v n) -> IO ()
    """  #897 (line in Coconut source)
    return _coconut_tail_call_of(putStrLn)(show(x.x))  #898 (line in Coconut source)


# the monad:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showVars)  #894 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #904 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #904 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #904 (line in Coconut source)
if TYPE_CHECKING:  #904 (line in Coconut source)
    class _coconut_data_fields_MFSolverT(_coconut.typing.Tuple['StateT[Dependencies, ExceptT[DepError, _coconut_typevar_M_0, T.Any], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #904 (line in Coconut source)
        __match_args__ = ('unMFSolverT',)  #904 (line in Coconut source)
        def __new__(cls,  #904 (line in Coconut source)
            unMFSolverT: 'StateT[Dependencies, ExceptT[DepError, _coconut_typevar_M_0, T.Any], _coconut_typevar_A_0]') -> 'MFSolverT[_coconut.typing.Any, _coconut_typevar_M_0, _coconut_typevar_A_0]':  #905 (line in Coconut source)
            raise _coconut.NotImplementedError()  #904 (line in Coconut source)
        @_coconut.property  #904 (line in Coconut source)
        def unMFSolverT(self) -> 'StateT[Dependencies, ExceptT[DepError, _coconut_typevar_M_0, T.Any], _coconut_typevar_A_0]':  #904 (line in Coconut source)
            raise _coconut.NotImplementedError()  #904 (line in Coconut source)
else:  #904 (line in Coconut source)
    class _coconut_data_fields_MFSolverT(_coconut.NamedTuple("MFSolverT", [("unMFSolverT", 'StateT[Dependencies, ExceptT[DepError, _coconut_typevar_M_0, T.Any], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #904 (line in Coconut source)
        __slots__ = ()  #904 (line in Coconut source)
class MFSolverT(_coconut_data_fields_MFSolverT[_coconut_typevar_V_0, _coconut_typevar_M_0, _coconut_typevar_A_0],  #904 (line in Coconut source)
    MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #906 (line in Coconut source)
    """
    newtype MFSolverT v n m a
    -- with a state of what's known so far, which ends with the first wrong equation
    """  #910 (line in Coconut source)


    #: type MFSolver v n a = MFSolverT v n Identity a
    __slots__ = ()  #904 (line in Coconut source)
    _coconut_is_data = True  #904 (line in Coconut source)
    __match_args__ = ('unMFSolverT',)  #904 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #904 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #904 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #904 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #904 (line in Coconut source)
    def __eq__(self, other):  #904 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #904 (line in Coconut source)
    def __hash__(self):  #904 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #904 (line in Coconut source)
    if not TYPE_CHECKING:  #904 (line in Coconut source)
        unMFSolverT: StateT[Dependencies, ExceptT[DepError, _coconut_typevar_M_0, T.Any], _coconut_typevar_A_0]  #904 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #904 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #904 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #904 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #904 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #904 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #904 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unMFSolverT,) = _coconut.data_field_getters(1)  #904 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #904 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #904 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #904 (line in Coconut source)
        __iter_getitem__ = None  #904 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unMFSolverT',))  #904 (line in Coconut source)

_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #914 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #914 (line in Coconut source)
if TYPE_CHECKING:  #914 (line in Coconut source)
    MFSolver = _coconut.TypeAliasType("MFSolver", 'MFSolverT[_coconut_typevar_V_1, Identity, _coconut_typevar_A_1]', type_params=(_coconut_typevar_V_1, _coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #914 (line in Coconut source)
else:  #914 (line in Coconut source)
    MFSolver = _coconut_type_alias('MFSolver', 'MFSolverT[_coconut_typevar_V_1, Identity, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_V_1, _coconut_typevar_A_1,))  #914 (line in Coconut source)



#: dependencies :: MonadState (Dependencies v n) m => m (Dependencies v n)
dependencies: T.Any = get  #918 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #918 (line in Coconut source)




@_coconut_tco  #925 (line in Coconut source)
def _coconut_op_U3d_U3d_U3d(x: T.Any, y: T.Any) -> T.Any:  #925 (line in Coconut source)
    """
    (===) :: (MonadState (Dependencies v n) m, MonadError (DepError v n) m)
        => Expr v n -> Expr v n -> m ()
    """  #929 (line in Coconut source)
    return _coconut_tail_call_of((bind))(dependencies, (lambda deps: _next(addEquation(deps, _expr(x) - y))))  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U3d_U3d)  #925 (line in Coconut source)


if TYPE_CHECKING:  #933 (line in Coconut source)
    @_coconut_tco  #933 (line in Coconut source)
    def _next(x: Either[DepError, Dependencies]) -> T.Any:  #933 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #933 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #933 (line in Coconut source)
                pass  #933 (line in Coconut source)
            else:  #933 (line in Coconut source)
                _coconut.match_must_be_total(x)  #933 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #935 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #936 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #935 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #935 (line in Coconut source)
            return throwError(e)  #935 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #936 (line in Coconut source)
            deps = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #936 (line in Coconut source)
            return put(deps)  #936 (line in Coconut source)


        raise _coconut.NotImplementedError  #933 (line in Coconut source)
else:  #933 (line in Coconut source)
    @_coconut_tco  #933 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'Either[DepError, Dependencies]', "return": 'T.Any'})  #933 (line in Coconut source)
    def _next(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #933 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #933 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #933 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #933 (line in Coconut source)
        if not _coconut_match_check_14:  #935 (line in Coconut source)
            if _coconut_match_args_len == 1:  #935 (line in Coconut source)
                _coconut_match_temp_203 = _coconut_match_args[0]  #935 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_203, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #935 (line in Coconut source)
                    _coconut_match_temp_204 = _coconut_match_fields(_coconut_match_temp_203, Left, 'Left', 1)  # type: _coconut_matched_fields  #935 (line in Coconut source)
                    if _coconut_match_temp_204 is not None:  #935 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_204[0]  #935 (line in Coconut source)
                        if not _coconut_match_kwargs:  #935 (line in Coconut source)
                            _coconut_match_check_14 = True  #935 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_204 is None:  #935 (line in Coconut source)
                        _coconut_match_check_14 = None  #935 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_203, Left, 'Left', 1, ())  #935 (line in Coconut source)
            if _coconut_match_check_14:  #935 (line in Coconut source)
                e = _coconut_match_set_name_e  #935 (line in Coconut source)

                return _coconut_tail_call_of(throwError)(e)  #935 (line in Coconut source)

        if not _coconut_match_check_14:  #936 (line in Coconut source)
            if _coconut_match_args_len == 1:  #936 (line in Coconut source)
                _coconut_match_temp_205 = _coconut_match_args[0]  #936 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_205, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #936 (line in Coconut source)
                    _coconut_match_temp_206 = _coconut_match_fields(_coconut_match_temp_205, Right, 'Right', 1)  # type: _coconut_matched_fields  #936 (line in Coconut source)
                    if _coconut_match_temp_206 is not None:  #936 (line in Coconut source)
                        _coconut_match_set_name_deps = _coconut_match_temp_206[0]  #936 (line in Coconut source)
                        if not _coconut_match_kwargs:  #936 (line in Coconut source)
                            _coconut_match_check_14 = True  #936 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_206 is None:  #936 (line in Coconut source)
                        _coconut_match_check_14 = None  #936 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_205, Right, 'Right', 1, ())  #936 (line in Coconut source)
            if _coconut_match_check_14:  #936 (line in Coconut source)
                deps = _coconut_match_set_name_deps  #936 (line in Coconut source)

                return _coconut_tail_call_of(put)(deps)  #936 (line in Coconut source)



        if not _coconut_match_check_14:  #933 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_14 is None and _coconut_match_left_out_1)  #933 (line in Coconut source)




@_coconut_tco  #939 (line in Coconut source)
def _coconut_op_U3d_U26_U3d(x: (_coconut.typing.Tuple[T.Any, T.Any]), y: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #939 (line in Coconut source)
    """
    (=&=) :: (Expr v n, Expr v n) -> (Expr v n, Expr v n) -> m ()
    -- for points, where one of both equations can be redundant
    """  #943 (line in Coconut source)
    return _coconut_tail_call_of(_both)((_coconut_op_U3d_U3d_U3d)(x[0], y[0]), (_coconut_op_U3d_U3d_U3d)(x[1], y[1]))  #944 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3d_U26_U3d)  #939 (line in Coconut source)


@do  #947 (line in Coconut source)
@_coconut_lazy_annotated  #948 (line in Coconut source)
async def _both(first: T.Any, second: T.Any) -> T.Any:  #948 (line in Coconut source)
    redundant = await catchError(  #949 (line in Coconut source)
        (bind)(first, (lambda _: pure(False))),  #950 (line in Coconut source)
        lambda e: pure(True) if (_coconut.isinstance)(e, RedundantEq) else throwError(e))  #951 (line in Coconut source)
    return second if redundant else ignore(second)  #953 (line in Coconut source)



@_coconut_tco  #956 (line in Coconut source)
def ignore(m: T.Any) -> T.Any:  #956 (line in Coconut source)
    """
    ignore :: MonadError (DepError v n) m => m () -> m ()
    -- goes on if an equation is redundant
    """  #960 (line in Coconut source)
    return _coconut_tail_call_of(catchError)(m, lambda e: pure(()) if (_coconut.isinstance)(e, RedundantEq) else throwError(e))  #961 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignore)  #956 (line in Coconut source)


@do  #964 (line in Coconut source)
@_coconut_lazy_annotated  #965 (line in Coconut source)
async def getValue(v: T.Any) -> T.Any:  #965 (line in Coconut source)
    """
    getValue :: v -> m n
    """  #968 (line in Coconut source)
    known = await getKnownM(v)  #969 (line in Coconut source)
    return pure(known.x) if (isinstance)(known, Right) else throwError(UndefinedVar(v))  #970 (line in Coconut source)



@_coconut_tco  #973 (line in Coconut source)
def varDefinedM(v: T.Any) -> T.Any:  #973 (line in Coconut source)
    """
    varDefinedM :: v -> m Bool
    """  #976 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(varDefined, v))  #977 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(varDefinedM)  #973 (line in Coconut source)


@_coconut_tco  #980 (line in Coconut source)
def getKnownM(v: T.Any) -> T.Any:  #980 (line in Coconut source)
    """
    getKnownM :: v -> m (Either [v] n)
    """  #983 (line in Coconut source)
    return _coconut_tail_call_of(gets)(_coconut_partial(getKnown, v))  #984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getKnownM)  #980 (line in Coconut source)


@do  #987 (line in Coconut source)
@_coconut_lazy_annotated  #988 (line in Coconut source)
async def eliminateM(v: T.Any) -> T.Any:  #988 (line in Coconut source)
    """
    eliminateM :: v -> m [Expr v n]
    """  #991 (line in Coconut source)
    deps = await dependencies  #992 (line in Coconut source)
    rest, gone = eliminate(deps, v)  #993 (line in Coconut source)
    await put(rest)  #994 (line in Coconut source)
    return pure(gone)  #995 (line in Coconut source)



@_coconut_tco  #998 (line in Coconut source)
def runSolverT(m: T.Any, deps: Dependencies) -> T.Any:  #998 (line in Coconut source)
    """
    runSolverT :: MFSolverT v n m a -> Dependencies v n -> m (Either (DepError v n) (a, Dependencies v n))
    """  #1001 (line in Coconut source)
    return _coconut_tail_call_of(runExceptT)(runStateT(MFSolverT.resolve(m).unwrap(), deps))  #1002 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSolverT)  #998 (line in Coconut source)


@_coconut_tco  #1005 (line in Coconut source)
def evalSolverT(m: T.Any, deps: Dependencies) -> T.Any:  #1005 (line in Coconut source)
    """
    evalSolverT :: MFSolverT v n m a -> Dependencies v n -> m (Either (DepError v n) a)
    """  #1008 (line in Coconut source)
    return _coconut_tail_call_of(runSolverT(m, deps).__fmap__)(_coconut.operator.methodcaller("__fmap__", _coconut.operator.itemgetter((0))))  #1009 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalSolverT)  #1005 (line in Coconut source)


@_coconut_tco  #1012 (line in Coconut source)
def execSolverT(m: T.Any, deps: Dependencies) -> T.Any:  #1012 (line in Coconut source)
    """
    execSolverT :: MFSolverT v n m a -> Dependencies v n -> m (Either (DepError v n) (Dependencies v n))
    """  #1015 (line in Coconut source)
    return _coconut_tail_call_of(runSolverT(m, deps).__fmap__)(_coconut.operator.methodcaller("__fmap__", _coconut.operator.itemgetter((1))))  #1016 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execSolverT)  #1012 (line in Coconut source)


@_coconut_tco  #1019 (line in Coconut source)
def unsafeSolveT(deps: Dependencies, m: T.Any) -> T.Any:  #1019 (line in Coconut source)
    """
    unsafeSolveT :: Dependencies v n -> MFSolverT v n m a -> m a
    -- with an exception for a wrong equation
    """  #1023 (line in Coconut source)
    return _coconut_tail_call_of(evalSolverT(m, deps).__fmap__)(_or_raise)  #1024 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSolveT)  #1019 (line in Coconut source)


if TYPE_CHECKING:  #1027 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #1027 (line in Coconut source)
    @_coconut_tco  #1027 (line in Coconut source)
    def _or_raise(x: Either[DepError, _coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #1027 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #1027 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(x, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #1027 (line in Coconut source)
                pass  #1027 (line in Coconut source)
            else:  #1027 (line in Coconut source)
                _coconut.match_must_be_total(x)  #1027 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #1029 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #1030 (line in Coconut source)
        if _coconut.isinstance(x, Right):  #1029 (line in Coconut source)
            _coconut_case_x_15 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(x))[0]  #1029 (line in Coconut source)
            return _coconut_case_x_15  #1029 (line in Coconut source)
        if _coconut.isinstance(x, Left):  #1030 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(Left)(x))[0]  #1030 (line in Coconut source)
            return error(show(e))  #1030 (line in Coconut source)


        raise _coconut.NotImplementedError  #1027 (line in Coconut source)
else:  #1027 (line in Coconut source)
    @_coconut_tco  #1027 (line in Coconut source)
    @_coconut_match_params('1 x')  #1027 (line in Coconut source)
    def _or_raise(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1027 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #1027 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1027 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1027 (line in Coconut source)
        if not _coconut_match_check_15:  #1029 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1029 (line in Coconut source)
                _coconut_match_temp_207 = _coconut_match_args[0]  #1029 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_207, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #1029 (line in Coconut source)
                    _coconut_match_temp_208 = _coconut_match_fields(_coconut_match_temp_207, Right, 'Right', 1)  # type: _coconut_matched_fields  #1029 (line in Coconut source)
                    if _coconut_match_temp_208 is not None:  #1029 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_208[0]  #1029 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1029 (line in Coconut source)
                            _coconut_match_check_15 = True  #1029 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_208 is None:  #1029 (line in Coconut source)
                        _coconut_match_check_15 = None  #1029 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_207, Right, 'Right', 1, ())  #1029 (line in Coconut source)
            if _coconut_match_check_15:  #1029 (line in Coconut source)
                x = _coconut_match_set_name_x  #1029 (line in Coconut source)

                return x  #1029 (line in Coconut source)

        if not _coconut_match_check_15:  #1030 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1030 (line in Coconut source)
                _coconut_match_temp_209 = _coconut_match_args[0]  #1030 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_209, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #1030 (line in Coconut source)
                    _coconut_match_temp_210 = _coconut_match_fields(_coconut_match_temp_209, Left, 'Left', 1)  # type: _coconut_matched_fields  #1030 (line in Coconut source)
                    if _coconut_match_temp_210 is not None:  #1030 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_210[0]  #1030 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1030 (line in Coconut source)
                            _coconut_match_check_15 = True  #1030 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_210 is None:  #1030 (line in Coconut source)
                        _coconut_match_check_15 = None  #1030 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_209, Left, 'Left', 1, ())  #1030 (line in Coconut source)
            if _coconut_match_check_15:  #1030 (line in Coconut source)
                e = _coconut_match_set_name_e  #1030 (line in Coconut source)

                return _coconut_tail_call_of(error)(show(e))  #1030 (line in Coconut source)



        if not _coconut_match_check_15:  #1027 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_raise[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_15 is None and _coconut_match_left_out_2)  #1027 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #1033 (line in Coconut source)

def runSolver(  #1033 (line in Coconut source)
    m: MFSolver[T.Any, _coconut_typevar_A_3],  #1034 (line in Coconut source)
    deps: Dependencies  #1035 (line in Coconut source)
    ) -> Either[DepError, (_coconut.typing.Tuple[_coconut_typevar_A_3, Dependencies])]:  #1036 (line in Coconut source)
    """
    runSolver :: MFSolver v n a -> Dependencies v n -> Either (DepError v n) (a, Dependencies v n)
    """  #1039 (line in Coconut source)
    return ((asActionOf)(runSolverT(m, deps), Identity(None))).runIdentity  #1040 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runSolver)  #1033 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #1043 (line in Coconut source)

@_coconut_tco  #1046 (line in Coconut source)
def evalSolver(m: MFSolver[T.Any, _coconut_typevar_A_4], deps: Dependencies) -> Either[DepError, _coconut_typevar_A_4]:  #1043 (line in Coconut source)
    """
    evalSolver :: MFSolver v n a -> Dependencies v n -> Either (DepError v n) a
    """  #1046 (line in Coconut source)
    return _coconut_tail_call_of(runSolver(m, deps).__fmap__)(_coconut.operator.itemgetter((0)))  #1047 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalSolver)  #1043 (line in Coconut source)


@_coconut_tco  #1050 (line in Coconut source)
def execSolver(m: T.Any, deps: Dependencies) -> Either[DepError, Dependencies]:  #1050 (line in Coconut source)
    """
    execSolver :: MFSolver v n a -> Dependencies v n -> Either (DepError v n) (Dependencies v n)
    """  #1053 (line in Coconut source)
    return _coconut_tail_call_of(runSolver(m, deps).__fmap__)(_coconut.operator.itemgetter((1)))  #1054 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(execSolver)  #1050 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #1057 (line in Coconut source)

@_coconut_tco  #1060 (line in Coconut source)
def unsafeSolve(deps: Dependencies, m: MFSolver[T.Any, _coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #1057 (line in Coconut source)
    """
    unsafeSolve :: Dependencies v n -> MFSolver v n a -> a
    """  #1060 (line in Coconut source)
    return _coconut_tail_call_of(_or_raise)(evalSolver(m, deps))  #1061 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeSolve)  #1057 (line in Coconut source)


__all__ = [  #1064 (line in Coconut source)
    "Abs",  #1065 (line in Coconut source)
    "Acos",  #1066 (line in Coconut source)
    "Acosh",  #1067 (line in Coconut source)
    "Add",  #1068 (line in Coconut source)
    "addEquation",  #1069 (line in Coconut source)
    "Asin",  #1070 (line in Coconut source)
    "Asinh",  #1071 (line in Coconut source)
    "Atan",  #1072 (line in Coconut source)
    "Atanh",  #1073 (line in Coconut source)
    "BinaryOp",  #1074 (line in Coconut source)
    "Const",  #1075 (line in Coconut source)
    "Cos",  #1076 (line in Coconut source)
    "Cosh",  #1077 (line in Coconut source)
    "dependencies",  #1078 (line in Coconut source)
    "Dependencies",  #1079 (line in Coconut source)
    "dependendVars",  #1080 (line in Coconut source)
    "DepError",  #1081 (line in Coconut source)
    "eliminate",  #1082 (line in Coconut source)
    "eliminateM",  #1083 (line in Coconut source)
    "evalExpr",  #1084 (line in Coconut source)
    "evalSimple",  #1085 (line in Coconut source)
    "evalSolver",  #1086 (line in Coconut source)
    "evalSolverT",  #1087 (line in Coconut source)
    "execSolver",  #1088 (line in Coconut source)
    "execSolverT",  #1089 (line in Coconut source)
    "Exp",  #1090 (line in Coconut source)
    "Expr",  #1091 (line in Coconut source)
    "fromSimple",  #1092 (line in Coconut source)
    "getKnown",  #1093 (line in Coconut source)
    "getKnownM",  #1094 (line in Coconut source)
    "getValue",  #1095 (line in Coconut source)
    "hasVar",  #1096 (line in Coconut source)
    "ignore",  #1097 (line in Coconut source)
    "InconsistentEq",  #1098 (line in Coconut source)
    "knownVars",  #1099 (line in Coconut source)
    "LinExpr",  #1100 (line in Coconut source)
    "Log",  #1101 (line in Coconut source)
    "makeConstant",  #1102 (line in Coconut source)
    "makeVariable",  #1103 (line in Coconut source)
    "mapExpr",  #1104 (line in Coconut source)
    "mapSimple",  #1105 (line in Coconut source)
    "MFSolver",  #1106 (line in Coconut source)
    "MFSolverT",  #1107 (line in Coconut source)
    "Mul",  #1108 (line in Coconut source)
    "MulExp",  #1109 (line in Coconut source)
    "noDeps",  #1110 (line in Coconut source)
    "nonlinearEqs",  #1111 (line in Coconut source)
    "NonLinExpr",  #1112 (line in Coconut source)
    "Recip",  #1113 (line in Coconut source)
    "RedundantEq",  #1114 (line in Coconut source)
    "runSolver",  #1115 (line in Coconut source)
    "runSolverT",  #1116 (line in Coconut source)
    "SEBin",  #1117 (line in Coconut source)
    "SEUn",  #1118 (line in Coconut source)
    "showVars",  #1119 (line in Coconut source)
    "Signum",  #1120 (line in Coconut source)
    "SimpleExpr",  #1121 (line in Coconut source)
    "SimpleVar",  #1122 (line in Coconut source)
    "Sin",  #1123 (line in Coconut source)
    "SinExp",  #1124 (line in Coconut source)
    "Sinh",  #1125 (line in Coconut source)
    "Tan",  #1126 (line in Coconut source)
    "Tanh",  #1127 (line in Coconut source)
    "toSimple",  #1128 (line in Coconut source)
    "UnaryApp",  #1129 (line in Coconut source)
    "UnaryOp",  #1130 (line in Coconut source)
    "UndefinedVar",  #1131 (line in Coconut source)
    "UnknownVar",  #1132 (line in Coconut source)
    "unsafeSolve",  #1133 (line in Coconut source)
    "unsafeSolveT",  #1134 (line in Coconut source)
    "Var",  #1135 (line in Coconut source)
    "varDefined",  #1136 (line in Coconut source)
    "varDefinedM", "_coconut_op_U3d_U3d_U3d", "_coconut_op_U3d_U26_U3d"]  #1137 (line in Coconut source)
