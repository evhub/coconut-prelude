#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe8f5214f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/Haskell/Exts/Build.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.Haskell.Exts.Build: programs made by hand, without locations.

    prettyPrint(lamE([pvar(name("x"))], infixApp(var(name("x")), op(sym("+")), intE(1))))
    # \\ x -> x + 1

Text and characters are escaped, which Haskell's leaves to whoever calls it.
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



from prelude.Language.Haskell.Exts.Syntax import Alt  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import App  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import BDecls  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Binds  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Boxed  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Case  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Char  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Decl  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Do  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Exp  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import FunBind  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Generator  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import GuardedRhs  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import GuardedRhss  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Ident  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import InfixApp  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Int  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Lambda  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Let  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import LetStmt  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import List  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Lit  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Match  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import ModuleName  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Name  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Negative  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import PApp  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import PList  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import PLit  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import PParen  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import PTuple  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import PVar  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import PWildCard  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Paren  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Pat  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import PatBind  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import QOp  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import QVarOp  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Qual  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Qualifier  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Rhs  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Signless  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Stmt  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import String  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Symbol  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Tuple  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import UnGuardedRhs  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import UnQual  #10 (line in Coconut source)
from prelude.Language.Haskell.Exts.Syntax import Var  #10 (line in Coconut source)
from prelude.base.show import show  #61 (line in Coconut source)
from prelude.base.show import showLitChar  #61 (line in Coconut source)
from prelude.base.types import Just  #62 (line in Coconut source)
from prelude.base.types import Maybe  #62 (line in Coconut source)
from prelude.base.types import Nothing  #62 (line in Coconut source)
from prelude.base.types import Unit  #62 (line in Coconut source)
from prelude.base.types import nothing  #62 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    U = _coconut.TypeAliasType("U", 'Unit')  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    U = _coconut_type_alias('U', 'Unit', _coconut.globals())  #65 (line in Coconut source)



@_coconut_tco  #68 (line in Coconut source)
def name(s: str) -> Name[U]:  #68 (line in Coconut source)
    """
    name :: String -> Name ()
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(Ident)((), s)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(name)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def sym(s: str) -> Name[U]:  #75 (line in Coconut source)
    """
    sym :: String -> Name ()
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(Symbol)((), s)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sym)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def var(n: Name[U]) -> Exp[U]:  #82 (line in Coconut source)
    """
    var :: Name () -> Exp ()
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(Var)((), UnQual((), n))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(var)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def op(n: Name[U]) -> QOp[U]:  #89 (line in Coconut source)
    """
    op :: Name () -> QOp ()
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(QVarOp)((), UnQual((), n))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(op)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def qvar(m: ModuleName[U], n: Name[U]) -> Exp[U]:  #96 (line in Coconut source)
    """
    qvar :: ModuleName () -> Name () -> Exp ()
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(Var)((), Qual((), m, n))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qvar)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def pvar(n: Name[U]) -> Pat[U]:  #103 (line in Coconut source)
    """
    pvar :: Name () -> Pat ()
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(PVar)((), n)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pvar)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def app(f: Exp[U], x: Exp[U]) -> Exp[U]:  #110 (line in Coconut source)
    """
    app :: Exp () -> Exp () -> Exp ()
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(App)((), f, x)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def infixApp(left: Exp[U], o: QOp[U], right: Exp[U]) -> Exp[U]:  #117 (line in Coconut source)
    """
    infixApp :: Exp () -> QOp () -> Exp () -> Exp ()
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(InfixApp)((), left, o, right)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(infixApp)  #117 (line in Coconut source)


def appFun(f: Exp[U], args: _coconut.typing.Sequence[Exp[U]]) -> Exp[U]:  #124 (line in Coconut source)
    """
    appFun :: Exp () -> [Exp ()] -> Exp ()
    """  #127 (line in Coconut source)
    return reduce(app, args, f)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appFun)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def pApp(n: Name[U], pats: _coconut.typing.Sequence[Pat[U]]) -> Pat[U]:  #131 (line in Coconut source)
    """
    pApp :: Name () -> [Pat ()] -> Pat ()
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(PApp)((), UnQual((), n), list(pats))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pApp)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def tuple_(exps: _coconut.typing.Sequence[Exp[U]]) -> Exp[U]:  #138 (line in Coconut source)
    """
    tuple :: [Exp ()] -> Exp ()
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(Tuple)((), Boxed(), list(exps))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tuple_)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def pTuple(pats: _coconut.typing.Sequence[Pat[U]]) -> Pat[U]:  #145 (line in Coconut source)
    """
    pTuple :: [Pat ()] -> Pat ()
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(PTuple)((), Boxed(), list(pats))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTuple)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def varTuple(names: _coconut.typing.Sequence[Name[U]]) -> Exp[U]:  #152 (line in Coconut source)
    """
    varTuple :: [Name ()] -> Exp ()
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(tuple_)([var(n) for n in names])  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(varTuple)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def pvarTuple(names: _coconut.typing.Sequence[Name[U]]) -> Pat[U]:  #159 (line in Coconut source)
    """
    pvarTuple :: [Name ()] -> Pat ()
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(pTuple)([pvar(n) for n in names])  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pvarTuple)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def function(s: str) -> Exp[U]:  #166 (line in Coconut source)
    """
    function :: String -> Exp ()
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(var)(name(s))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(function)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def strE(s: str) -> Exp[U]:  #173 (line in Coconut source)
    """
    strE :: String -> Exp ()
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(Lit)((), String((), s, show(s)[1:-1]))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strE)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def charE(c: str) -> Exp[U]:  #180 (line in Coconut source)
    """
    charE :: Char -> Exp ()
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(Lit)((), Char((), c, showLitChar(c)[1:-1]))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charE)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def intE(n: int) -> Exp[U]:  #187 (line in Coconut source)
    """
    intE :: Integer -> Exp ()
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(Lit)((), Int((), n, str(n)))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intE)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def strP(s: str) -> Pat[U]:  #194 (line in Coconut source)
    """
    strP :: String -> Pat ()
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(PLit)((), Signless(()), String((), s, show(s)[1:-1]))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strP)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def charP(c: str) -> Pat[U]:  #201 (line in Coconut source)
    """
    charP :: Char -> Pat ()
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(PLit)((), Signless(()), Char((), c, showLitChar(c)[1:-1]))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charP)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def intP(n: int) -> Pat[U]:  #208 (line in Coconut source)
    """
    intP :: Integer -> Pat ()
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(PLit)((), Signless(()) if n >= 0 else Negative(()), Int((), abs(n), str(abs(n))))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intP)  #208 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def doE(stmts: _coconut.typing.Sequence[Stmt[U]]) -> Exp[U]:  #215 (line in Coconut source)
    """
    doE :: [Stmt ()] -> Exp ()
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(Do)((), list(stmts))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(doE)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def lamE(pats: _coconut.typing.Sequence[Pat[U]], e: Exp[U]) -> Exp[U]:  #222 (line in Coconut source)
    """
    lamE :: [Pat ()] -> Exp () -> Exp ()
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(Lambda)((), list(pats), e)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lamE)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def letE(decls: _coconut.typing.Sequence[Decl[U]], e: Exp[U]) -> Exp[U]:  #229 (line in Coconut source)
    """
    letE :: [Decl ()] -> Exp () -> Exp ()
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(Let)((), binds(decls), e)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(letE)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def caseE(e: Exp[U], alts: _coconut.typing.Sequence[Alt[U]]) -> Exp[U]:  #236 (line in Coconut source)
    """
    caseE :: Exp () -> [Alt ()] -> Exp ()
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(Case)((), e, list(alts))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(caseE)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def alt(p: Pat[U], e: Exp[U]) -> Alt[U]:  #243 (line in Coconut source)
    """
    alt :: Pat () -> Exp () -> Alt ()
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(Alt)((), p, UnGuardedRhs((), e), noBinds)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alt)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def altGW(p: Pat[U], guards: _coconut.typing.Sequence[Stmt[U]], e: Exp[U], where_: Binds[U]) -> Alt[U]:  #250 (line in Coconut source)
    """
    altGW :: Pat () -> [Stmt ()] -> Exp () -> Binds () -> Alt ()
    -- an alternative with a guard and a where
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(Alt)((), p, GuardedRhss((), [GuardedRhs((), list(guards), e),]), Just(where_))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(altGW)  #250 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def listE(exps: _coconut.typing.Sequence[Exp[U]]) -> Exp[U]:  #258 (line in Coconut source)
    """
    listE :: [Exp ()] -> Exp ()
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(List)((), list(exps))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listE)  #258 (line in Coconut source)


eList: Exp[U] = List((), [])  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)


peList: Pat[U] = PList((), [])  #268 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #268 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def paren(e: Exp[U]) -> Exp[U]:  #271 (line in Coconut source)
    """
    paren :: Exp () -> Exp ()
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(Paren)((), e)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paren)  #271 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def pParen(p: Pat[U]) -> Pat[U]:  #278 (line in Coconut source)
    """
    pParen :: Pat () -> Pat ()
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(PParen)((), p)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pParen)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def qualStmt(e: Exp[U]) -> Stmt[U]:  #285 (line in Coconut source)
    """
    qualStmt :: Exp () -> Stmt ()
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(Qualifier)((), e)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qualStmt)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def genStmt(p: Pat[U], e: Exp[U]) -> Stmt[U]:  #292 (line in Coconut source)
    """
    genStmt :: Pat () -> Exp () -> Stmt ()
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(Generator)((), p, e)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genStmt)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def letStmt(decls: _coconut.typing.Sequence[Decl[U]]) -> Stmt[U]:  #299 (line in Coconut source)
    """
    letStmt :: [Decl ()] -> Stmt ()
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(LetStmt)((), binds(decls))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(letStmt)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def binds(decls: _coconut.typing.Sequence[Decl[U]]) -> Binds[U]:  #306 (line in Coconut source)
    """
    binds :: [Decl ()] -> Binds ()
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(BDecls)((), list(decls))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(binds)  #306 (line in Coconut source)


noBinds: Maybe[Binds[U]] = nothing  #313 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #313 (line in Coconut source)


wildcard: Pat[U] = PWildCard(())  #316 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #316 (line in Coconut source)


def genNames(s: str, n: int) -> _coconut.typing.Sequence[Name[U]]:  #319 (line in Coconut source)
    """
    genNames :: String -> Int -> [Name ()]
    -- names that end in the numbers from 1
    """  #323 (line in Coconut source)
    return [name(f"{s}{i}") for i in range(1, n + 1)]  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(genNames)  #319 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def sfun(f: Name[U], args: _coconut.typing.Sequence[Name[U]], rhs: Rhs[U], where_: Maybe[Binds[U]]) -> Decl[U]:  #327 (line in Coconut source)
    """
    sfun :: Name () -> [Name ()] -> Rhs () -> Maybe (Binds ()) -> Decl ()
    -- a function with a single clause
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(FunBind)((), [Match((), f, [pvar(a) for a in args], rhs, where_),])  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfun)  #327 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def simpleFun(f: Name[U], arg: Name[U], e: Exp[U]) -> Decl[U]:  #335 (line in Coconut source)
    """
    simpleFun :: Name () -> Name () -> Exp () -> Decl ()
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(sfun)(f, [arg,], UnGuardedRhs((), e), noBinds)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleFun)  #335 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def patBind(p: Pat[U], e: Exp[U]) -> Decl[U]:  #342 (line in Coconut source)
    """
    patBind :: Pat () -> Exp () -> Decl ()
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(PatBind)((), p, UnGuardedRhs((), e), noBinds)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patBind)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def patBindWhere(p: Pat[U], e: Exp[U], decls: _coconut.typing.Sequence[Decl[U]]) -> Decl[U]:  #349 (line in Coconut source)
    """
    patBindWhere :: Pat () -> Exp () -> [Decl ()] -> Decl ()
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(PatBind)((), p, UnGuardedRhs((), e), Just(binds(decls)) if decls else Nothing())  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patBindWhere)  #349 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def nameBind(n: Name[U], e: Exp[U]) -> Decl[U]:  #356 (line in Coconut source)
    """
    nameBind :: Name () -> Exp () -> Decl ()
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(patBind)(pvar(n), e)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nameBind)  #356 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def metaFunction(s: str, args: _coconut.typing.Sequence[Exp[U]]) -> Exp[U]:  #363 (line in Coconut source)
    """
    metaFunction :: String -> [Exp ()] -> Exp ()
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(appFun)(function(s), args)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metaFunction)  #363 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def metaConPat(s: str, pats: _coconut.typing.Sequence[Pat[U]]) -> Pat[U]:  #370 (line in Coconut source)
    """
    metaConPat :: String -> [Pat ()] -> Pat ()
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(pApp)(name(s), pats)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(metaConPat)  #370 (line in Coconut source)


__all__ = [  #377 (line in Coconut source)
    "alt",  #378 (line in Coconut source)
    "altGW",  #379 (line in Coconut source)
    "app",  #380 (line in Coconut source)
    "appFun",  #381 (line in Coconut source)
    "binds",  #382 (line in Coconut source)
    "caseE",  #383 (line in Coconut source)
    "charE",  #384 (line in Coconut source)
    "charP",  #385 (line in Coconut source)
    "doE",  #386 (line in Coconut source)
    "eList",  #387 (line in Coconut source)
    "function",  #388 (line in Coconut source)
    "genNames",  #389 (line in Coconut source)
    "genStmt",  #390 (line in Coconut source)
    "infixApp",  #391 (line in Coconut source)
    "intE",  #392 (line in Coconut source)
    "intP",  #393 (line in Coconut source)
    "lamE",  #394 (line in Coconut source)
    "letE",  #395 (line in Coconut source)
    "letStmt",  #396 (line in Coconut source)
    "listE",  #397 (line in Coconut source)
    "metaConPat",  #398 (line in Coconut source)
    "metaFunction",  #399 (line in Coconut source)
    "name",  #400 (line in Coconut source)
    "nameBind",  #401 (line in Coconut source)
    "noBinds",  #402 (line in Coconut source)
    "op",  #403 (line in Coconut source)
    "pApp",  #404 (line in Coconut source)
    "paren",  #405 (line in Coconut source)
    "patBind",  #406 (line in Coconut source)
    "patBindWhere",  #407 (line in Coconut source)
    "peList",  #408 (line in Coconut source)
    "pParen",  #409 (line in Coconut source)
    "pTuple",  #410 (line in Coconut source)
    "pvar",  #411 (line in Coconut source)
    "pvarTuple",  #412 (line in Coconut source)
    "qualStmt",  #413 (line in Coconut source)
    "qvar",  #414 (line in Coconut source)
    "sfun",  #415 (line in Coconut source)
    "simpleFun",  #416 (line in Coconut source)
    "strE",  #417 (line in Coconut source)
    "strP",  #418 (line in Coconut source)
    "sym",  #419 (line in Coconut source)
    "tuple_",  #420 (line in Coconut source)
    "var",  #421 (line in Coconut source)
    "varTuple",  #422 (line in Coconut source)
    "wildcard"]  #423 (line in Coconut source)
