#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8301dc61

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Haskell/Exts/Fixity.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Haskell.Exts.Fixity: how tightly operators bind. The parser reads all
operators as if they associated to the left, and applyFixities puts them right.

    applyFixities(preludeFixities, exp)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import fail  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.deriving import Ord  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import SrcSpanInfo  #13 (line in Coconut source)
from prelude.Language.Haskell.Exts.SrcLoc import _coconut_op_U3c_U2b_U2b_U3e  #13 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import AnnPragma  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Assoc  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import AssocLeft  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import AssocNone  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import AssocRight  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import BDecls  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Cons  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import ClassDecl  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import ClsDecl  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Decl  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import FunBind  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Ident  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import InfixApp  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import InfixDecl  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import InfixMatch  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import InstDecl  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Let  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Match  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Module  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import ModuleName  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import NegApp  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import PInfixApp  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import PatBind  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import PatSyn  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import QName  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Qual  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Special  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import SpliceDecl  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Symbol  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Type  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import UnQual  #14 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import XmlHybrid  #14 (line in Coconut source)


@deriving(Ord)  #23 (line in Coconut source)
class Fixity(_coconut.NamedTuple("Fixity", [("assoc", 'Assoc[Unit]'), ("precedence", 'int'), ("name", 'QName[Unit]')])):  #24 (line in Coconut source)
    """
    data Fixity = Fixity (Assoc ()) Int (QName ())
    """  #27 (line in Coconut source)


    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('assoc', 'precedence', 'name')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        assoc: Assoc[Unit]  #24 (line in Coconut source)
        precedence: int  #24 (line in Coconut source)
        name: QName[Unit]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (assoc, precedence, name,) = _coconut.data_field_getters(3)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('assoc', 'precedence', 'name'))  #24 (line in Coconut source)

def _fixities(assoc: Assoc[Unit], precedence: int, names: _coconut.typing.Sequence[str]) -> T.List[Fixity]:  #30 (line in Coconut source)
    return [Fixity(assoc, precedence, UnQual((), _operator(name))) for name in names]  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixities)  #30 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def _operator(name: str) -> T.Any:  #34 (line in Coconut source)
    if name.startswith("`"):  #35 (line in Coconut source)
        return _coconut_tail_call_of(Ident)((), name[1:-1])  #35 (line in Coconut source)
    return _coconut_tail_call_of(Symbol)((), name)  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operator)  #34 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def infixr_(precedence: int, names: _coconut.typing.Sequence[str]) -> T.List[Fixity]:  #38 (line in Coconut source)
    """
    infixr_ :: Int -> [String] -> [Fixity]
    -- of operators, or functions with backquotes around them
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(_fixities)(AssocRight(()), precedence, names)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infixr_)  #38 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def infixl_(precedence: int, names: _coconut.typing.Sequence[str]) -> T.List[Fixity]:  #46 (line in Coconut source)
    """
    infixl_ :: Int -> [String] -> [Fixity]
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(_fixities)(AssocLeft(()), precedence, names)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infixl_)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def infix_(precedence: int, names: _coconut.typing.Sequence[str]) -> T.List[Fixity]:  #53 (line in Coconut source)
    """
    infix_ :: Int -> [String] -> [Fixity]
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(_fixities)(AssocNone(()), precedence, names)  #57 (line in Coconut source)


#: preludeFixities :: [Fixity]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(infix_)  #53 (line in Coconut source)


preludeFixities: T.List[Fixity] = [  #61 (line in Coconut source)
    *infixr_(9, [".",]),  #62 (line in Coconut source)
    *infixl_(9, ["!!",]),  #63 (line in Coconut source)
    *infixr_(8, ["^", "^^", "**"]),  #64 (line in Coconut source)
    *infixl_(7, ["*", "/", "`quot`", "`rem`", "`div`", "`mod`"]),  #65 (line in Coconut source)
    *infixl_(6, ["+", "-"]),  #66 (line in Coconut source)
    *infixr_(5, [":", "++"]),  #67 (line in Coconut source)
    *infix_(4, ["==", "/=", "<", "<=", ">=", ">", "`elem`", "`notElem`"]),  #68 (line in Coconut source)
    *infixl_(4, ["<$>", "<$", "<*>", "<*", "*>"]),  #69 (line in Coconut source)
    *infixr_(3, ["&&",]),  #70 (line in Coconut source)
    *infixr_(2, ["||",]),  #71 (line in Coconut source)
    *infixl_(1, [">>", ">>="]),  #72 (line in Coconut source)
    *infixr_(1, ["=<<",]),  #73 (line in Coconut source)
    *infixr_(0, ["$", "$!", "`seq`"])]  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


#: baseFixities :: [Fixity]
#: -- and those of the rest of base
baseFixities: T.List[Fixity] = [  #80 (line in Coconut source)
    *preludeFixities,  #81 (line in Coconut source)
    *infixl_(9, ["!", "//", "!:"]),  #82 (line in Coconut source)
    *infixr_(9, ["`Compose`",]),  #83 (line in Coconut source)
    *infixl_(8, [  #84 (line in Coconut source)
        "`shift`", "`rotate`", "`shiftL`", "`shiftR`", "`rotateL`", "`rotateR`"]),  #85 (line in Coconut source)
    *infixl_(7, [".&.", "%"]),  #87 (line in Coconut source)
    *infixr_(6, ["<>",]),  #88 (line in Coconut source)
    *infixl_(6, ["`xor`",]),  #89 (line in Coconut source)
    *infix_(6, [":+",]),  #90 (line in Coconut source)
    *infixl_(5, [".|.",]),  #91 (line in Coconut source)
    *infixr_(5, ["+:+", "<++", "<+>", "<|"]),  #92 (line in Coconut source)
    *infix_(5, ["\\\\",]),  #93 (line in Coconut source)
    *infixl_(4, ["<**>", "$>", "<$", "<$!>"]),  #94 (line in Coconut source)
    *infix_(4, ["`elemP`", "`notElemP`", ":~:", ":~~:"]),  #95 (line in Coconut source)
    *infixl_(3, ["<|>",]),  #96 (line in Coconut source)
    *infixr_(3, ["&&&", "***"]),  #97 (line in Coconut source)
    *infixr_(2, ["+++", "|||"]),  #98 (line in Coconut source)
    *infixr_(1, ["<=<", ">=>", ">>>", "<<<", "^<<", "<<^", "^>>", ">>^"]),  #99 (line in Coconut source)
    *infixl_(1, ["&",]),  #100 (line in Coconut source)
    *infixl_(0, ["`on`",]),  #101 (line in Coconut source)
    *infixr_(0, ["`par`", "`pseq`"])]  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)


class Ambiguous(Exception):  #106 (line in Coconut source)
    """Operators that can't be next to each other without parentheses."""  #107 (line in Coconut source)


#: What's known about operators: whether they associate to the left (-1), not at
#:  all (0), or to the right (1), and how tightly they bind.
if TYPE_CHECKING:  #112 (line in Coconut source)
    _Table = _coconut.TypeAliasType("_Table", 'T.Mapping[T.Any, (_coconut.typing.Tuple[int, int])]')  # type: _coconut.typing.TypeAlias  #112 (line in Coconut source)
else:  #112 (line in Coconut source)
    _Table = _coconut_type_alias('_Table', 'T.Mapping[T.Any, (_coconut.typing.Tuple[int, int])]', _coconut.globals())  #112 (line in Coconut source)



@_coconut_tco  #115 (line in Coconut source)
def applyFixities(fixities: _coconut.typing.Sequence[Fixity], node: T.Any) -> T.Any:  #115 (line in Coconut source)
    """
    class AppFixity ast where
        applyFixities :: MonadFail m => [Fixity] -> ast SrcSpanInfo -> m (ast SrcSpanInfo)
    -- the same expression, pattern, declaration, or module, with its operators
    --  where these fixities and the ones declared in it put them. It fails for
    --  an expression like a == b == c
    """  #122 (line in Coconut source)
    _coconut_where_found_0 = safe_call(fixed, fixities, node)  #127 (line in Coconut source)


    if _coconut_where_found_0.error is None:  #123 (line in Coconut source)
        return _coconut_tail_call_of(pure)(_coconut_where_found_0.result)  #123 (line in Coconut source)
    if (_coconut.isinstance)(_coconut_where_found_0.error, Ambiguous):  #124 (line in Coconut source)
        return _coconut_tail_call_of(fail)("Ambiguous infix expression")  #124 (line in Coconut source)
    return _coconut_tail_call_of(error)(str(_coconut_where_found_0.error))  #125 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyFixities)  #115 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #130 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def fixed(fixities: _coconut.typing.Sequence[Fixity], node: _coconut_typevar_N_0) -> _coconut_typevar_N_0:  #130 (line in Coconut source)
    """The same, which raises Ambiguous instead of failing in a monad."""  #131 (line in Coconut source)
    return _coconut_tail_call_of(_fixed)(_with({}, fixities), node)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixed)  #130 (line in Coconut source)


def _with(table: _Table, fixities: _coconut.typing.Sequence[Fixity]) -> _Table:  #135 (line in Coconut source)
    """Earlier fixities go first."""  #136 (line in Coconut source)
    return {  #137 (line in Coconut source)
        **{_key(name): (_SIDES[type(assoc)], p) for assoc, p, name in fixities[::-1]},  #138 (line in Coconut source)
        **table}  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #135 (line in Coconut source)


_SIDES: T.Mapping[type, int] = {AssocLeft: -1, AssocNone: 0, AssocRight: 1}  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)


if TYPE_CHECKING:  #146 (line in Coconut source)
    def _key(name: QName[T.Any]) -> (_coconut.typing.Tuple[_coconut.typing.Optional[str], type, str]):  #146 (line in Coconut source)
        """What a name is in the table: its module, if it has one, and itself."""  #146 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #146 (line in Coconut source)
            if _coconut.isinstance(name, _coconut.unhandled_data_type(UnQual, 2)[0] or UnQual) or _coconut.isinstance(name, _coconut.unhandled_data_type(Qual, 3)[0] or Qual) or _coconut.isinstance(name, _coconut.unhandled_data_type(Special, 2)[0] or Special):  #146 (line in Coconut source)
                pass  #146 (line in Coconut source)
            else:  #146 (line in Coconut source)
                _coconut.match_must_be_total(name)  #146 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, UnQual, 'UnQual', 2)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Qual, 'Qual', 3)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Special, 'Special', 2)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Cons, 'Cons', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Special, 'Special', 2)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        if _coconut.isinstance(name, UnQual):  #149 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(UnQual)(name))[1]  #149 (line in Coconut source)
            return (None, type(_coconut_case_name_0), _coconut_case_name_0.text)  #149 (line in Coconut source)
        if _coconut.isinstance(name, Qual):  #150 (line in Coconut source)
            module = _coconut.data_fields_tuple(_coconut.fields_of(Qual)(name))[1]  #150 (line in Coconut source)
            _coconut_case_name_1 = _coconut.data_fields_tuple(_coconut.fields_of(Qual)(name))[2]  #150 (line in Coconut source)
            return (module.name, type(_coconut_case_name_1), _coconut_case_name_1.text)  #150 (line in Coconut source)
        if _coconut.isinstance(name, Special) and _coconut.bool():  #151 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Special)(name))[1]  #151 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Cons)  #151 (line in Coconut source)
            return (None, Symbol, ":")  #151 (line in Coconut source)
        if _coconut.isinstance(name, Special):  #152 (line in Coconut source)
            con = _coconut_sentinel  #152 (line in Coconut source)
            return (None, type(con), "")  #152 (line in Coconut source)


        raise _coconut.NotImplementedError  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    @_coconut_match_params('1 name', {"name": 'QName[T.Any]', "return": '(_coconut.typing.Tuple[_coconut.typing.Optional[str], type, str])'})  #146 (line in Coconut source)
    def _key(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
        """What a name is in the table: its module, if it has one, and itself."""  #146 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #146 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
        if not TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #146 (line in Coconut source)
        if not _coconut_match_check_0:  #149 (line in Coconut source)
            if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #149 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, UnQual if TYPE_CHECKING or _coconut_type(UnQual) is _coconut_type else _coconut_checkable(UnQual)):  #149 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, UnQual, 'UnQual', 2)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #149 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_2[1]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_0 = True  #149 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #149 (line in Coconut source)
                        _coconut_match_check_0 = None  #149 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, UnQual, 'UnQual', 2, ())  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                name = _coconut_match_set_name_name  #149 (line in Coconut source)

                return (None, type(name), name.text)  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #150 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Qual if TYPE_CHECKING or _coconut_type(Qual) is _coconut_type else _coconut_checkable(Qual)):  #150 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Qual, 'Qual', 3)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #150 (line in Coconut source)
                        _coconut_match_set_name_module = _coconut_match_temp_4[1]  #150 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_4[2]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #150 (line in Coconut source)
                        _coconut_match_check_0 = None  #150 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Qual, 'Qual', 3, ())  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                module = _coconut_match_set_name_module  #150 (line in Coconut source)
                name = _coconut_match_set_name_name  #150 (line in Coconut source)

                return (module.name, type(name), name.text)  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            if not TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Special if TYPE_CHECKING or _coconut_type(Special) is _coconut_type else _coconut_checkable(Special))) if _coconut_match_args_len == 1 else False  #151 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #151 (line in Coconut source)
                if _coconut_match_args_len == 1:  #151 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #151 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, Special if TYPE_CHECKING or _coconut_type(Special) is _coconut_type else _coconut_checkable(Special))):  #151 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_5, Special, 'Special', 2)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #151 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_0[1]  #151 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Cons if TYPE_CHECKING or _coconut_type(Cons) is _coconut_type else _coconut_checkable(Cons)):  #151 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Cons, 'Cons', 1)  # type: _coconut_matched_fields  #151 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #151 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #151 (line in Coconut source)
                                        _coconut_match_check_0 = True  #151 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #151 (line in Coconut source)
                                    _coconut_match_check_0 = None  #151 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_6, Cons, 'Cons', 1, ())  #151 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #151 (line in Coconut source)
                            _coconut_match_check_0 = None  #151 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, Special, 'Special', 2, ())  #151 (line in Coconut source)
                if _coconut_match_check_0:  #151 (line in Coconut source)

                    return (None, Symbol, ":")  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #152 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #152 (line in Coconut source)
                if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #152 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Special if TYPE_CHECKING or _coconut_type(Special) is _coconut_type else _coconut_checkable(Special))):  #152 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Special, 'Special', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_8 else _coconut_match_temp_8  # type: _coconut_matched_fields  #152 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #152 (line in Coconut source)
                            _coconut_match_set_name_con = _coconut_match_temp_9[1]  #152 (line in Coconut source)
                            if not _coconut_match_kwargs:  #152 (line in Coconut source)
                                _coconut_match_check_0 = True  #152 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #152 (line in Coconut source)
                            _coconut_match_check_0 = None  #152 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, Special, 'Special', 2, ())  #152 (line in Coconut source)
                if _coconut_match_check_0:  #152 (line in Coconut source)
                    con = _coconut_match_set_name_con  #152 (line in Coconut source)

                    return (None, type(con), "")  #152 (line in Coconut source)



        if not _coconut_match_check_0:  #146 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _key', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #146 (line in Coconut source)




@_coconut_tco  #155 (line in Coconut source)
def _fixity_of(table: _Table, name: QName[T.Any]) -> (_coconut.typing.Tuple[int, int]):  #155 (line in Coconut source)
    return _coconut_tail_call_of(table.get)(_key(name), (-1, 9))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fixity_of)  #155 (line in Coconut source)


def _declared(module: Maybe[ModuleName[T.Any]], decls: _coconut.typing.Iterable[T.Any]) -> T.List[Fixity]:  #159 (line in Coconut source)
    """
    getFixities
    """  #162 (line in Coconut source)
    return [f for d in decls for f in _declares(module, d)]  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_declared)  #159 (line in Coconut source)


if TYPE_CHECKING:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def _declares(module: Maybe[ModuleName[T.Any]], decl: T.Any) -> T.List[Fixity]:  #166 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, InfixDecl, 'InfixDecl', 4)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, ClassDecl, 'ClassDecl', 5)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut.isinstance(decl, InfixDecl):  #168 (line in Coconut source)
            assoc = _coconut.data_fields_tuple(_coconut.fields_of(InfixDecl)(decl))[1]  #168 (line in Coconut source)
            p = _coconut.data_fields_tuple(_coconut.fields_of(InfixDecl)(decl))[2]  #168 (line in Coconut source)
            ops = _coconut.data_fields_tuple(_coconut.fields_of(InfixDecl)(decl))[3]  #168 (line in Coconut source)
            return [Fixity(_scrub(assoc), p.x if (isinstance)(p, Just) else 9, name)  #169 (line in Coconut source)
                for op in ops  #170 (line in Coconut source)
                for name in [*(  #171 (line in Coconut source)
                        [Qual((), _scrub(module.x), _scrub(op.name)),] if  #173 (line in Coconut source)
                        (isinstance)(module, Just)  #174 (line in Coconut source)
                        else []),  #175 (line in Coconut source)
                    UnQual((), _scrub(op.name))]]  #177 (line in Coconut source)
        if _coconut.isinstance(decl  #181 (line in Coconut source)
            , ClassDecl) and _coconut.bool():  #180 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(ClassDecl)(  #180 (line in Coconut source)
                decl))[4]  #181 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #180 (line in Coconut source)
            decls = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #180 (line in Coconut source)
            return _declared(  #180 (line in Coconut source)
                module, [d.decl for d in decls if (isinstance)(d, ClsDecl)])  #181 (line in Coconut source)
        return []  #183 (line in Coconut source)


else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_match_params('2 module, decl', {"module": 'Maybe[ModuleName[T.Any]]', "decl": 'T.Any', "return": 'T.List[Fixity]'})  #166 (line in Coconut source)
    def _declares(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #166 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        if not _coconut_match_check_1:  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("module" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_module = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, InfixDecl if TYPE_CHECKING or _coconut_type(InfixDecl) is _coconut_type else _coconut_checkable(InfixDecl)):  #168 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, InfixDecl, 'InfixDecl', 4)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #168 (line in Coconut source)
                        _coconut_match_set_name_assoc = _coconut_match_temp_11[1]  #168 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_11[2]  #168 (line in Coconut source)
                        _coconut_match_set_name_ops = _coconut_match_temp_11[3]  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_1 = True  #168 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #168 (line in Coconut source)
                        _coconut_match_check_1 = None  #168 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, InfixDecl, 'InfixDecl', 4, ())  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                module = _coconut_match_set_name_module  #168 (line in Coconut source)
                assoc = _coconut_match_set_name_assoc  #168 (line in Coconut source)
                p = _coconut_match_set_name_p  #168 (line in Coconut source)
                ops = _coconut_match_set_name_ops  #168 (line in Coconut source)

                return [Fixity(_scrub(assoc), p.x if (isinstance)(p, Just) else 9, name)  #169 (line in Coconut source)
                    for op in ops  #170 (line in Coconut source)
                    for name in [*(  #171 (line in Coconut source)
                            [Qual((), _scrub(module.x), _scrub(op.name)),] if  #173 (line in Coconut source)
                            (isinstance)(module, Just)  #174 (line in Coconut source)
                            else []),  #175 (line in Coconut source)
                        UnQual((), _scrub(op.name))]]  #177 (line in Coconut source)

        if not _coconut_match_check_1:  #180 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("module" not in _coconut_match_kwargs):  #180 (line in Coconut source)
                _coconut_match_set_name_module = _coconut_match_args[0]  #180 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, ClassDecl if TYPE_CHECKING or _coconut_type(ClassDecl) is _coconut_type else _coconut_checkable(ClassDecl)):  #180 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, ClassDecl, 'ClassDecl', 5)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #180 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13[4]  #180 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #180 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #180 (line in Coconut source)
                                _coconut_match_set_name_decls = _coconut_match_temp_15[0]  #180 (line in Coconut source)
                                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                    _coconut_match_check_1 = True  #180 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #180 (line in Coconut source)
                                _coconut_match_check_1 = None  #180 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_14, Just, 'Just', 1, ())  #180 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #180 (line in Coconut source)
                        _coconut_match_check_1 = None  #180 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, ClassDecl, 'ClassDecl', 5, ())  #180 (line in Coconut source)
            if _coconut_match_check_1:  #180 (line in Coconut source)
                module = _coconut_match_set_name_module  #180 (line in Coconut source)
                decls = _coconut_match_set_name_decls  #180 (line in Coconut source)

                return _coconut_tail_call_of(_declared)(  #180 (line in Coconut source)
                    module, [d.decl for d in decls if (isinstance)(d, ClsDecl)])  #181 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            if _coconut_match_args_len == 2:  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)

                return []  #183 (line in Coconut source)



        if not _coconut_match_check_1:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _declares', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #166 (line in Coconut source)




def _scrub(node: T.Any) -> T.Any:  #186 (line in Coconut source)
    return (fmap)(const(()), node)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scrub)  #186 (line in Coconut source)


if TYPE_CHECKING:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def _bound_by(binds: T.Any) -> T.List[Fixity]:  #189 (line in Coconut source)
        """What the declarations of a let or a where say about operators."""  #189 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, BDecls, 'BDecls', 2)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        if _coconut.isinstance(binds, Just):  #192 (line in Coconut source)
            _coconut_case_binds_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(binds))[0]  #192 (line in Coconut source)
            return _bound_by(_coconut_case_binds_0)  #192 (line in Coconut source)
        if _coconut.isinstance(binds, BDecls):  #193 (line in Coconut source)
            decls = _coconut.data_fields_tuple(_coconut.fields_of(BDecls)(binds))[1]  #193 (line in Coconut source)
            return _declared(nothing, decls)  #193 (line in Coconut source)
        return []  #194 (line in Coconut source)


#: The declarations that there can be expressions in, apart from those of rules.
else:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    @_coconut_match_params('1 binds', {"binds": 'T.Any', "return": 'T.List[Fixity]'})  #189 (line in Coconut source)
    def _bound_by(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
        """What the declarations of a let or a where say about operators."""  #189 (line in Coconut source)
        while True:  #189 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #189 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
            if not _coconut_match_check_2:  #192 (line in Coconut source)
                if _coconut_match_args_len == 1:  #192 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #192 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #192 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, Just, 'Just', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #192 (line in Coconut source)
                            _coconut_match_set_name_binds = _coconut_match_temp_17[0]  #192 (line in Coconut source)
                            if not _coconut_match_kwargs:  #192 (line in Coconut source)
                                _coconut_match_check_2 = True  #192 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #192 (line in Coconut source)
                            _coconut_match_check_2 = None  #192 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_16, Just, 'Just', 1, ())  #192 (line in Coconut source)
                if _coconut_match_check_2:  #192 (line in Coconut source)
                    binds = _coconut_match_set_name_binds  #192 (line in Coconut source)

                    try:  #192 (line in Coconut source)
                        _coconut_tre_check_0 = _bound_by is _coconut_recursive_func_0  #192 (line in Coconut source)
                    except _coconut.NameError:  #192 (line in Coconut source)
                        _coconut_tre_check_0 = False  #192 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #192 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (binds,), {}  #192 (line in Coconut source)
                        continue  #192 (line in Coconut source)
                    else:  #192 (line in Coconut source)
                        return _coconut_tail_call_of(_bound_by)(binds)  #192 (line in Coconut source)


            if not _coconut_match_check_2:  #193 (line in Coconut source)
                if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #193 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, BDecls if TYPE_CHECKING or _coconut_type(BDecls) is _coconut_type else _coconut_checkable(BDecls)):  #193 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, BDecls, 'BDecls', 2)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #193 (line in Coconut source)
                            _coconut_match_set_name_decls = _coconut_match_temp_19[1]  #193 (line in Coconut source)
                            if not _coconut_match_kwargs:  #193 (line in Coconut source)
                                _coconut_match_check_2 = True  #193 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #193 (line in Coconut source)
                            _coconut_match_check_2 = None  #193 (line in Coconut source)
                            _coconut_match_left_out_2 = (_coconut_match_temp_18, BDecls, 'BDecls', 2, ())  #193 (line in Coconut source)
                if _coconut_match_check_2:  #193 (line in Coconut source)
                    decls = _coconut_match_set_name_decls  #193 (line in Coconut source)

                    return _coconut_tail_call_of(_declared)(nothing, decls)  #193 (line in Coconut source)

            if not _coconut_match_check_2:  #194 (line in Coconut source)
                if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                    if not _coconut_match_kwargs:  #194 (line in Coconut source)
                        _coconut_match_check_2 = True  #194 (line in Coconut source)
                if _coconut_match_check_2:  #194 (line in Coconut source)

                    return []  #194 (line in Coconut source)




            if not _coconut_match_check_2:  #189 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _bound_by', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #189 (line in Coconut source)
            return None  #189 (line in Coconut source)

    _coconut_recursive_func_0 = _bound_by  #189 (line in Coconut source)



_WITH_EXPRESSIONS = (  #198 (line in Coconut source)
    ClassDecl, InstDecl, SpliceDecl, FunBind, PatBind, AnnPragma, PatSyn)  #199 (line in Coconut source)


if TYPE_CHECKING:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def _fixed(table: _Table, node: T.Any) -> T.Any:  #203 (line in Coconut source)
        """
    applyFixities
    -- goes through whatever can have operators in it, where a node with
    --  declarations of its own adds to the table for all that's in it
    """  #203 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Let, 'Let', 3)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, PatSyn, 'PatSyn', 4)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(InfixApp, _coconut.typing.cast(InfixApp, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #210 (line in Coconut source)
        if _coconut.is_instance(node, _coconut_case_instance_0):  #210 (line in Coconut source)
            e = node  #210 (line in Coconut source)
            return _resolved(table, e, _operators_in(table, e))  #210 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(PInfixApp, _coconut.typing.cast(PInfixApp, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #211 (line in Coconut source)
        if _coconut.is_instance(node, _coconut_case_instance_1):  #211 (line in Coconut source)
            p = node  #211 (line in Coconut source)
            return _resolved(table, p, _operators_in(table, p))  #211 (line in Coconut source)
        if _coconut.isinstance(node, Let):  #213 (line in Coconut source)
            _coconut_case_l_0 = _coconut.data_fields_tuple(_coconut.fields_of(Let)(node))[0]  #213 (line in Coconut source)
            binds = _coconut.data_fields_tuple(_coconut.fields_of(Let)(node))[1]  #213 (line in Coconut source)
            exp = _coconut.data_fields_tuple(_coconut.fields_of(Let)(node))[2]  #213 (line in Coconut source)
            _coconut_where_inner_0 = _with(table, _bound_by(binds))  #215 (line in Coconut source)
            return (Let(_coconut_case_l_0, _fixed(_coconut_where_inner_0, binds), _fixed(_coconut_where_inner_0, exp)))  #213 (line in Coconut source)

        _coconut_case_item_2 = node  #216 (line in Coconut source)
        if _coconut.bool():  #216 (line in Coconut source)
            d = _coconut_sentinel  #216 (line in Coconut source)
            return _within(_with(table, _bound_by(d.binds)), d)  #217 (line in Coconut source)
        _coconut_case_item_3 = node  #218 (line in Coconut source)
        if _coconut.bool():  #219 (line in Coconut source)
            m = _coconut_sentinel  #218 (line in Coconut source)
            _coconut_where_name_0 = (fmap)(((lambda _coconut_obj: _coconut_obj.module) if TYPE_CHECKING else _coconut.operator.attrgetter("module")), m.head)  #221 (line in Coconut source)
            return (_within(_with(table, _declared(_coconut_where_name_0, m.decls)), m))  #219 (line in Coconut source)

        _coconut_case_instance_2 = _coconut.instance_of(BDecls, _coconut.typing.cast(BDecls, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #222 (line in Coconut source)
        if _coconut.is_instance(node, _coconut_case_instance_2):  #222 (line in Coconut source)
            b = _coconut_sentinel  #222 (line in Coconut source)
            return _within(_with(table, _declared(nothing, b.decls)), b)  #223 (line in Coconut source)
        if _coconut.isinstance(node, PatSyn):  #224 (line in Coconut source)
            _coconut_case_l_1 = _coconut.data_fields_tuple(_coconut.fields_of(PatSyn)(node))[0]  #224 (line in Coconut source)
            left = _coconut.data_fields_tuple(_coconut.fields_of(PatSyn)(node))[1]  #224 (line in Coconut source)
            right = _coconut.data_fields_tuple(_coconut.fields_of(PatSyn)(node))[2]  #224 (line in Coconut source)
            direction = _coconut.data_fields_tuple(_coconut.fields_of(PatSyn)(node))[3]  #224 (line in Coconut source)
            return PatSyn(_coconut_case_l_1, left, right, _fixed(table, direction))  #225 (line in Coconut source)
        if _coconut.isinstance(node, list):  #226 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #226 (line in Coconut source)
            return [_fixed(table, y) for y in _coconut_case_x_0]  #226 (line in Coconut source)
        if _coconut.isinstance(node, Just):  #227 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(node))[0]  #227 (line in Coconut source)
            return Just(_fixed(table, _coconut_case_x_1))  #227 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #228 (line in Coconut source)
        return _within(table, _coconut_case_x_2) if _can_have_operators(_coconut_case_x_2) else _coconut_case_x_2  #228 (line in Coconut source)


else:  #203 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    @_coconut_match_params('2 table, node', {"table": '_Table', "node": 'T.Any', "return": 'T.Any'})  #203 (line in Coconut source)
    def _fixed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #203 (line in Coconut source)
        """
    applyFixities
    -- goes through whatever can have operators in it, where a node with
    --  declarations of its own adds to the table for all that's in it
    """  #203 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #203 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #203 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #203 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #203 (line in Coconut source)
        if not _coconut_match_check_3:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("table" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("table")  #210 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #210 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_20  #210 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_21, InfixApp):  #210 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_21  #210 (line in Coconut source)
                    if not _coconut_match_kwargs:  #210 (line in Coconut source)
                        _coconut_match_check_3 = True  #210 (line in Coconut source)
            if _coconut_match_check_3:  #210 (line in Coconut source)
                table = _coconut_match_set_name_table  #210 (line in Coconut source)
                e = _coconut_match_set_name_e  #210 (line in Coconut source)

                return _coconut_tail_call_of(_resolved)(table, e, _operators_in(table, e))  #210 (line in Coconut source)

        if not _coconut_match_check_3:  #211 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #211 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("table" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #211 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("table")  #211 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #211 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_22  #211 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_23, PInfixApp):  #211 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_23  #211 (line in Coconut source)
                    if not _coconut_match_kwargs:  #211 (line in Coconut source)
                        _coconut_match_check_3 = True  #211 (line in Coconut source)
            if _coconut_match_check_3:  #211 (line in Coconut source)
                table = _coconut_match_set_name_table  #211 (line in Coconut source)
                p = _coconut_match_set_name_p  #211 (line in Coconut source)

                return _coconut_tail_call_of(_resolved)(table, p, _operators_in(table, p))  #211 (line in Coconut source)

        if not _coconut_match_check_3:  #212 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #212 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("table" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Let if TYPE_CHECKING or _coconut_type(Let) is _coconut_type else _coconut_checkable(Let)):  #212 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Let, 'Let', 3)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #212 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_25[0]  #212 (line in Coconut source)
                        _coconut_match_set_name_binds = _coconut_match_temp_25[1]  #212 (line in Coconut source)
                        _coconut_match_set_name_exp = _coconut_match_temp_25[2]  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_3 = True  #212 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #212 (line in Coconut source)
                        _coconut_match_check_3 = None  #212 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_24, Let, 'Let', 3, ())  #212 (line in Coconut source)
            if _coconut_match_check_3:  #212 (line in Coconut source)
                table = _coconut_match_set_name_table  #212 (line in Coconut source)
                l = _coconut_match_set_name_l  #212 (line in Coconut source)
                binds = _coconut_match_set_name_binds  #212 (line in Coconut source)
                exp = _coconut_match_set_name_exp  #212 (line in Coconut source)

                _coconut_where_inner_0 = _with(table, _bound_by(binds))  #215 (line in Coconut source)
                return _coconut_tail_call_of(Let)(l, _fixed(_coconut_where_inner_0, binds), _fixed(_coconut_where_inner_0, exp))  #213 (line in Coconut source)


        if not _coconut_match_check_3:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("table" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("table")  #216 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #216 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_26  #216 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_27, (PatBind, Match, InfixMatch)):  #216 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_match_temp_27  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  #216 (line in Coconut source)
                        _coconut_match_check_3 = True  #216 (line in Coconut source)
            if _coconut_match_check_3:  #216 (line in Coconut source)
                table = _coconut_match_set_name_table  #216 (line in Coconut source)
                d = _coconut_match_set_name_d  #216 (line in Coconut source)

                return _coconut_tail_call_of(_within)(_with(table, _bound_by(d.binds)), d)  #217 (line in Coconut source)

        if not _coconut_match_check_3:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("table" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("table")  #218 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #218 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_28  #218 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_29, (Module, XmlHybrid)):  #218 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_29  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_3 = True  #218 (line in Coconut source)
            if _coconut_match_check_3:  #218 (line in Coconut source)
                table = _coconut_match_set_name_table  #218 (line in Coconut source)
                m = _coconut_match_set_name_m  #218 (line in Coconut source)

                _coconut_where_name_0 = (fmap)(((lambda _coconut_obj: _coconut_obj.module) if TYPE_CHECKING else _coconut.operator.attrgetter("module")), m.head)  #221 (line in Coconut source)
                return _coconut_tail_call_of(_within)(_with(table, _declared(_coconut_where_name_0, m.decls)), m)  #219 (line in Coconut source)


        if not _coconut_match_check_3:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("table" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("table")  #222 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #222 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_30  #222 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_31, BDecls):  #222 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_31  #222 (line in Coconut source)
                    if not _coconut_match_kwargs:  #222 (line in Coconut source)
                        _coconut_match_check_3 = True  #222 (line in Coconut source)
            if _coconut_match_check_3:  #222 (line in Coconut source)
                table = _coconut_match_set_name_table  #222 (line in Coconut source)
                b = _coconut_match_set_name_b  #222 (line in Coconut source)

                return _coconut_tail_call_of(_within)(_with(table, _declared(nothing, b.decls)), b)  #223 (line in Coconut source)

        if not _coconut_match_check_3:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("table" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, PatSyn if TYPE_CHECKING or _coconut_type(PatSyn) is _coconut_type else _coconut_checkable(PatSyn)):  #224 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, PatSyn, 'PatSyn', 4)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_l = _coconut_match_temp_33[0]  #224 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_33[1]  #224 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_33[2]  #224 (line in Coconut source)
                        _coconut_match_set_name_direction = _coconut_match_temp_33[3]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_3 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #224 (line in Coconut source)
                        _coconut_match_check_3 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_32, PatSyn, 'PatSyn', 4, ())  #224 (line in Coconut source)
            if _coconut_match_check_3:  #224 (line in Coconut source)
                table = _coconut_match_set_name_table  #224 (line in Coconut source)
                l = _coconut_match_set_name_l  #224 (line in Coconut source)
                left = _coconut_match_set_name_left  #224 (line in Coconut source)
                right = _coconut_match_set_name_right  #224 (line in Coconut source)
                direction = _coconut_match_set_name_direction  #224 (line in Coconut source)

                return _coconut_tail_call_of(PatSyn)(l, left, right, _fixed(table, direction))  #225 (line in Coconut source)

        if not _coconut_match_check_3:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("table" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("table")  #226 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #226 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_34  #226 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_35, list):  #226 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #226 (line in Coconut source)
                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                        _coconut_match_check_3 = True  #226 (line in Coconut source)
            if _coconut_match_check_3:  #226 (line in Coconut source)
                table = _coconut_match_set_name_table  #226 (line in Coconut source)
                x = _coconut_match_set_name_x  #226 (line in Coconut source)

                return [_fixed(table, y) for y in x]  #226 (line in Coconut source)

        if not _coconut_match_check_3:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("table" not in _coconut_match_kwargs):  #227 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #227 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37[0]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_3 = True  #227 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #227 (line in Coconut source)
                        _coconut_match_check_3 = None  #227 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_36, Just, 'Just', 1, ())  #227 (line in Coconut source)
            if _coconut_match_check_3:  #227 (line in Coconut source)
                table = _coconut_match_set_name_table  #227 (line in Coconut source)
                x = _coconut_match_set_name_x  #227 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_fixed(table, x))  #227 (line in Coconut source)

        if not _coconut_match_check_3:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("table" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("table")  #228 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #228 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_38  #228 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_3 = True  #228 (line in Coconut source)
            if _coconut_match_check_3:  #228 (line in Coconut source)
                table = _coconut_match_set_name_table  #228 (line in Coconut source)
                x = _coconut_match_set_name_x  #228 (line in Coconut source)

                if _can_have_operators(x):  #228 (line in Coconut source)
                    return _coconut_tail_call_of(_within)(table, x)  #228 (line in Coconut source)
                return x  #228 (line in Coconut source)



        if not _coconut_match_check_3:  #203 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _fixed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #203 (line in Coconut source)




_WITHOUT_OPERATORS: T.Any = (Type, SrcSpanInfo)  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)
_DECLARATIONS: T.Any = Decl  #232 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #232 (line in Coconut source)


def _can_have_operators(x: T.Any) -> bool:  #235 (line in Coconut source)
    return ((_coconut.isinstance)(x, tuple) and not (isinstance)(  #236 (line in Coconut source)
        x, _WITHOUT_OPERATORS) and ((isinstance)(  #237 (line in Coconut source)
        x, _WITH_EXPRESSIONS) or not (isinstance)(x, _DECLARATIONS)))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_can_have_operators)  #235 (line in Coconut source)


def _within(table: _Table, x: T.Any) -> T.Any:  #242 (line in Coconut source)
    return (makedata(type(x), x[0], *(_fixed(table, y) for y in x[1:])) if len(x) > 1 else x)  #243 (line in Coconut source)


#: An operator that's waiting for what's on its right: how it binds, and the node
#:  that it makes of that.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #242 (line in Coconut source)


class _Waiting(_coconut.NamedTuple("_Waiting", [("side", 'int'), ("precedence", 'int'), ("make", '_coconut.typing.Callable[[T.Any], T.Any]')])):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('side', 'precedence', 'make')  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        side: int  #249 (line in Coconut source)
        precedence: int  #249 (line in Coconut source)
        make: _coconut.typing.Callable[[T.Any], T.Any]  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (side, precedence, make,) = _coconut.data_field_getters(3)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('side', 'precedence', 'make'))  #249 (line in Coconut source)


class _Operators(_coconut.NamedTuple("_Operators", [("first", 'T.Any'), ("rest", '_coconut.typing.Sequence[((_coconut.typing.Tuple[T.Any, T.Any]))]')])):  #252 (line in Coconut source)
    """An expression as its operands, with the operator before each of them."""  #253 (line in Coconut source)


    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('first', 'rest')  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        first: T.Any  #252 (line in Coconut source)
        rest: _coconut.typing.Sequence[((_coconut.typing.Tuple[T.Any, T.Any]))]  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, rest,) = _coconut.data_field_getters(2)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'rest'))  #252 (line in Coconut source)

def _operators_in(table: _Table, node: T.Any) -> _Operators:  #256 (line in Coconut source)
    _coconut_where_same_0 = type(node)  #261 (line in Coconut source)
    _coconut_where_nodes_0 = [  #262 (line in Coconut source)
        *takewhile(  #263 (line in Coconut source)
            (_coconut_complex_partial(isinstance, {1: _coconut_where_same_0}, 2, ())),  #264 (line in Coconut source)
            iterate(lambda x: x.left if (isinstance)(x, _coconut_where_same_0) else None, node)),]  #265 (line in Coconut source)


    return _Operators(  #257 (line in Coconut source)
        _coconut_where_nodes_0[-1].left,  #258 (line in Coconut source)
        [(n.op if (isinstance)(n, InfixApp) else n.name, n.right) for n in _coconut_where_nodes_0[::-1]])  #259 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operators_in)  #256 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def _resolved(table: _Table, node: T.Any, operators: _Operators) -> T.Any:  #270 (line in Coconut source)
    _coconut_where_infix_0 = type(node)  #275 (line in Coconut source)

    def _coconut_where_prefixed_0(waiting: _coconut.typing.Sequence[_Waiting], operand: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_Waiting], T.Any]):  #277 (line in Coconut source)
        """An operand, whose minus is an operator of its own."""  #278 (line in Coconut source)
        return ((  #279 (line in Coconut source)
                [*waiting, _Waiting(-1, 6, _coconut_partial(_coconut_where_negated_0, operand.ann))],  #281 (line in Coconut source)
                _fixed(table, operand.exp)) if  #282 (line in Coconut source)
            (isinstance)(operand, NegApp)  #284 (line in Coconut source)
            else (waiting, _fixed(table, operand)))  #285 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_prefixed_0, None, lambda: {"_coconut": lambda: _coconut, "_Waiting": lambda: _Waiting, "T": lambda: T})  #277 (line in Coconut source)


    @_coconut_tco  #288 (line in Coconut source)
    def _coconut_where_negated_0(l: T.Any, x: T.Any) -> T.Any:  #288 (line in Coconut source)
        return _coconut_tail_call_of(NegApp)(l if (isinstance)(x, NegApp) else (_coconut_op_U3c_U2b_U2b_U3e)(l, x.ann), x)  #289 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_negated_0, None, lambda: {"T": lambda: T})  #288 (line in Coconut source)


    @_coconut_tco  #291 (line in Coconut source)
    def _coconut_where_step_0(so_far: T.Any, more: T.Any) -> T.Any:  #291 (line in Coconut source)
        _coconut_where_waiting_0, _coconut_where_operand_0 = so_far  #294 (line in Coconut source)
        _coconut_where_op_0, _coconut_where_right_0 = more  #295 (line in Coconut source)
        _coconut_where_side_0, _coconut_where_p_0 = _fixity_of(  #296 (line in Coconut source)
            table, _coconut_where_op_0 if (isinstance)(_coconut_where_op_0, (UnQual, Qual, Special)) else _coconut_where_op_0.name)  #297 (line in Coconut source)
        _coconut_where_at_0 = next((i for i, w in enumerate(_coconut_where_waiting_0) if _coconut_where_stops_0(w, _coconut_where_side_0, _coconut_where_p_0)), len(_coconut_where_waiting_0))  #299 (line in Coconut source)
        _coconut_where_left_0 = _coconut_where_closed_0(_coconut_where_waiting_0[_coconut_where_at_0:], _coconut_where_operand_0)  #300 (line in Coconut source)

        return _coconut_tail_call_of(_coconut_where_prefixed_0)([*_coconut_where_waiting_0[:_coconut_where_at_0], _Waiting(_coconut_where_side_0, _coconut_where_p_0, _coconut_partial(_coconut_where_joined_0, _coconut_where_left_0, _coconut_where_op_0))], _coconut_where_right_0)  #292 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_step_0, None, lambda: {"T": lambda: T})  #291 (line in Coconut source)


    @_coconut_tco  #302 (line in Coconut source)
    def _coconut_where_joined_0(left: T.Any, op: T.Any, right: T.Any) -> T.Any:  #302 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_infix_0)((_coconut_op_U3c_U2b_U2b_U3e)(left.ann, right.ann), left, op, right)  #303 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_joined_0, None, lambda: {"T": lambda: T})  #302 (line in Coconut source)


    def _coconut_where_stops_0(w: _Waiting, side: int, p: int) -> bool:  #305 (line in Coconut source)
        """
        fixup
        -- does the next operator come after this one, or belong to its right?
        """  #309 (line in Coconut source)
        if w.precedence == p and (w.side != side or w.side == 0):  #310 (line in Coconut source)
            raise Ambiguous()  #311 (line in Coconut source)
        return w.precedence > p or w.precedence == p and w.side == -1  #312 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_stops_0, None, lambda: {"_Waiting": lambda: _Waiting, "int": lambda: int, "bool": lambda: bool})  #305 (line in Coconut source)


    def _coconut_where_closed_0(waiting: _coconut.typing.Sequence[_Waiting], operand: T.Any) -> T.Any:  #314 (line in Coconut source)
        return reduce(lambda x, w: w.make(x), waiting[::-1], operand)  #315 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_closed_0, None, lambda: {"_coconut": lambda: _coconut, "_Waiting": lambda: _Waiting, "T": lambda: T})  #314 (line in Coconut source)


    _coconut_where_done_0 = (_coconut_where_closed_0)(*reduce(_coconut_where_step_0, operators.rest, _coconut_where_prefixed_0([], operators.first)))  #317 (line in Coconut source)


    if (isinstance)(_coconut_where_done_0, (InfixApp, PInfixApp, NegApp)):  #272 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_done_0._replace)(ann=node.ann)  #271 (line in Coconut source)
    return _coconut_where_done_0  #272 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #270 (line in Coconut source)


__all__ = [  #320 (line in Coconut source)
    "applyFixities",  #321 (line in Coconut source)
    "baseFixities",  #322 (line in Coconut source)
    "Fixity",  #323 (line in Coconut source)
    "infix_",  #324 (line in Coconut source)
    "infixl_",  #325 (line in Coconut source)
    "infixr_",  #326 (line in Coconut source)
    "preludeFixities"]  #327 (line in Coconut source)
