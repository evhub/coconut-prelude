#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x35fa1196

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Language/SQL/SimpleSQL/Parse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.SQL.SimpleSQL.Parse: parsers of SQL, into the types of
prelude.Language.SQL.SimpleSQL.Syntax.

    parseQueryExpr(ansi2011, "", nothing, "select a from t")
    parseStatement(postgres, "schema.sql", Just((3, 1)), "drop table t")

Each takes a dialect, a filename, the line and column that the text starts at
(1 and 1 if that's Nothing), and the text. The filename and the position are
only for errors, whose str is the message:

    1:8:
      |
    1 | select from t
      |        ^^^^
    unexpected keyword from
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

from prelude.base.classes import empty  #21 (line in Coconut source)
from prelude.base.classes import pure  #21 (line in Coconut source)
from prelude.base.do_notation import do  #22 (line in Coconut source)
from prelude.base.foldable import sequenceA  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import InfixL  #25 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import InfixN  #25 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import InfixR  #25 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import makeExprParser  #25 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import Operator  #25 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import Postfix  #25 (line in Coconut source)
from prelude.Control.Monad.Combinators.Expr import Prefix  #25 (line in Coconut source)
from prelude.Control.Monad.Permutations import runPermutation  #34 (line in Coconut source)
from prelude.Control.Monad.Permutations import toPermutationWithDefault  #34 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #35 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #35 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Dialect import Dialect  #36 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import BlockComment  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import Identifier  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import LineComment  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import ParseError  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import PositionalArg as PositionalArgToken  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import PrefixedVariable  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import SqlNumber  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import SQLStream  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import SqlString  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import Symbol  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import Token  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import Whitespace  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import lexSQLWithPositions  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Lex import prettyError  #37 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ADAddConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ADDropConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ADDropDefault  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ADSetDefault  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AddColumnDef  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AddTableConstraintDef  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AdminOptionFor  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AggregateApp  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AggregateAppGroup  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Alias  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import All  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AlterColumnDropDefault  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AlterColumnDropNotNull  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AlterColumnSetDataType  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AlterColumnSetDefault  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AlterColumnSetNotNull  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AlterDomain  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AlterSequence  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AlterTable  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import AnyTypeName  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import App  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Array  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ArrayCtor  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ArrayTypeName  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Asc  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import BinOp  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CPAll  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CPAny  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CPSome  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Cascade  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CascadedCheckOption  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Case  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Cast  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CharTypeName  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ColCheckConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ColConstraintDef  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ColDefaultClause  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ColNotNullConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ColNullableConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ColPrimaryKeyConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ColReferencesConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ColUniqueConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Collate  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ColumnDef  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Commit  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ContinueIdentity  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Convert  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Corresponding  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CreateAssertion  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CreateDomain  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CreateIndex  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CreateRole  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CreateSchema  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CreateSequence  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CreateTable  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import CreateView  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Cube  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Current  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DefaultCheckOption  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DefaultClause  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DefaultDropBehaviour  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DefaultIdentityRestart  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DefaultInsertValues  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DefaultReferenceMatch  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DefaultReferentialAction  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Delete  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Desc  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DirDefault  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Distinct  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DropAssertion  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DropBehaviour  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DropColumn  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DropDomain  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DropRole  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DropSchema  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DropSequence  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DropTable  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DropTableConstraintDef  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import DropView  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import EmptyStatement  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Except  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Following  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import FrameBetween  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import FrameFrom  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import FrameRange  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import FrameRows  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import GeneratedAlways  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import GeneratedByDefault  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import GenerationClause  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import GrantOptionFor  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import GrantPrivilege  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import GrantRole  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import GroupingExpr  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import GroupingParens  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import GroupingSets  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import HostParameter  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Iden  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import IdentityColumnSpec  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import In  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import InList  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import InQueryExpr  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Insert  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import InsertQuery  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Intersect  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import IntervalLit  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import IntervalTypeName  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Itf  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import JCross  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import JFull  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import JInner  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import JLeft  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import JRight  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import JoinOn  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import JoinType  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import JoinUsing  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import LocalCheckOption  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Match  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import MatchFull  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import MatchPartial  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import MatchSimple  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Minus  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import MultisetBinOp  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import MultisetCtor  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import MultisetQueryCtor  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import MultisetTypeName  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Name  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import NextValueFor  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import NoAdminOptionFor  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import NoGrantOptionFor  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import NullsFirst  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import NullsLast  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import NullsOrderDefault  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import NumLit  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import OLDate  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import OLTime  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import OLTimestamp  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import OdbcFunc  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import OdbcLiteral  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Parameter  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Parens  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Plus  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PositionalArg  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PostfixOp  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrecCharacters  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrecG  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrecK  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrecLengthTypeName  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrecM  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrecOctets  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrecP  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrecScaleTypeName  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrecT  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrecTypeName  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Preceding  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrefixOp  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivAll  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivDelete  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivDomain  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivExecute  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivFunction  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivInsert  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivReferences  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivSelect  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivSequence  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivTable  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivTrigger  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivType  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivUpdate  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivUsage  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivilegeAction  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import PrivilegeObject  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import QStar  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import QuantifiedComparison  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import QueryExpr  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import QueryExprParens  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import QueryExprSetOp  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import RefCascade  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import RefNoAction  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import RefRestrict  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import RefSetDefault  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import RefSetNull  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ReferenceMatch  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ReferentialAction  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ReleaseSavepoint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Respectively  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import RestartIdentity  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Restrict  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import RevokePrivilege  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import RevokeRole  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Rollback  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Rollup  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import RowTypeName  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SGOCycle  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SGODataType  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SGOIncrementBy  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SGOMaxValue  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SGOMinValue  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SGONoCycle  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SGONoMaxValue  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SGONoMinValue  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SGORestart  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SGOStartWith  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SQDefault  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Savepoint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import ScalarExpr  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Select  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SelectStatement  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SequenceGeneratorOption  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Set  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SetClause  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SetMultiple  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SetQuantifier  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SimpleGroup  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SortSpec  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SpecialOp  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SpecialOpK  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SqExists  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SqSq  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SqUnique  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Star  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import StartTransaction  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Statement  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import StringLit  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import SubQueryExpr  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TRAlias  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TRFunction  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TRJoin  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TRLateral  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TROdbc  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TRParens  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TRQueryExpr  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TRSimple  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Table  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TableCheckConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TableColumnDef  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TableConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TableConstraintDef  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TablePrimaryKeyConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TableRef  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TableReferencesConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TableUniqueConstraint  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TimeTypeName  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Truncate  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TypeName  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import TypedLit  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import UnboundedFollowing  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import UnboundedPreceding  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Union  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Update  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import Values  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import WindowApp  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import With  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import WithAdminOption  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import WithGrantOption  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import WithoutAdminOption  #53 (line in Coconut source)
from prelude.Language.SQL.SimpleSQL.Syntax import WithoutGrantOption  #53 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #311 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #311 (line in Coconut source)
from prelude.Text.Megaparsec import failure  #311 (line in Coconut source)
from prelude.Text.Megaparsec import fancyFailure  #311 (line in Coconut source)
from prelude.Text.Megaparsec import getInput  #311 (line in Coconut source)
from prelude.Text.Megaparsec import hidden  #311 (line in Coconut source)
from prelude.Text.Megaparsec import label  #311 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #311 (line in Coconut source)
from prelude.Text.Megaparsec import lookAhead  #311 (line in Coconut source)
from prelude.Text.Megaparsec import many  #311 (line in Coconut source)
from prelude.Text.Megaparsec import option  #311 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #311 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #311 (line in Coconut source)
from prelude.Text.Megaparsec import runParser  #311 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy  #311 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy1  #311 (line in Coconut source)
from prelude.Text.Megaparsec import some  #311 (line in Coconut source)
from prelude.Text.Megaparsec import token  #311 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #311 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ErrorFail  #333 (line in Coconut source)
from prelude.Text.Megaparsec.Error import Label  #333 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #334 (line in Coconut source)
from prelude import _coconut_op_U3c_U2a  #334 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #334 (line in Coconut source)

if TYPE_CHECKING:  #336 (line in Coconut source)
    _Names = _coconut.TypeAliasType("_Names", 'T.List[Name]')  # type: _coconut.typing.TypeAlias  #336 (line in Coconut source)
else:  #336 (line in Coconut source)
    _Names = _coconut_type_alias('_Names', 'T.List[Name]', _coconut.globals())  #336 (line in Coconut source)



# What parsers are made from:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #342 (line in Coconut source)

@_coconut_tco  #343 (line in Coconut source)
def _made(func: _coconut.typing.Callable[..., _coconut_typevar_A_0], *parsers: Parsec[T.Any]) -> Parsec[_coconut_typevar_A_0]:  #342 (line in Coconut source)
    """func of the results of some parsers, one after another."""  #343 (line in Coconut source)
    return _coconut_tail_call_of(_results(parsers, ()).__fmap__)(lambda xs: func(*xs))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #342 (line in Coconut source)


if TYPE_CHECKING:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    def _results(parsers: T.Any, done: T.Any) -> Parsec[T.Any]:  #347 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parsers,)))  #349 (line in Coconut source)
        if _coconut.isinstance(parsers, _coconut.abc.Sequence) and not _coconut.isinstance(parsers, (_coconut.str, _coconut.bytes)) and _coconut.len(parsers) == 0:  #349 (line in Coconut source)
            return pure(done)  #349 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parsers,)))  #350 (line in Coconut source)
        if _coconut.isinstance(parsers, _coconut.abc.Sequence) and not _coconut.isinstance(parsers, (_coconut.str, _coconut.bytes)) and _coconut.len(parsers) >= 1:  #350 (line in Coconut source)
            p = parsers[0]  # pyright: ignore[reportGeneralTypeIssues]  #350 (line in Coconut source)
            rest = _coconut.tuple(parsers)[1:]  #350 (line in Coconut source)
            return p.__bind__(lambda x: _results(rest, (*done, x)))  #350 (line in Coconut source)


        raise _coconut.NotImplementedError  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    @_coconut_tco  #347 (line in Coconut source)
    @_coconut_match_params('1 parsers, done', {"parsers": 'T.Any', "done": 'T.Any', "return": 'Parsec[T.Any]'})  #347 (line in Coconut source)
    def _results(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #347 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #347 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #347 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #347 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #347 (line in Coconut source)
        if not _coconut_match_check_0:  #349 (line in Coconut source)
            if not TYPE_CHECKING:  #349 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if 1 <= _coconut_match_args_len <= 2 else -1  #349 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #349 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #349 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #349 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #349 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #349 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #349 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_1  #349 (line in Coconut source)
                        if not _coconut_match_kwargs:  #349 (line in Coconut source)
                            _coconut_match_check_0 = True  #349 (line in Coconut source)
                if _coconut_match_check_0:  #349 (line in Coconut source)
                    done = _coconut_match_set_name_done  #349 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #349 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((), done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #349 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(done)  #349 (line in Coconut source)

        if not _coconut_match_check_0:  #350 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #350 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #350 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #350 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #350 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #350 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) >= 1):  #350 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_2[0]  #350 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_3  #350 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.tuple(_coconut_match_temp_2)[1:]  #350 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_4  #350 (line in Coconut source)
                        if not _coconut_match_kwargs:  #350 (line in Coconut source)
                            _coconut_match_check_0 = True  #350 (line in Coconut source)
                if _coconut_match_check_0:  #350 (line in Coconut source)
                    p = _coconut_match_set_name_p  #350 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #350 (line in Coconut source)
                    done = _coconut_match_set_name_done  #350 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #350 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((p,) + rest, done)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #350 (line in Coconut source)

                    return _coconut_tail_call_of(p.__bind__)(lambda x: _results(rest, (*done, x)))  #350 (line in Coconut source)



        if _coconut_match_check_0 is False:  #347 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _results', _coconut_match_args, _coconut_match_kwargs)  #347 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #353 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def _maybe(p: Parsec[_coconut_typevar_A_1]) -> Parsec[Maybe[_coconut_typevar_A_1]]:  #353 (line in Coconut source)
    return _coconut_tail_call_of(hidden)(optional(p))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #353 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #356 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #356 (line in Coconut source)

@_coconut_tco  #356 (line in Coconut source)
def _or(default: _coconut_typevar_B_0, p: Parsec[_coconut_typevar_A_2]) -> Parsec[_coconut.Union[_coconut_typevar_A_2, _coconut_typevar_B_0]]:  #356 (line in Coconut source)
    return _coconut_tail_call_of(hidden)(option(default, p))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or)  #356 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #359 (line in Coconut source)

@_coconut_tco  #360 (line in Coconut source)
def _asked(func: _coconut.typing.Callable[[Dialect], _coconut_typevar_A_3]) -> Parsec[_coconut_typevar_A_3]:  #359 (line in Coconut source)
    """Something about the dialect."""  #360 (line in Coconut source)
    return _coconut_tail_call_of(getInput.__fmap__)(lambda inp: func(inp.dialect))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked)  #359 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def _only_if(func: _coconut.typing.Callable[[Dialect], bool]) -> Parsec[T.Any]:  #364 (line in Coconut source)
    """Fails in dialects that don't have something."""  #365 (line in Coconut source)
    return _coconut_tail_call_of(_asked(func).__bind__)(lambda ok: pure(()) if ok else empty)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only_if)  #364 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #369 (line in Coconut source)
def _tok(test: _coconut.typing.Callable[[Token], Maybe[_coconut_typevar_A_4]]) -> Parsec[_coconut_typevar_A_4]:  #369 (line in Coconut source)
    return _coconut_tail_call_of(token)(lambda tok: test(tok.tokenVal), ())  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tok)  #369 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def _failing(message: str) -> Parsec[T.Any]:  #372 (line in Coconut source)
    return _coconut_tail_call_of(fancyFailure)([ErrorFail(message),])  #372 (line in Coconut source)


# Tokens:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failing)  #372 (line in Coconut source)


def _word(words: T.Any) -> (_coconut.typing.Callable[[Token], Maybe[str]]):  #378 (line in Coconut source)
    """The text of an unquoted name that's one of words."""  #379 (line in Coconut source)

    @_coconut_tco  #381 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #381 (line in Coconut source)
    def test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #381 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #381 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #381 (line in Coconut source)

        if TYPE_CHECKING:  #381 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #381 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #381 (line in Coconut source)
        if not _coconut_match_check_1:  #382 (line in Coconut source)
            if TYPE_CHECKING:  #382 (line in Coconut source)
                _coconut_match_set_name_quotes = _coconut.unmatched  #382 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  #382 (line in Coconut source)
                quotes = _coconut.unmatched  #382 (line in Coconut source)
                text = _coconut.unmatched  #382 (line in Coconut source)
            if _coconut_match_args_len == 1:  #382 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #382 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Identifier if TYPE_CHECKING or _coconut_type(Identifier) is _coconut_type else _coconut_checkable(Identifier)):  #382 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Identifier, 'Identifier', 2)  # type: _coconut_matched_fields  #382 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #382 (line in Coconut source)
                        _coconut_match_set_name_quotes = _coconut_match_temp_6[0]  #382 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_6[1]  #382 (line in Coconut source)
                        if not _coconut_match_kwargs:  #382 (line in Coconut source)
                            _coconut_match_check_1 = True  #382 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #382 (line in Coconut source)
                        _coconut_match_check_1 = None  #382 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Identifier, 'Identifier', 2, ())  #382 (line in Coconut source)
            if _coconut_match_check_1:  #382 (line in Coconut source)
                quotes = _coconut_match_set_name_quotes  #382 (line in Coconut source)
                text = _coconut_match_set_name_text  #382 (line in Coconut source)
                if quotes == nothing and text.lower() in words:  #382 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(text)  #383 (line in Coconut source)
                else:  #382 (line in Coconut source)
                    _coconut_match_check_1 = False  #382 (line in Coconut source)

        if not _coconut_match_check_1:  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #385 (line in Coconut source)
            if _coconut_match_args_len == 1:  #385 (line in Coconut source)
                if not _coconut_match_kwargs:  #385 (line in Coconut source)
                    _coconut_match_check_1 = True  #385 (line in Coconut source)
            if _coconut_match_check_1:  #385 (line in Coconut source)

                return nothing  #385 (line in Coconut source)


        if not _coconut_match_check_1:  #381 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def test', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #381 (line in Coconut source)



    return test  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #378 (line in Coconut source)


@memoize(None)  #390 (line in Coconut source)
@_coconut_tco  #391 (line in Coconut source)
@_coconut_lazy_annotated  #391 (line in Coconut source)
def _kw(phrase: str) -> Parsec[str]:  #391 (line in Coconut source)
    """One or more keywords, in order."""  #392 (line in Coconut source)
    words = phrase.split()  #393 (line in Coconut source)
    each = [label(word, _tok(_word((word,)))) for word in words]  #394 (line in Coconut source)
    if len(each) == 1:  #395 (line in Coconut source)
        return each[0]  #395 (line in Coconut source)
    return _coconut_tail_call_of(label)(phrase, reduce((_coconut_op_U2a_U3e), each))  #395 (line in Coconut source)



_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #398 (line in Coconut source)
def _is(phrase: str, x: _coconut_typevar_A_5) -> Parsec[_coconut_typevar_A_5]:  #398 (line in Coconut source)
    return _coconut_tail_call_of(_kw(phrase).__fmap__)(const(x))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is)  #398 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def _one_of(phrases: T.Mapping[str, T.Any]) -> Parsec[T.Any]:  #401 (line in Coconut source)
    return _coconut_tail_call_of(choice)([_is(phrase, x) for phrase, x in phrases.items()])  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_one_of)  #401 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def _tried(phrases: T.Mapping[str, T.Any]) -> Parsec[T.Any]:  #405 (line in Coconut source)
    return _coconut_tail_call_of(choice)([try_(_is(phrase, x)) for phrase, x in phrases.items()])  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tried)  #405 (line in Coconut source)


@memoize(None)  #409 (line in Coconut source)
@_coconut_tco  #410 (line in Coconut source)
@_coconut_lazy_annotated  #410 (line in Coconut source)
def _sym(text: str) -> Parsec[str]:  #410 (line in Coconut source)
    @_coconut_tco  #411 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #411 (line in Coconut source)
    def test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #411 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #411 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #411 (line in Coconut source)

        if TYPE_CHECKING:  #411 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #411 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #411 (line in Coconut source)
        if not _coconut_match_check_2:  #412 (line in Coconut source)
            if _coconut_match_args_len == 1:  #412 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Symbol if TYPE_CHECKING or _coconut_type(Symbol) is _coconut_type else _coconut_checkable(Symbol)):  #412 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #412 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_8[0] == text):  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_2 = True  #412 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #412 (line in Coconut source)
                        _coconut_match_check_2 = None  #412 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Symbol, 'Symbol', 1, ())  #412 (line in Coconut source)
            if _coconut_match_check_2:  #412 (line in Coconut source)

                return _coconut_tail_call_of(Just)(text)  #412 (line in Coconut source)

        if not _coconut_match_check_2:  #413 (line in Coconut source)
            if TYPE_CHECKING:  #413 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #413 (line in Coconut source)
            if _coconut_match_args_len == 1:  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_2 = True  #413 (line in Coconut source)
            if _coconut_match_check_2:  #413 (line in Coconut source)

                return nothing  #413 (line in Coconut source)


        if not _coconut_match_check_2:  #411 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def test', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #411 (line in Coconut source)



    return _coconut_tail_call_of(label)(text, _tok(test))  #415 (line in Coconut source)



@memoize(256)  #418 (line in Coconut source)
@_coconut_tco  #419 (line in Coconut source)
@_coconut_lazy_annotated  #419 (line in Coconut source)
def _phrases(phrases: T.Tuple[str, ...]) -> Parsec[str]:  #419 (line in Coconut source)
    """Any of some phrases, which can start with the same words."""  #420 (line in Coconut source)
    return _coconut_tail_call_of(label)(", ".join(phrases), _tree(sorted((p.split() for p in phrases))))  #421 (line in Coconut source)



@_coconut_tco  #424 (line in Coconut source)
def _tree(phrases: T.List[T.List[str]]) -> Parsec[str]:  #424 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #425 (line in Coconut source)
            _branch(word, [p[1:] for p in phrases if p[0] == word])  #427 (line in Coconut source)
            for word in dict.fromkeys((p[0] for p in phrases))]  #428 (line in Coconut source)
        or [empty,])  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tree)  #424 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def _branch(word: str, tails: T.List[T.List[str]]) -> Parsec[str]:  #434 (line in Coconut source)
    _coconut_where_rest_0 = _tree([tail for tail in tails if tail]).__fmap__((_coconut_left_section(_coconut.operator.add, word + " ")))  #436 (line in Coconut source)


    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(_kw(word), ((_coconut_op_U3c_U7c_U3e)(_coconut_where_rest_0, pure(word)) if [] in tails else _coconut_where_rest_0))  #435 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_branch)  #434 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #439 (line in Coconut source)

@_coconut_tco  #439 (line in Coconut source)
def _parens(p: Parsec[_coconut_typevar_A_6]) -> Parsec[_coconut_typevar_A_6]:  #439 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))((_coconut_op_U2a_U3e)(_open, p), _close)  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parens)  #439 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #442 (line in Coconut source)

@_coconut_tco  #442 (line in Coconut source)
def _brackets(p: Parsec[_coconut_typevar_A_7]) -> Parsec[_coconut_typevar_A_7]:  #442 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))((_coconut_op_U2a_U3e)(_sym("["), p), _sym("]"))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_brackets)  #442 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #445 (line in Coconut source)

@_coconut_tco  #445 (line in Coconut source)
def _braces(p: Parsec[_coconut_typevar_A_8]) -> Parsec[_coconut_typevar_A_8]:  #445 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a))((_coconut_op_U2a_U3e)(_sym("{"), p), _sym("}"))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_braces)  #445 (line in Coconut source)


_open: Parsec[str] = _sym("(")  #448 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #448 (line in Coconut source)
_close: Parsec[str] = _sym(")")  #449 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #449 (line in Coconut source)
_comma: Parsec[str] = _sym(",")  #450 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #450 (line in Coconut source)
_semi: Parsec[str] = _sym(";")  #451 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #451 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #454 (line in Coconut source)

@_coconut_tco  #454 (line in Coconut source)
def _commas(p: Parsec[_coconut_typevar_A_9]) -> Parsec[T.List[_coconut_typevar_A_9]]:  #454 (line in Coconut source)
    return _coconut_tail_call_of(sepBy)(p, hidden(_comma))  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commas)  #454 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #457 (line in Coconut source)

@_coconut_tco  #457 (line in Coconut source)
def _commas1(p: Parsec[_coconut_typevar_A_10]) -> Parsec[T.List[_coconut_typevar_A_10]]:  #457 (line in Coconut source)
    return _coconut_tail_call_of(sepBy1)(p, hidden(_comma))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commas1)  #457 (line in Coconut source)


if TYPE_CHECKING:  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    def _string_parts(tok: Token) -> Maybe[(_coconut.typing.Tuple[str, str, str])]:  #460 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, SqlString, 'SqlString', 3)  # type: _coconut_matched_fields  #462 (line in Coconut source)
        if _coconut.isinstance(tok, SqlString):  #462 (line in Coconut source)
            start = _coconut.data_fields_tuple(_coconut.fields_of(SqlString)(tok))[0]  #462 (line in Coconut source)
            end = _coconut.data_fields_tuple(_coconut.fields_of(SqlString)(tok))[1]  #462 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(SqlString)(tok))[2]  #462 (line in Coconut source)
            return Just((start, end, text))  #462 (line in Coconut source)
        return nothing  #463 (line in Coconut source)


else:  #460 (line in Coconut source)
    @_coconut_tco  #460 (line in Coconut source)
    @_coconut_match_params('1 tok', {"tok": 'Token', "return": 'Maybe[(_coconut.typing.Tuple[str, str, str])]'})  #460 (line in Coconut source)
    def _string_parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #460 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #460 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #460 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #460 (line in Coconut source)
        if not _coconut_match_check_3:  #462 (line in Coconut source)
            if _coconut_match_args_len == 1:  #462 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #462 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SqlString if TYPE_CHECKING or _coconut_type(SqlString) is _coconut_type else _coconut_checkable(SqlString)):  #462 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, SqlString, 'SqlString', 3)  # type: _coconut_matched_fields  #462 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #462 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_10[0]  #462 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_10[1]  #462 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_10[2]  #462 (line in Coconut source)
                        if not _coconut_match_kwargs:  #462 (line in Coconut source)
                            _coconut_match_check_3 = True  #462 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #462 (line in Coconut source)
                        _coconut_match_check_3 = None  #462 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_9, SqlString, 'SqlString', 3, ())  #462 (line in Coconut source)
            if _coconut_match_check_3:  #462 (line in Coconut source)
                start = _coconut_match_set_name_start  #462 (line in Coconut source)
                end = _coconut_match_set_name_end  #462 (line in Coconut source)
                text = _coconut_match_set_name_text  #462 (line in Coconut source)

                return _coconut_tail_call_of(Just)((start, end, text))  #462 (line in Coconut source)

        if not _coconut_match_check_3:  #463 (line in Coconut source)
            if _coconut_match_args_len == 1:  #463 (line in Coconut source)
                if not _coconut_match_kwargs:  #463 (line in Coconut source)
                    _coconut_match_check_3 = True  #463 (line in Coconut source)
            if _coconut_match_check_3:  #463 (line in Coconut source)

                return nothing  #463 (line in Coconut source)



        if not _coconut_match_check_3:  #460 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _string_parts', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #460 (line in Coconut source)




if TYPE_CHECKING:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    def _plain_text(tok: Token) -> Maybe[str]:  #466 (line in Coconut source)

        _coconut_case_fields_1 = _coconut_match_fields(None, SqlString, 'SqlString', 3)  # type: _coconut_matched_fields  #468 (line in Coconut source)
        if _coconut.isinstance(tok, SqlString) and _coconut.bool():  #468 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(SqlString)(tok))[0]  #468 (line in Coconut source)
            assert _coconut_case_item_0 == "'"  #468 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(SqlString)(tok))[1]  #468 (line in Coconut source)
            assert _coconut_case_item_1 == "'"  #468 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(SqlString)(tok))[2]  #468 (line in Coconut source)
            return Just(text)  #468 (line in Coconut source)
        return nothing  #469 (line in Coconut source)


else:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    @_coconut_match_params('1 tok', {"tok": 'Token', "return": 'Maybe[str]'})  #466 (line in Coconut source)
    def _plain_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #466 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #466 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #466 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #466 (line in Coconut source)
        if not _coconut_match_check_4:  #468 (line in Coconut source)
            if _coconut_match_args_len == 1:  #468 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #468 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, SqlString if TYPE_CHECKING or _coconut_type(SqlString) is _coconut_type else _coconut_checkable(SqlString)):  #468 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, SqlString, 'SqlString', 3)  # type: _coconut_matched_fields  #468 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_12[0] == "'") and (_coconut_match_temp_12[1] == "'"):  #468 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_12[2]  #468 (line in Coconut source)
                        if not _coconut_match_kwargs:  #468 (line in Coconut source)
                            _coconut_match_check_4 = True  #468 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #468 (line in Coconut source)
                        _coconut_match_check_4 = None  #468 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_11, SqlString, 'SqlString', 3, ())  #468 (line in Coconut source)
            if _coconut_match_check_4:  #468 (line in Coconut source)
                text = _coconut_match_set_name_text  #468 (line in Coconut source)

                return _coconut_tail_call_of(Just)(text)  #468 (line in Coconut source)

        if not _coconut_match_check_4:  #469 (line in Coconut source)
            if _coconut_match_args_len == 1:  #469 (line in Coconut source)
                if not _coconut_match_kwargs:  #469 (line in Coconut source)
                    _coconut_match_check_4 = True  #469 (line in Coconut source)
            if _coconut_match_check_4:  #469 (line in Coconut source)

                return nothing  #469 (line in Coconut source)



        if not _coconut_match_check_4:  #466 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _plain_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_3)  #466 (line in Coconut source)




if TYPE_CHECKING:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    def _param(tok: Token) -> Maybe[str]:  #472 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, PrefixedVariable, 'PrefixedVariable', 2)  # type: _coconut_matched_fields  #474 (line in Coconut source)
        if _coconut.isinstance(tok, PrefixedVariable):  #474 (line in Coconut source)
            prefix = _coconut.data_fields_tuple(_coconut.fields_of(PrefixedVariable)(tok))[0]  #474 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(PrefixedVariable)(tok))[1]  #474 (line in Coconut source)
            return Just(prefix + text)  #474 (line in Coconut source)
        return nothing  #475 (line in Coconut source)


else:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    @_coconut_match_params('1 tok', {"tok": 'Token', "return": 'Maybe[str]'})  #472 (line in Coconut source)
    def _param(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #472 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #472 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #472 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #472 (line in Coconut source)
        if not _coconut_match_check_5:  #474 (line in Coconut source)
            if _coconut_match_args_len == 1:  #474 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #474 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, PrefixedVariable if TYPE_CHECKING or _coconut_type(PrefixedVariable) is _coconut_type else _coconut_checkable(PrefixedVariable)):  #474 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, PrefixedVariable, 'PrefixedVariable', 2)  # type: _coconut_matched_fields  #474 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #474 (line in Coconut source)
                        _coconut_match_set_name_prefix = _coconut_match_temp_14[0]  #474 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_14[1]  #474 (line in Coconut source)
                        if not _coconut_match_kwargs:  #474 (line in Coconut source)
                            _coconut_match_check_5 = True  #474 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #474 (line in Coconut source)
                        _coconut_match_check_5 = None  #474 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_13, PrefixedVariable, 'PrefixedVariable', 2, ())  #474 (line in Coconut source)
            if _coconut_match_check_5:  #474 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #474 (line in Coconut source)
                text = _coconut_match_set_name_text  #474 (line in Coconut source)

                return _coconut_tail_call_of(Just)(prefix + text)  #474 (line in Coconut source)

        if not _coconut_match_check_5:  #475 (line in Coconut source)
            if _coconut_match_args_len == 1:  #475 (line in Coconut source)
                if not _coconut_match_kwargs:  #475 (line in Coconut source)
                    _coconut_match_check_5 = True  #475 (line in Coconut source)
            if _coconut_match_check_5:  #475 (line in Coconut source)

                return nothing  #475 (line in Coconut source)



        if not _coconut_match_check_5:  #472 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _param', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_4)  #472 (line in Coconut source)




if TYPE_CHECKING:  #478 (line in Coconut source)
    @_coconut_tco  #478 (line in Coconut source)
    def _position(tok: Token) -> Maybe[int]:  #478 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, PositionalArgToken, 'PositionalArgToken', 1)  # type: _coconut_matched_fields  #480 (line in Coconut source)
        if _coconut.isinstance(tok, PositionalArgToken):  #480 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(PositionalArgToken)(tok))[0]  #480 (line in Coconut source)
            return Just(n)  #480 (line in Coconut source)
        return nothing  #481 (line in Coconut source)


else:  #478 (line in Coconut source)
    @_coconut_tco  #478 (line in Coconut source)
    @_coconut_match_params('1 tok', {"tok": 'Token', "return": 'Maybe[int]'})  #478 (line in Coconut source)
    def _position(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #478 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #478 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #478 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #478 (line in Coconut source)
        if not _coconut_match_check_6:  #480 (line in Coconut source)
            if _coconut_match_args_len == 1:  #480 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #480 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, PositionalArgToken if TYPE_CHECKING or _coconut_type(PositionalArgToken) is _coconut_type else _coconut_checkable(PositionalArgToken)):  #480 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, PositionalArgToken, 'PositionalArgToken', 1)  # type: _coconut_matched_fields  #480 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #480 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_16[0]  #480 (line in Coconut source)
                        if not _coconut_match_kwargs:  #480 (line in Coconut source)
                            _coconut_match_check_6 = True  #480 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #480 (line in Coconut source)
                        _coconut_match_check_6 = None  #480 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_15, PositionalArgToken, 'PositionalArgToken', 1, ())  #480 (line in Coconut source)
            if _coconut_match_check_6:  #480 (line in Coconut source)
                n = _coconut_match_set_name_n  #480 (line in Coconut source)

                return _coconut_tail_call_of(Just)(n)  #480 (line in Coconut source)

        if not _coconut_match_check_6:  #481 (line in Coconut source)
            if _coconut_match_args_len == 1:  #481 (line in Coconut source)
                if not _coconut_match_kwargs:  #481 (line in Coconut source)
                    _coconut_match_check_6 = True  #481 (line in Coconut source)
            if _coconut_match_check_6:  #481 (line in Coconut source)

                return nothing  #481 (line in Coconut source)



        if not _coconut_match_check_6:  #478 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _position', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_5)  #478 (line in Coconut source)




if TYPE_CHECKING:  #484 (line in Coconut source)
    @_coconut_tco  #484 (line in Coconut source)
    def _number_text(tok: Token) -> Maybe[str]:  #484 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, SqlNumber, 'SqlNumber', 1)  # type: _coconut_matched_fields  #486 (line in Coconut source)
        if _coconut.isinstance(tok, SqlNumber):  #486 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(SqlNumber)(tok))[0]  #486 (line in Coconut source)
            return Just(text)  #486 (line in Coconut source)
        return nothing  #487 (line in Coconut source)


else:  #484 (line in Coconut source)
    @_coconut_tco  #484 (line in Coconut source)
    @_coconut_match_params('1 tok', {"tok": 'Token', "return": 'Maybe[str]'})  #484 (line in Coconut source)
    def _number_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #484 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #484 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #484 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #484 (line in Coconut source)
        if not _coconut_match_check_7:  #486 (line in Coconut source)
            if _coconut_match_args_len == 1:  #486 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #486 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, SqlNumber if TYPE_CHECKING or _coconut_type(SqlNumber) is _coconut_type else _coconut_checkable(SqlNumber)):  #486 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, SqlNumber, 'SqlNumber', 1)  # type: _coconut_matched_fields  #486 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #486 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_18[0]  #486 (line in Coconut source)
                        if not _coconut_match_kwargs:  #486 (line in Coconut source)
                            _coconut_match_check_7 = True  #486 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #486 (line in Coconut source)
                        _coconut_match_check_7 = None  #486 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_17, SqlNumber, 'SqlNumber', 1, ())  #486 (line in Coconut source)
            if _coconut_match_check_7:  #486 (line in Coconut source)
                text = _coconut_match_set_name_text  #486 (line in Coconut source)

                return _coconut_tail_call_of(Just)(text)  #486 (line in Coconut source)

        if not _coconut_match_check_7:  #487 (line in Coconut source)
            if _coconut_match_args_len == 1:  #487 (line in Coconut source)
                if not _coconut_match_kwargs:  #487 (line in Coconut source)
                    _coconut_match_check_7 = True  #487 (line in Coconut source)
            if _coconut_match_check_7:  #487 (line in Coconut source)

                return nothing  #487 (line in Coconut source)



        if not _coconut_match_check_7:  #484 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _number_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_6)  #484 (line in Coconut source)




if TYPE_CHECKING:  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    def _whole(tok: Token) -> Maybe[int]:  #490 (line in Coconut source)

        _coconut_case_fields_5 = _coconut_match_fields(None, SqlNumber, 'SqlNumber', 1)  # type: _coconut_matched_fields  #492 (line in Coconut source)
        if _coconut.isinstance(tok, SqlNumber):  #492 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(SqlNumber)(tok))[0]  #492 (line in Coconut source)
            if text.isdecimal():  #492 (line in Coconut source)
                return Just(int(text))  #492 (line in Coconut source)
        return nothing  #493 (line in Coconut source)


else:  #490 (line in Coconut source)
    @_coconut_tco  #490 (line in Coconut source)
    @_coconut_match_params('1 tok', {"tok": 'Token', "return": 'Maybe[int]'})  #490 (line in Coconut source)
    def _whole(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #490 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #490 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #490 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #490 (line in Coconut source)
        if not _coconut_match_check_8:  #492 (line in Coconut source)
            if _coconut_match_args_len == 1:  #492 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #492 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, SqlNumber if TYPE_CHECKING or _coconut_type(SqlNumber) is _coconut_type else _coconut_checkable(SqlNumber)):  #492 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, SqlNumber, 'SqlNumber', 1)  # type: _coconut_matched_fields  #492 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #492 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_20[0]  #492 (line in Coconut source)
                        if not _coconut_match_kwargs:  #492 (line in Coconut source)
                            _coconut_match_check_8 = True  #492 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #492 (line in Coconut source)
                        _coconut_match_check_8 = None  #492 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_19, SqlNumber, 'SqlNumber', 1, ())  #492 (line in Coconut source)
            if _coconut_match_check_8:  #492 (line in Coconut source)
                text = _coconut_match_set_name_text  #492 (line in Coconut source)
                if text.isdecimal():  #492 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(int(text))  #492 (line in Coconut source)
                else:  #492 (line in Coconut source)
                    _coconut_match_check_8 = False  #492 (line in Coconut source)

        if not _coconut_match_check_8:  #493 (line in Coconut source)
            if _coconut_match_args_len == 1:  #493 (line in Coconut source)
                if not _coconut_match_kwargs:  #493 (line in Coconut source)
                    _coconut_match_check_8 = True  #493 (line in Coconut source)
            if _coconut_match_check_8:  #493 (line in Coconut source)

                return nothing  #493 (line in Coconut source)



        if not _coconut_match_check_8:  #490 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _whole', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_7)  #490 (line in Coconut source)




_plain_string: Parsec[str] = label("string literal", _tok(_plain_text))  #496 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #496 (line in Coconut source)
_host_param: Parsec[str] = label("host param", _tok(_param))  #497 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #497 (line in Coconut source)
_natural: Parsec[int] = label("natural number", _tok(_whole))  #498 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #498 (line in Coconut source)
_coconut_where__sign_0 = (_coconut_op_U3c_U7c_U3e)(_sym("+").__fmap__(const(1)), _sym("-").__fmap__(const(-1)))  #500 (line in Coconut source)


# Names:


_integer: Parsec[int] = _made((_coconut.operator.mul), option(1, _coconut_where__sign_0), _natural)  #499 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #499 (line in Coconut source)

@memoize(64)  #506 (line in Coconut source)
@_coconut_tco  #507 (line in Coconut source)
@_coconut_lazy_annotated  #507 (line in Coconut source)
def _name_except(keywords: T.Tuple[str, ...]) -> Parsec[Name]:  #507 (line in Coconut source)
    reserved = frozenset(keywords)  #508 (line in Coconut source)

    @_coconut_tco  #510 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #510 (line in Coconut source)
    def test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #510 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #510 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #510 (line in Coconut source)

        if TYPE_CHECKING:  #510 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #510 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #510 (line in Coconut source)
        if not _coconut_match_check_9:  #511 (line in Coconut source)
            if TYPE_CHECKING:  #511 (line in Coconut source)
                _coconut_match_set_name_quotes = _coconut.unmatched  #511 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  #511 (line in Coconut source)
                quotes = _coconut.unmatched  #511 (line in Coconut source)
                text = _coconut.unmatched  #511 (line in Coconut source)
            if _coconut_match_args_len == 1:  #511 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #511 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Identifier if TYPE_CHECKING or _coconut_type(  #511 (line in Coconut source)
                    Identifier) is _coconut_type else _coconut_checkable(Identifier)):  #512 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Identifier, 'Identifier', 2)  # type: _coconut_matched_fields  #511 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #511 (line in Coconut source)
                        _coconut_match_set_name_quotes = _coconut_match_temp_22[0]  #511 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_22[1]  #511 (line in Coconut source)
                        if not _coconut_match_kwargs:  #511 (line in Coconut source)
                            _coconut_match_check_9 = True  #511 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #511 (line in Coconut source)
                        _coconut_match_check_9 = None  #511 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_21, Identifier, 'Identifier', 2, ())  #511 (line in Coconut source)
            if _coconut_match_check_9:  #511 (line in Coconut source)
                quotes = _coconut_match_set_name_quotes  #511 (line in Coconut source)
                text = _coconut_match_set_name_text  #511 (line in Coconut source)
                if quotes != nothing or text.lower() not in reserved:  #513 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(Name(quotes, text))  #515 (line in Coconut source)
                else:  #513 (line in Coconut source)
                    _coconut_match_check_9 = False  #511 (line in Coconut source)

        if not _coconut_match_check_9:  #517 (line in Coconut source)
            if TYPE_CHECKING:  #517 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #517 (line in Coconut source)
            if _coconut_match_args_len == 1:  #517 (line in Coconut source)
                if not _coconut_match_kwargs:  #517 (line in Coconut source)
                    _coconut_match_check_9 = True  #517 (line in Coconut source)
            if _coconut_match_check_9:  #517 (line in Coconut source)

                return nothing  #517 (line in Coconut source)


        if not _coconut_match_check_9:  #510 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def test', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_8)  #510 (line in Coconut source)



    return _coconut_tail_call_of(_tok)(test)  #519 (line in Coconut source)



_any_name: Parsec[Name] = _asked(lambda d: _name_except(tuple(d.diKeywords))).__bind__(ident)  #522 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #522 (line in Coconut source)


@memoize(None)  #525 (line in Coconut source)
@_coconut_tco  #526 (line in Coconut source)
@_coconut_lazy_annotated  #526 (line in Coconut source)
def _name(what: str) -> Parsec[Name]:  #526 (line in Coconut source)
    return _coconut_tail_call_of(label)(what, _any_name)  #526 (line in Coconut source)



@memoize(None)  #529 (line in Coconut source)
@_coconut_tco  #530 (line in Coconut source)
@_coconut_lazy_annotated  #530 (line in Coconut source)
def _names(what: str) -> Parsec[_Names]:  #530 (line in Coconut source)
    return _coconut_tail_call_of(label)(  #531 (line in Coconut source)
        what,  #532 (line in Coconut source)
        _made(  #533 (line in Coconut source)
            lambda first, rest: [first, *rest],  #534 (line in Coconut source)
            _name(what),  #535 (line in Coconut source)
            many(hidden(try_((_coconut_op_U2a_U3e)(_sym("."), _name(what)))))))  #536 (line in Coconut source)



@_coconut_tco  #541 (line in Coconut source)
def _columns(what: str="column name") -> Parsec[_Names]:  #541 (line in Coconut source)
    return _coconut_tail_call_of(_parens)(_commas1(_name(what)))  #542 (line in Coconut source)


# (these are defined further down, but used from here on)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #541 (line in Coconut source)


_expr: Parsec[ScalarExpr] = lazy(lambda: _scalar_expr)  #546 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #546 (line in Coconut source)
_expr_without_and: Parsec[ScalarExpr] = lazy(lambda: _scalar_expr_b)  #547 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #547 (line in Coconut source)
_query: Parsec[QueryExpr] = lazy(lambda: _query_expr)  #548 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #548 (line in Coconut source)
_query_without_parens: Parsec[QueryExpr] = lazy(lambda: _bare_query_expr)  #549 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #549 (line in Coconut source)


# Types:


_time_zone: Parsec[bool] = _one_of({"with time zone": True, "without time zone": False})  #555 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #555 (line in Coconut source)
_char_set: Parsec[_Names] = (_coconut_op_U2a_U3e)(_kw("character set"), _names("character set name"))  #556 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #556 (line in Coconut source)
_collation: Parsec[_Names] = (_coconut_op_U2a_U3e)(_kw("collate"), _names("collation name"))  #557 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #557 (line in Coconut source)

_length_multiplier: Parsec[T.Any] = _one_of(  #559 (line in Coconut source)
    {"k": PrecK(), "m": PrecM(), "g": PrecG(), "t": PrecT(), "p": PrecP()})  #560 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #559 (line in Coconut source)
_length_units: Parsec[T.Any] = _one_of({  #562 (line in Coconut source)
        "characters": PrecCharacters(),  #564 (line in Coconut source)
        "char": PrecCharacters(),  #565 (line in Coconut source)
        "octets": PrecOctets(),  #566 (line in Coconut source)
        "byte": PrecOctets()})  #567 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #562 (line in Coconut source)

_interval_field: Parsec[Itf] = _made(  #571 (line in Coconut source)
    Itf,  #572 (line in Coconut source)
    label(  #573 (line in Coconut source)
        "datetime field",  #574 (line in Coconut source)
        choice(map(_kw, ("year", "month", "day", "hour", "minute", "second")))),  #575 (line in Coconut source)
    optional(_parens(_made((_coconut_comma_op), _natural, optional((_coconut_op_U2a_U3e)(_comma, _natural))))))  #577 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #571 (line in Coconut source)

_interval: Parsec[(_coconut.typing.Tuple[Itf, Maybe[Itf]])] = _made(  #580 (line in Coconut source)
    (_coconut_comma_op), _interval_field, optional((_coconut_op_U2a_U3e)(_kw("to"), _interval_field)))  #581 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #580 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def _time_or_char(names: _Names, length: Maybe[int]) -> Parsec[AnyTypeName]:  #585 (line in Coconut source)
    """A type's time zone, or its characters and collation."""  #586 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #587 (line in Coconut source)
        _time_zone.__fmap__(_coconut_partial(TimeTypeName, names, length)),  #588 (line in Coconut source)
        _made(_coconut_partial(CharTypeName, names, length), _char_set, option([], _collation)),  #589 (line in Coconut source)
        _collation.__fmap__(_coconut_partial(CharTypeName, names, length, []))])  #590 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time_or_char)  #585 (line in Coconut source)


@do  #594 (line in Coconut source)
@_coconut_lazy_annotated  #595 (line in Coconut source)
async def _type_in_parens(names: _Names, natural: Parsec[int]) -> Parsec[AnyTypeName]:  #595 (line in Coconut source)
    n = await natural  #596 (line in Coconut source)
    return choice([(_coconut_op_U2a_U3e)(  #597 (line in Coconut source)
        _close, hidden((_coconut_op_U3c_U7c_U3e)(  #598 (line in Coconut source)
            _time_or_char(names, Just(n)), pure(PrecTypeName(names, n)))))  #599 (line in Coconut source)
        , (_coconut_op_U3c_U2a)(  #600 (line in Coconut source)
        hidden(  #601 (line in Coconut source)
            choice([(_coconut_op_U2a_U3e)(  #602 (line in Coconut source)
                _comma, natural.__fmap__(_coconut_partial(PrecScaleTypeName, names, n))),  #603 (line in Coconut source)
                _made(  #604 (line in Coconut source)
                    _coconut_partial(PrecLengthTypeName, names, n),  #605 (line in Coconut source)
                    _length_multiplier.__fmap__(Just),  #606 (line in Coconut source)
                    optional(_length_units)),  #607 (line in Coconut source)
                _length_units.__fmap__(  #609 (line in Coconut source)
                    lambda units: PrecLengthTypeName(names, n, nothing, Just(units)))])),  #610 (line in Coconut source)
        _close)])  #614 (line in Coconut source)



@_coconut_tco  #618 (line in Coconut source)
def _named_type(natural: Parsec[int]) -> Parsec[AnyTypeName]:  #618 (line in Coconut source)
    _coconut_where_special_0 = _asked(lambda d: _phrases(tuple(d.diSpecialTypeNames))).__bind__(  #626 (line in Coconut source)
        lambda p: p.__fmap__(lambda name: [Name(nothing, name),]))  #627 (line in Coconut source)


    return _coconut_tail_call_of(((_coconut_op_U3c_U7c_U3e)(_coconut_where_special_0, _names("type name"))).__bind__)(  #619 (line in Coconut source)
        lambda names: choice([(_coconut_op_U2a_U3e)(  #620 (line in Coconut source)
            hidden(_open), lazy(lambda: _type_in_parens(names, natural))),  #621 (line in Coconut source)
            hidden(_time_or_char(names, nothing)),  #622 (line in Coconut source)
            pure(TypeName(names))]))  #623 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named_type)  #618 (line in Coconut source)


_type_suffix: Parsec[_coconut.typing.Callable[[AnyTypeName], AnyTypeName]] = ((_coconut_op_U3c_U7c_U3e)(  #631 (line in Coconut source)
    _is("multiset", MultisetTypeName), ((_coconut_op_U2a_U3e)(  #632 (line in Coconut source)
        _kw("array"), optional(_brackets(_natural)).__fmap__(  #634 (line in Coconut source)
            lambda size: _coconut_complex_partial(ArrayTypeName, {1: size}, 2, ()))))))  #635 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #631 (line in Coconut source)


def _field(name: Name, typ: AnyTypeName) -> (_coconut.typing.Tuple[Name, AnyTypeName]):  #641 (line in Coconut source)
    return (name, typ)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #641 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def _type_with(natural: Parsec[int]) -> Parsec[AnyTypeName]:  #644 (line in Coconut source)
    return _coconut_tail_call_of(label)(  #645 (line in Coconut source)
        "typename",  #646 (line in Coconut source)
        _made(  #647 (line in Coconut source)
            lambda typ, suffixes: reduce(lambda t, f: f(t), suffixes, typ),  #648 (line in Coconut source)
            choice([(_coconut_op_U2a_U3e)(  #649 (line in Coconut source)
                hidden(_kw("row")), _parens(  #650 (line in Coconut source)
                    _commas1(_made(_field, _name("type name"), lazy(lambda: _type)))  #651 (line in Coconut source)
                ).__fmap__(RowTypeName)), (_coconut_op_U2a_U3e)(  #652 (line in Coconut source)
                hidden(_kw("interval")), _interval.__fmap__(  #653 (line in Coconut source)
                    lambda fields: IntervalTypeName(*fields))),  #654 (line in Coconut source)
                _named_type(natural)]),  #656 (line in Coconut source)
            many(hidden(_type_suffix))))  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_with)  #644 (line in Coconut source)


_type: Parsec[AnyTypeName] = _type_with(_natural)  #663 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #663 (line in Coconut source)


# Expressions that start with a keyword or a symbol:


if TYPE_CHECKING:  #669 (line in Coconut source)
    _coconut_lambda_0 = (  #673 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #672 (line in Coconut source)
                many(_plain_string).__fmap__(  #673 (line in Coconut source)
                    lambda more: StringLit(start, end, "".join([text, *more])))  #674 (line in Coconut source)
                if (start, end) == ("'", "'")  #676 (line in Coconut source)
                else pure(StringLit(start, end, text)))) for  #677 (line in Coconut source)
            [start, end, text] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #672 (line in Coconut source)
else:  #669 (line in Coconut source)
    @_coconut_tco  #669 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #669 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #669 (line in Coconut source)
        if TYPE_CHECKING:  #669 (line in Coconut source)
            _coconut_match_set_name_start = _coconut.unmatched  #669 (line in Coconut source)
            _coconut_match_set_name_end = _coconut.unmatched  #669 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #669 (line in Coconut source)
            start = _coconut.unmatched  #669 (line in Coconut source)
            end = _coconut.unmatched  #669 (line in Coconut source)
            text = _coconut.unmatched  #669 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #669 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #669 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #669 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((start, end, text))', _coconut_match_args, _coconut_match_kwargs)  #669 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_args[0]  #669 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 3)):  #669 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((start, end, text))', _coconut_match_args, _coconut_match_kwargs)  #669 (line in Coconut source)
        _coconut_match_set_name_start = _coconut_match_temp_23[0]  #669 (line in Coconut source)
        _coconut_match_set_name_end = _coconut_match_temp_23[1]  #669 (line in Coconut source)
        _coconut_match_set_name_text = _coconut_match_temp_23[2]  #669 (line in Coconut source)
        if _coconut_match_kwargs:  #669 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((start, end, text))', _coconut_match_args, _coconut_match_kwargs)  #669 (line in Coconut source)
        start = _coconut_match_set_name_start  #669 (line in Coconut source)
        end = _coconut_match_set_name_end  #669 (line in Coconut source)
        text = _coconut_match_set_name_text  #669 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #669 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((start, end, text))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #669 (line in Coconut source)
        if (start, end) == ("'", "'"):  #676 (line in Coconut source)
            return _coconut_tail_call_of(many(_plain_string).__fmap__)(  #673 (line in Coconut source)
                            lambda more: StringLit(start, end, "".join([text, *more])))  #674 (line in Coconut source)
        return _coconut_tail_call_of(pure)(StringLit(start, end, text))  #677 (line in Coconut source)

_literal: Parsec[ScalarExpr] = ((_coconut_op_U3c_U7c_U3e)(  #669 (line in Coconut source)
    label("number", _tok(_number_text)).__fmap__(NumLit),  #670 (line in Coconut source)
    label("string literal", _tok(_string_parts)).__bind__(  #671 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([((  #672 (line in Coconut source)
            many(_plain_string).__fmap__(  #673 (line in Coconut source)
                lambda more: StringLit(start, end, "".join([text, *more])))  #674 (line in Coconut source)
            if (start, end) == ("'", "'")  #676 (line in Coconut source)
            else pure(StringLit(start, end, text)))) for  #677 (line in Coconut source)
        [start, end, text] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))))  #672 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #669 (line in Coconut source)

_star: Parsec[ScalarExpr] = hidden((_coconut_op_U3c_U7c_U3e)(  #682 (line in Coconut source)
    _sym("*").__fmap__(const(Star())),  #683 (line in Coconut source)
    try_(((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)(_names("qualified star"), _sym(".")), _sym("*"))).__fmap__(QStar))))  #684 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #682 (line in Coconut source)

_expr_or_star: Parsec[ScalarExpr] = (_coconut_op_U3c_U7c_U3e)(_star, _expr)  #687 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #687 (line in Coconut source)

_parameter: Parsec[ScalarExpr] = choice([  #689 (line in Coconut source)
    label("question mark", _sym("?")).__fmap__(const(Parameter())),  #690 (line in Coconut source)
    _made(HostParameter, _host_param, _maybe((_coconut_op_U2a_U3e)(_kw("indicator"), _host_param))),  #691 (line in Coconut source)
    label("positional arg", _tok(_position)).__fmap__(PositionalArg)])  #692 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #689 (line in Coconut source)

_in_parens: Parsec[ScalarExpr] = _parens((_coconut_op_U3c_U7c_U3e)(  #695 (line in Coconut source)
    _query_without_parens.__fmap__(_coconut_partial(SubQueryExpr, SqSq())),  #696 (line in Coconut source)
    _commas1(_expr).__fmap__(  #697 (line in Coconut source)
        lambda args: (  #698 (line in Coconut source)
            Parens(args[0]) if len(args) == 1  #699 (line in Coconut source)
            else SpecialOp([Name(nothing, "rowctor"),], args)))))  #700 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #695 (line in Coconut source)

_case: Parsec[ScalarExpr] = _made(  #705 (line in Coconut source)
    Case, (_coconut_op_U2a_U3e)(  #706 (line in Coconut source)
    _kw("case"), optional(_expr)),  #707 (line in Coconut source)
    some(  #708 (line in Coconut source)
        _made((_coconut_comma_op), (_coconut_op_U2a_U3e)(_kw("when"), _commas1(_expr)), (_coconut_op_U2a_U3e)(_kw("then"), _expr)))  #709 (line in Coconut source)
    , (_coconut_op_U3c_U2a)(  #710 (line in Coconut source)
    optional((_coconut_op_U2a_U3e)(_kw("else"), _expr)), _kw("end")))  #711 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #705 (line in Coconut source)

_cast: Parsec[ScalarExpr] = (_coconut_op_U2a_U3e)(_kw("cast"), _parens(  #714 (line in Coconut source)
    _made(Cast, (_coconut_op_U3c_U2a)(_expr, _kw("as")), _type)))  #715 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #714 (line in Coconut source)

_convert: Parsec[ScalarExpr] = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(_only_if(((lambda _coconut_obj: _coconut_obj.diConvertFunction) if TYPE_CHECKING else _coconut.operator.attrgetter("diConvertFunction"))), _kw("convert")), _parens(  #718 (line in Coconut source)
    _made(Convert, _type, (_coconut_op_U2a_U3e)(_comma, _expr), optional((_coconut_op_U2a_U3e)(_comma, _natural)))))  #719 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #718 (line in Coconut source)

_subquery: Parsec[ScalarExpr] = _made(  #722 (line in Coconut source)
    SubQueryExpr,  #723 (line in Coconut source)
    _one_of({"exists": SqExists(), "unique": SqUnique()}),  #724 (line in Coconut source)
    _parens(_query))  #725 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #722 (line in Coconut source)

_array: Parsec[ScalarExpr] = (_coconut_op_U2a_U3e)(_kw("array"), ((_coconut_op_U3c_U7c_U3e)(  #728 (line in Coconut source)
    _parens(_query).__fmap__(ArrayCtor),  #729 (line in Coconut source)
    _brackets(_commas(_expr)).__fmap__(_coconut_partial(Array, Iden([Name(nothing, "array"),]))))))  #730 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #728 (line in Coconut source)

_multiset: Parsec[ScalarExpr] = ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U2a_U3e)(  #733 (line in Coconut source)
    _kw("multiset"), ((_coconut_op_U3c_U7c_U3e)(  #734 (line in Coconut source)
        _parens(_query).__fmap__(MultisetQueryCtor),  #735 (line in Coconut source)
        _brackets(_commas(_expr)).__fmap__(MultisetCtor)))), ((_coconut_op_U2a_U3e)(  #736 (line in Coconut source)
    _kw("table"), _parens(_query).__fmap__(MultisetQueryCtor)))))  #738 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #733 (line in Coconut source)

_next_value: Parsec[ScalarExpr] = (_coconut_op_U2a_U3e)(_kw("next value for"), _names(  #741 (line in Coconut source)
    "sequence generator name"  #742 (line in Coconut source)
    ).__fmap__(NextValueFor))  #743 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #741 (line in Coconut source)


@do  #746 (line in Coconut source)
@_coconut_lazy_annotated  #747 (line in Coconut source)
async def _interval_after() -> Parsec[ScalarExpr]:  #747 (line in Coconut source)
    sign = await _maybe((_coconut_op_U3c_U7c_U3e)(  #748 (line in Coconut source)
        _sym("+").__fmap__(const(Plus())), _sym("-").__fmap__(const(Minus()))))  #749 (line in Coconut source)
    text = await _plain_string  #751 (line in Coconut source)
    fields = await _maybe(_interval)  #752 (line in Coconut source)
    _coconut_case_match_to_0 = fields  #753 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #754 (line in Coconut source)
    if TYPE_CHECKING:  #754 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #754 (line in Coconut source)
        _coconut_match_set_name_start = _coconut.unmatched  #754 (line in Coconut source)
        _coconut_match_set_name_end = _coconut.unmatched  #754 (line in Coconut source)
        start = _coconut.unmatched  #754 (line in Coconut source)
        end = _coconut.unmatched  #754 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #754 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #754 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #754 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_temp_24[0]  #754 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 2):  #754 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_25[0]  #754 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_25[1]  #754 (line in Coconut source)
                _coconut_case_match_check_0 = True  #754 (line in Coconut source)
    if _coconut_case_match_check_0:  #754 (line in Coconut source)
        start = _coconut_match_set_name_start  #754 (line in Coconut source)
        end = _coconut_match_set_name_end  #754 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #754 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((start, end))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #754 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #754 (line in Coconut source)
        return pure(IntervalLit(sign, text, start, end))  #755 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #756 (line in Coconut source)
        if TYPE_CHECKING:  #756 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #756 (line in Coconut source)
        _coconut_case_match_check_0 = True  #756 (line in Coconut source)
        if _coconut_case_match_check_0 and not (sign == nothing):  #756 (line in Coconut source)
            _coconut_case_match_check_0 = False  #756 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #756 (line in Coconut source)
            if TYPE_CHECKING:  #756 (line in Coconut source)
                assert sign == nothing  #756 (line in Coconut source)
            return pure(TypedLit(TypeName([Name(nothing, "interval"),]), text))  #757 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #758 (line in Coconut source)
        return _failing("cannot use sign without interval qualifier")  #759 (line in Coconut source)



_interval_lit: Parsec[ScalarExpr] = label(  #762 (line in Coconut source)
    "interval literal", try_((_coconut_op_U2a_U3e)(_kw("interval"), _interval_after())))  #763 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #762 (line in Coconut source)


# Functions that have keywords between their arguments:


@_coconut_tco  #770 (line in Coconut source)
def _after(word: str) -> Parsec[(_coconut.typing.Tuple[str, ScalarExpr])]:  #770 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(_kw(word), _expr.__fmap__(lambda x: (word, x)))  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #770 (line in Coconut source)


@do  #774 (line in Coconut source)
@_coconut_lazy_annotated  #775 (line in Coconut source)
async def _special_args(name: str, words: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, bool])]) -> Parsec[ScalarExpr]:  #775 (line in Coconut source)
    """The first argument, and those after each word (which can be left out if its bool is False)."""  #776 (line in Coconut source)
    first = await ((_coconut_op_U2a_U3e)(_open, _expr))  #777 (line in Coconut source)
    _coconut_case_match_to_1 = first  #778 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #779 (line in Coconut source)
    if TYPE_CHECKING:  #779 (line in Coconut source)
        _coconut_match_set_name_quotes = _coconut.unmatched  #779 (line in Coconut source)
        _coconut_match_set_name_text = _coconut.unmatched  #779 (line in Coconut source)
        quotes = _coconut.unmatched  #779 (line in Coconut source)
        text = _coconut.unmatched  #779 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Iden if TYPE_CHECKING or _coconut_type(Iden) is _coconut_type else _coconut_checkable(Iden)):  #779 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_1, Iden, 'Iden', 1)  # type: _coconut_matched_fields  #779 (line in Coconut source)
        if _coconut_match_temp_26 is not None:  #779 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_temp_26[0]  #779 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list) or _coconut.isinstance(_coconut_match_temp_27, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_27, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_27) == 1):  #779 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_temp_27[0]  #779 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Name if TYPE_CHECKING or _coconut_type(Name) is _coconut_type else _coconut_checkable(Name)):  #779 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Name, 'Name', 2)  # type: _coconut_matched_fields  #779 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #779 (line in Coconut source)
                        _coconut_match_set_name_quotes = _coconut_match_temp_29[0]  #779 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_29[1]  #779 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #779 (line in Coconut source)
    if _coconut_case_match_check_1:  #779 (line in Coconut source)
        quotes = _coconut_match_set_name_quotes  #779 (line in Coconut source)
        text = _coconut_match_set_name_text  #779 (line in Coconut source)
    if _coconut_case_match_check_1 and not ((  #779 (line in Coconut source)
        quotes == nothing and text.lower() == words[0][0])):  #780 (line in Coconut source)
        _coconut_case_match_check_1 = False  #779 (line in Coconut source)

    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_27, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_27, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_27, _coconut.str_like_types)):  #779 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Iden([Name(quotes, text)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #779 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #779 (line in Coconut source)
        if TYPE_CHECKING:  #779 (line in Coconut source)
            assert (quotes == nothing and text.lower() == words[0][0])  #780 (line in Coconut source)
        return _failing(f"unexpected {text}")  #782 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #783 (line in Coconut source)
        pass  #784 (line in Coconut source)
    given: Parsec[_coconut.typing.Sequence[Maybe[(_coconut.typing.Tuple[str, ScalarExpr])]]] = sequenceA([  #785 (line in Coconut source)
        _after(word).__fmap__(Just) if needed else optional(try_(_after(word)))  #786 (line in Coconut source)
        for word, needed in words])  #787 (line in Coconut source)
    args = await ((_coconut_op_U3c_U2a)(given, _close))  #789 (line in Coconut source)
    return pure(SpecialOpK([Name(nothing, name),], Just(first), list(catMaybes(args))))  #790 (line in Coconut source)



_trim: Parsec[ScalarExpr] = (_coconut_op_U2a_U3e)(_kw("trim"), _parens(  #793 (line in Coconut source)
    _made(  #794 (line in Coconut source)
        lambda sides, chars, arg: SpecialOpK(  #795 (line in Coconut source)
            [Name(nothing, "trim"),],  #796 (line in Coconut source)
            nothing,  #797 (line in Coconut source)
            [(sides, StringLit("'", "'", chars)), ("from", arg)]),  #798 (line in Coconut source)
        option("both", _one_of({s: s for s in ("leading", "trailing", "both")})),  #800 (line in Coconut source)
        option(" ", _plain_string), (_coconut_op_U2a_U3e)(  #801 (line in Coconut source)
        _kw("from"), _expr))))  #802 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #793 (line in Coconut source)

_SPECIAL_WORDS: T.Dict[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, bool])]] = {  #806 (line in Coconut source)
    "extract": [("from", True),],  #807 (line in Coconut source)
    "position": [("in", True),],  #808 (line in Coconut source)
    "substring": [("from", False), ("for", False)],  #809 (line in Coconut source)
    "convert": [("using", True),],  #810 (line in Coconut source)
    "translate": [("using", True),],  #811 (line in Coconut source)
    "overlay": [("placing", True), ("from", True), ("for", False)]}  #812 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #806 (line in Coconut source)

_special_ops: T.Dict[str, Parsec[ScalarExpr]] = {**{  #815 (line in Coconut source)
        name: try_((_coconut_op_U2a_U3e)(_kw(name), _special_args(name, words)))  #817 (line in Coconut source)
        for name, words in _SPECIAL_WORDS.items()},  #818 (line in Coconut source)
    "trim": try_(_trim)}  #820 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #815 (line in Coconut source)


# Names, functions, and literals with a type before them:


_filter: Parsec[ScalarExpr] = (_coconut_op_U2a_U3e)(_kw("filter"), _parens((_coconut_op_U2a_U3e)(_kw("where"), _expr)))  #827 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #827 (line in Coconut source)

_duplicates: Parsec[SetQuantifier] = _one_of({"all": All(), "distinct": Distinct()})  #829 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #829 (line in Coconut source)

_order_by: Parsec[T.List[SortSpec]] = label(  #831 (line in Coconut source)
    "order by", (_coconut_op_U2a_U3e)(  #832 (line in Coconut source)
    _kw("order by"), _commas1(  #833 (line in Coconut source)
        _made(  #834 (line in Coconut source)
            SortSpec,  #835 (line in Coconut source)
            _expr,  #836 (line in Coconut source)
            _or(DirDefault(), _one_of({"asc": Asc(), "desc": Desc()})),  #837 (line in Coconut source)
            _or(  #838 (line in Coconut source)
                NullsOrderDefault(), (_coconut_op_U2a_U3e)(  #839 (line in Coconut source)
                _kw("nulls"), _one_of({"first": NullsFirst(), "last": NullsLast()})))))))  #840 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #831 (line in Coconut source)


@_coconut_tco  #847 (line in Coconut source)
def _frame_limit(distance: Parsec[ScalarExpr]) -> Parsec[T.Any]:  #847 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #848 (line in Coconut source)
        _is("current row", Current()), (_coconut_op_U2a_U3e)(  #849 (line in Coconut source)
        _kw("unbounded"), _one_of(  #850 (line in Coconut source)
            {"preceding": UnboundedPreceding(), "following": UnboundedFollowing()})),  #851 (line in Coconut source)
        _made(  #853 (line in Coconut source)
            lambda x, direction: direction(x),  #854 (line in Coconut source)
            distance,  #855 (line in Coconut source)
            _one_of({"preceding": Preceding, "following": Following}))])  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_frame_limit)  #847 (line in Coconut source)


_frame: Parsec[T.Any] = label(  #861 (line in Coconut source)
    "frame clause",  #862 (line in Coconut source)
    _one_of({"rows": FrameRows(), "range": FrameRange()}).__bind__(  #863 (line in Coconut source)
        lambda rows: ((_coconut_op_U3c_U7c_U3e)(  #864 (line in Coconut source)
            _made(  #865 (line in Coconut source)
                _coconut_partial(FrameBetween, rows), (_coconut_op_U2a_U3e)(  #866 (line in Coconut source)
                _kw("between"), _frame_limit(_expr_without_and)), (_coconut_op_U2a_U3e)(  #867 (line in Coconut source)
                _kw("and"), _frame_limit(_expr_without_and))),  #868 (line in Coconut source)
            _frame_limit(_expr).__fmap__(_coconut_partial(FrameFrom, rows))))))  #870 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #861 (line in Coconut source)

_window: Parsec[T.Any] = (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(_kw("over"), _open), _made(  #875 (line in Coconut source)
    (_coconut_comma_op),  #876 (line in Coconut source)
    option(  #877 (line in Coconut source)
        [], label("partition by", (_coconut_op_U2a_U3e)(_kw("partition by"), _commas1(_expr)))),  #878 (line in Coconut source)
    option([], _order_by), (_coconut_op_U3c_U2a)(  #880 (line in Coconut source)
    optional(_frame), _close)))  #881 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #875 (line in Coconut source)

_within_group: Parsec[T.List[SortSpec]] = (_coconut_op_U2a_U3e)(_kw("within group"), _parens(_order_by))  #884 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #884 (line in Coconut source)


def _after_args(func: _Names, args: T.List[ScalarExpr]) -> T.List[Parsec[ScalarExpr]]:  #887 (line in Coconut source)
    return [_window.__fmap__(lambda parts: WindowApp(func, args, *parts)),  #888 (line in Coconut source)
        _within_group.__fmap__(_coconut_partial(AggregateAppGroup, func, args))]  #889 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_args)  #887 (line in Coconut source)


@_coconut_tco  #893 (line in Coconut source)
def _args(func: _Names) -> Parsec[ScalarExpr]:  #893 (line in Coconut source)
    """The rest of a call of func, after its parenthesis."""  #894 (line in Coconut source)
    return _coconut_tail_call_of(choice)(  #895 (line in Coconut source)
        [hidden(_duplicates).__bind__(  #896 (line in Coconut source)
            lambda quantifier: _made(  #897 (line in Coconut source)
                _coconut_partial(AggregateApp, func, quantifier),  #898 (line in Coconut source)
                _commas1(_expr_or_star), (_coconut_op_U3c_U2a)(  #899 (line in Coconut source)
                _or([], _order_by), _close),  #900 (line in Coconut source)
                _maybe(_filter))),  #901 (line in Coconut source)
        _commas1(_expr_or_star).__bind__(  #904 (line in Coconut source)
            lambda args: ((_coconut_op_U3c_U7c_U3e)((_coconut_op_U2a_U3e)(  #905 (line in Coconut source)
                _close, hidden(  #906 (line in Coconut source)
                    choice([  #907 (line in Coconut source)
                        *_after_args(func, args),  #908 (line in Coconut source)
                        _filter.__fmap__(  #909 (line in Coconut source)
                            lambda cond: AggregateApp(func, SQDefault(), args, [], Just(cond))),  #910 (line in Coconut source)
                        pure(App(func, args))]))),  #912 (line in Coconut source)
                _made(  #915 (line in Coconut source)
                    _coconut_partial(AggregateApp, func, SQDefault(), args), (_coconut_op_U3c_U2a)(  #916 (line in Coconut source)
                    hidden(_order_by), _close),  #917 (line in Coconut source)
                    _maybe(_filter))))), (_coconut_op_U2a_U3e)(  #918 (line in Coconut source)
        _close, choice([*_after_args(func, []), pure(App(func, []))]))])  #922 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_args)  #893 (line in Coconut source)


@_coconut_tco  #926 (line in Coconut source)
def _call(func: _Names) -> Parsec[ScalarExpr]:  #926 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(hidden(_open), lazy(lambda: _args(func)))  #926 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call)  #926 (line in Coconut source)


@_coconut_tco  #929 (line in Coconut source)
def _call_or_name(names: _Names) -> Parsec[ScalarExpr]:  #929 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(hidden(_call(names)), pure(Iden(names)))  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_call_or_name)  #929 (line in Coconut source)


@do  #933 (line in Coconut source)
@_coconut_lazy_annotated  #934 (line in Coconut source)
async def _keyword_name() -> Parsec[ScalarExpr]:  #934 (line in Coconut source)
    """A keyword that can be a function or a name of its own in this dialect."""  #935 (line in Coconut source)
    d = await _asked(ident)  #936 (line in Coconut source)
    text = await hidden(_tok(_word((*d.diIdentifierKeywords, *d.diAppKeywords))))  #937 (line in Coconut source)
    names = [Name(nothing, text),]  #938 (line in Coconut source)
    if text.lower() not in d.diAppKeywords:  #939 (line in Coconut source)
        return pure(Iden(names))  #940 (line in Coconut source)
    return (  #941 (line in Coconut source)
        _call_or_name(names) if text.lower() in d.diIdentifierKeywords else _call(names))  #942 (line in Coconut source)



@_coconut_tco  #946 (line in Coconut source)
def _as_type(e: ScalarExpr) -> Maybe[AnyTypeName]:  #946 (line in Coconut source)
    _coconut_case_match_to_2 = e  #946 (line in Coconut source)
    if not TYPE_CHECKING:  #947 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_temp_31 = _coconut_sentinel  #947 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #947 (line in Coconut source)
    if TYPE_CHECKING:  #947 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #947 (line in Coconut source)
        _coconut_match_set_name_names = _coconut.unmatched  #947 (line in Coconut source)
        names = _coconut.unmatched  #947 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Iden if TYPE_CHECKING or _coconut_type(Iden) is _coconut_type else _coconut_checkable(Iden)):  #947 (line in Coconut source)
        _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_2, Iden, 'Iden', 1)  # type: _coconut_matched_fields  #947 (line in Coconut source)
        if _coconut_match_temp_32 is not None:  #947 (line in Coconut source)
            _coconut_match_set_name_names = _coconut_match_temp_32[0]  #947 (line in Coconut source)
            _coconut_case_match_check_2 = True  #947 (line in Coconut source)
    if _coconut_case_match_check_2:  #947 (line in Coconut source)
        names = _coconut_match_set_name_names  #947 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #947 (line in Coconut source)
        return _coconut_tail_call_of(Just)(TypeName(names))  #947 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #948 (line in Coconut source)
        if TYPE_CHECKING:  #948 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #948 (line in Coconut source)
            _coconut_match_set_name_names = _coconut.unmatched  #948 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #948 (line in Coconut source)
            names = _coconut.unmatched  #948 (line in Coconut source)
            n = _coconut.unmatched  #948 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #948 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_2, App, 'App', 2)  # type: _coconut_matched_fields  #948 (line in Coconut source)
            if _coconut_match_temp_30 is not None:  #948 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_30[0]  #948 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_temp_30[1]  #948 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 1):  #948 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_temp_33[0]  #948 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_34, NumLit if TYPE_CHECKING or _coconut_type(NumLit) is _coconut_type else _coconut_checkable(NumLit)):  #948 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_34, NumLit, 'NumLit', 1)  # type: _coconut_matched_fields  #948 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #948 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_31[0]  #948 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #948 (line in Coconut source)
        if _coconut_case_match_check_2:  #948 (line in Coconut source)
            names = _coconut_match_set_name_names  #948 (line in Coconut source)
            n = _coconut_match_set_name_n  #948 (line in Coconut source)
        if _coconut_case_match_check_2 and not (n.isdecimal()):  #948 (line in Coconut source)
            _coconut_case_match_check_2 = False  #948 (line in Coconut source)

        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #948 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case App(names, [NumLit(n)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #948 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #948 (line in Coconut source)
            if TYPE_CHECKING:  #948 (line in Coconut source)
                assert n.isdecimal()  #948 (line in Coconut source)
            return _coconut_tail_call_of(Just)(PrecTypeName(names, int(n)))  #948 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #949 (line in Coconut source)
        if TYPE_CHECKING:  #949 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #949 (line in Coconut source)
            _coconut_match_set_name_names = _coconut.unmatched  #949 (line in Coconut source)
            _coconut_match_set_name_n = _coconut.unmatched  #949 (line in Coconut source)
            _coconut_match_set_name_m = _coconut.unmatched  #949 (line in Coconut source)
            names = _coconut.unmatched  #949 (line in Coconut source)
            n = _coconut.unmatched  #949 (line in Coconut source)
            m = _coconut.unmatched  #949 (line in Coconut source)
        if (not TYPE_CHECKING and _coconut_match_temp_30 is _coconut_case_match_to_2 or _coconut.isinstance(_coconut_case_match_to_2, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App))):  #949 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_fields(_coconut_case_match_to_2, App, 'App', 2) if TYPE_CHECKING or _coconut_match_temp_30 is not _coconut_case_match_to_2 else _coconut_case_match_to_2  # type: _coconut_matched_fields  #949 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #949 (line in Coconut source)
                _coconut_match_set_name_names = _coconut_match_temp_35[0]  #949 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_temp_35[1]  #949 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 2):  #949 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36[0]  #949 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_temp_36[1]  #949 (line in Coconut source)
                    if ((not TYPE_CHECKING and _coconut_match_temp_31 is _coconut_match_temp_37 or _coconut.isinstance(_coconut_match_temp_37, NumLit if TYPE_CHECKING or _coconut_type(NumLit) is _coconut_type else _coconut_checkable(NumLit)))) and (_coconut.isinstance(_coconut_match_temp_38, NumLit if TYPE_CHECKING or _coconut_type(NumLit) is _coconut_type else _coconut_checkable(NumLit))):  #949 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, NumLit, 'NumLit', 1) if TYPE_CHECKING or _coconut_match_temp_31 is not _coconut_match_temp_37 else _coconut_match_temp_37  # type: _coconut_matched_fields  #949 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, NumLit, 'NumLit', 1)  # type: _coconut_matched_fields  #949 (line in Coconut source)
                        if (_coconut_match_temp_39 is not None) and (_coconut_match_temp_40 is not None):  #949 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_39[0]  #949 (line in Coconut source)
                            _coconut_match_set_name_m = _coconut_match_temp_40[0]  #949 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #949 (line in Coconut source)
        if _coconut_case_match_check_2:  #949 (line in Coconut source)
            names = _coconut_match_set_name_names  #949 (line in Coconut source)
            n = _coconut_match_set_name_n  #949 (line in Coconut source)
            m = _coconut_match_set_name_m  #949 (line in Coconut source)
        if _coconut_case_match_check_2 and not (n.isdecimal() and m.isdecimal()):  #949 (line in Coconut source)
            _coconut_case_match_check_2 = False  #949 (line in Coconut source)

        if _coconut_case_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #949 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case App(names, [NumLit(n), NumLit(m)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #949 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #949 (line in Coconut source)
            if TYPE_CHECKING:  #949 (line in Coconut source)
                assert n.isdecimal() and m.isdecimal()  #949 (line in Coconut source)
            return _coconut_tail_call_of(Just)(  #949 (line in Coconut source)
                PrecScaleTypeName(names, int(n), int(m)))  #950 (line in Coconut source)
    if TYPE_CHECKING:  #952 (line in Coconut source)
        names = n = _coconut_sentinel  #952 (line in Coconut source)
    return nothing  #952 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_type)  #946 (line in Coconut source)


@_coconut_tco  #955 (line in Coconut source)
def _maybe_typed(e: ScalarExpr) -> Parsec[ScalarExpr]:  #955 (line in Coconut source)
    _coconut_case_match_to_3 = _as_type(e)  #955 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #956 (line in Coconut source)
    if TYPE_CHECKING:  #956 (line in Coconut source)
        _coconut_match_set_name_typ = _coconut.unmatched  #956 (line in Coconut source)
        typ = _coconut.unmatched  #956 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #956 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #956 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #956 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_match_temp_41[0]  #956 (line in Coconut source)
            _coconut_case_match_check_3 = True  #956 (line in Coconut source)
    if _coconut_case_match_check_3:  #956 (line in Coconut source)
        typ = _coconut_match_set_name_typ  #956 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #956 (line in Coconut source)
        return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(hidden(_plain_string).__fmap__(_coconut_partial(TypedLit, typ)), pure(e))  #956 (line in Coconut source)
    return _coconut_tail_call_of(pure)(e)  #957 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe_typed)  #955 (line in Coconut source)


_name_or_call: Parsec[ScalarExpr] = ((_coconut_op_U3c_U7c_U3e)(  #960 (line in Coconut source)
    try_(_made(TypedLit, hidden(_type_with(hidden(_natural))), _plain_string)), ((_coconut_op_U3c_U7c_U3e)(  #961 (line in Coconut source)
        _keyword_name(), _names("identifier").__bind__(_call_or_name))  #963 (line in Coconut source)
    ).__bind__(_maybe_typed)))  #964 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #960 (line in Coconut source)

_odbc: Parsec[ScalarExpr] = _braces((_coconut_op_U3c_U7c_U3e)(  #967 (line in Coconut source)
    _made(  #968 (line in Coconut source)
        OdbcLiteral,  #969 (line in Coconut source)
        _one_of({"d": OLDate(), "t": OLTime(), "ts": OLTimestamp()}),  #970 (line in Coconut source)
        _plain_string), ((_coconut_op_U2a_U3e)(  #971 (line in Coconut source)
    _kw("fn"), _expr.__fmap__(OdbcFunc)))))  #973 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #967 (line in Coconut source)


# Operators:


def _named(op: str) -> _Names:  #980 (line in Coconut source)
    return [Name(nothing, op),]  #980 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #980 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #983 (line in Coconut source)

@_coconut_tco  #984 (line in Coconut source)
def _operator(made: _coconut.typing.Callable[[str], _coconut_typevar_A_11], *ops: str) -> Parsec[_coconut_typevar_A_11]:  #983 (line in Coconut source)
    """What made gives for any of some operators, which are symbols or keywords."""  #984 (line in Coconut source)
    found = {op: Just(made(op)) for op in ops}  #985 (line in Coconut source)

    @_coconut_tco  #987 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #987 (line in Coconut source)
    def test(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #987 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #987 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #987 (line in Coconut source)

        if TYPE_CHECKING:  #987 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #987 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #987 (line in Coconut source)
        if not _coconut_match_check_10:  #988 (line in Coconut source)
            if TYPE_CHECKING:  #988 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  #988 (line in Coconut source)
                text = _coconut.unmatched  #988 (line in Coconut source)
            if _coconut_match_args_len == 1:  #988 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #988 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, Symbol if TYPE_CHECKING or _coconut_type(Symbol) is _coconut_type else _coconut_checkable(Symbol)):  #988 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #988 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #988 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_43[0]  #988 (line in Coconut source)
                        if not _coconut_match_kwargs:  #988 (line in Coconut source)
                            _coconut_match_check_10 = True  #988 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #988 (line in Coconut source)
                        _coconut_match_check_10 = None  #988 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_42, Symbol, 'Symbol', 1, ())  #988 (line in Coconut source)
            if _coconut_match_check_10:  #988 (line in Coconut source)
                text = _coconut_match_set_name_text  #988 (line in Coconut source)

                return _coconut_tail_call_of(found.get)(text, nothing)  #988 (line in Coconut source)

        if not _coconut_match_check_10:  #989 (line in Coconut source)
            if TYPE_CHECKING:  #989 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #989 (line in Coconut source)
                _coconut_match_set_name_quotes = _coconut.unmatched  #989 (line in Coconut source)
                _coconut_match_set_name_text = _coconut.unmatched  #989 (line in Coconut source)
                quotes = _coconut.unmatched  #989 (line in Coconut source)
                text = _coconut.unmatched  #989 (line in Coconut source)
            if _coconut_match_args_len == 1:  #989 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #989 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, Identifier if TYPE_CHECKING or _coconut_type(Identifier) is _coconut_type else _coconut_checkable(Identifier)):  #989 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Identifier, 'Identifier', 2)  # type: _coconut_matched_fields  #989 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #989 (line in Coconut source)
                        _coconut_match_set_name_quotes = _coconut_match_temp_45[0]  #989 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_45[1]  #989 (line in Coconut source)
                        if not _coconut_match_kwargs:  #989 (line in Coconut source)
                            _coconut_match_check_10 = True  #989 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #989 (line in Coconut source)
                        _coconut_match_check_10 = None  #989 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_44, Identifier, 'Identifier', 2, ())  #989 (line in Coconut source)
            if _coconut_match_check_10:  #989 (line in Coconut source)
                quotes = _coconut_match_set_name_quotes  #989 (line in Coconut source)
                text = _coconut_match_set_name_text  #989 (line in Coconut source)
                if quotes == nothing:  #989 (line in Coconut source)

                    return _coconut_tail_call_of(found.get)(text.lower(), nothing)  #990 (line in Coconut source)
                else:  #989 (line in Coconut source)
                    _coconut_match_check_10 = False  #989 (line in Coconut source)

        if not _coconut_match_check_10:  #992 (line in Coconut source)
            if TYPE_CHECKING:  #992 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #992 (line in Coconut source)
            if _coconut_match_args_len == 1:  #992 (line in Coconut source)
                if not _coconut_match_kwargs:  #992 (line in Coconut source)
                    _coconut_match_check_10 = True  #992 (line in Coconut source)
            if _coconut_match_check_10:  #992 (line in Coconut source)

                return nothing  #992 (line in Coconut source)


        if not _coconut_match_check_10:  #987 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def test', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_9)  #987 (line in Coconut source)



    return _coconut_tail_call_of(hidden)(_tok(test))  #994 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operator)  #983 (line in Coconut source)


def _binary(op: str) -> (_coconut.typing.Callable[[ScalarExpr, ScalarExpr], ScalarExpr]):  #997 (line in Coconut source)
    return lambda x, y: BinOp(x, _named(op), y)  #998 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binary)  #997 (line in Coconut source)


def _unary(op: str) -> (_coconut.typing.Callable[[ScalarExpr], ScalarExpr]):  #1001 (line in Coconut source)
    return _coconut_partial(PrefixOp, _named(op))  #1001 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unary)  #1001 (line in Coconut source)


@_coconut_tco  #1004 (line in Coconut source)
def _binary_phrases(*ops: str) -> Parsec[T.Any]:  #1004 (line in Coconut source)
    return _coconut_tail_call_of(hidden)(try_(_phrases(ops)).__fmap__(_binary))  #1005 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_binary_phrases)  #1004 (line in Coconut source)


@_coconut_tco  #1008 (line in Coconut source)
def _prefix(*ops: str) -> Operator:  #1008 (line in Coconut source)
    return _coconut_tail_call_of(Prefix)(some(_operator(_unary, *ops)).__fmap__(lambda fs:  #1009 (line in Coconut source)
        (lambda x: reduce(lambda acc, f: f(acc), reversed(fs), x))))  #1010 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefix)  #1008 (line in Coconut source)


@_coconut_tco  #1014 (line in Coconut source)
def _postfix(*suffixes: Parsec[_coconut.typing.Callable[[ScalarExpr], ScalarExpr]]) -> Operator:  #1014 (line in Coconut source)
    return _coconut_tail_call_of(Postfix)(some(choice(map(hidden, suffixes))).__fmap__(lambda fs:  #1015 (line in Coconut source)
        (lambda x: reduce(lambda acc, f: f(acc), fs, x))))  #1016 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_postfix)  #1014 (line in Coconut source)


_comparison: Parsec[_coconut.typing.Callable[[ScalarExpr], ScalarExpr]] = _made(  #1020 (line in Coconut source)
    lambda op, quantifier, query: _coconut_complex_partial(QuantifiedComparison, {1: _named(op), 2: quantifier, 3: query}, 4, ()),  #1021 (line in Coconut source)
    choice(map(_sym, ("=", "<>", "<=", "<", ">", ">="))),  #1022 (line in Coconut source)
    _one_of({"any": CPAny(), "some": CPSome(), "all": CPAll()}),  #1023 (line in Coconut source)
    _parens(_query))  #1024 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1020 (line in Coconut source)

_match: Parsec[_coconut.typing.Callable[[ScalarExpr], ScalarExpr]] = _made(  #1027 (line in Coconut source)
    lambda unique, query: _coconut_complex_partial(Match, {1: unique, 2: query}, 3, ()), (_coconut_op_U2a_U3e)(  #1028 (line in Coconut source)
    _kw("match"), option(False, _is("unique", True))),  #1029 (line in Coconut source)
    _parens(_query))  #1030 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1027 (line in Coconut source)

_in: Parsec[_coconut.typing.Callable[[ScalarExpr], ScalarExpr]] = _made(  #1033 (line in Coconut source)
    lambda is_in, choices: _coconut_complex_partial(In, {0: is_in, 2: choices}, 3, ()),  #1034 (line in Coconut source)
    _one_of({"in": True, "not in": False}),  #1035 (line in Coconut source)
    _parens((_coconut_op_U3c_U7c_U3e)(_query.__fmap__(InQueryExpr), _commas1(_expr).__fmap__(InList))))  #1036 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1033 (line in Coconut source)

_between: Parsec[_coconut.typing.Callable[[ScalarExpr], ScalarExpr]] = _made(  #1039 (line in Coconut source)
    lambda op, low, high: (lambda x: SpecialOp(_named(op), [x, low, high])), (_coconut_op_U3c_U7c_U3e)(  #1040 (line in Coconut source)
    _is("between", "between"), try_(_is("not between", "not between"))),  #1041 (line in Coconut source)
    _expr_without_and, (_coconut_op_U2a_U3e)(  #1042 (line in Coconut source)
    _kw("and"), _expr_without_and))  #1043 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1039 (line in Coconut source)

_multiset_op: Parsec[T.Any] = hidden(  #1046 (line in Coconut source)
    _made(  #1047 (line in Coconut source)
        lambda op, quantifier: (lambda x, y: MultisetBinOp(x, op, quantifier, y)), (_coconut_op_U2a_U3e)(  #1048 (line in Coconut source)
        _kw("multiset"), _one_of(  #1049 (line in Coconut source)
            {"union": Union(), "intersect": Intersect(), "except": Except()})),  #1050 (line in Coconut source)
        _or(SQDefault(), _duplicates)))  #1052 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1046 (line in Coconut source)


def _operators(with_and: bool) -> T.List[T.List[Operator]]:  #1057 (line in Coconut source)
    return [[_postfix(try_(_comparison), _match),],  #1058 (line in Coconut source)
        [InfixL(_operator(_binary, ".")),], [  #1059 (line in Coconut source)
            _postfix(  #1061 (line in Coconut source)
                _brackets(_commas(_expr)).__fmap__(lambda args: _coconut_complex_partial(Array, {1: args}, 2, ())), (_coconut_op_U2a_U3e)(  #1062 (line in Coconut source)
                _kw("collate"), _names("collation name").__fmap__(  #1063 (line in Coconut source)
                    lambda names: _coconut_complex_partial(Collate, {1: names}, 2, ())))),],  #1064 (line in Coconut source)
        [_prefix("+", "-"),],  #1068 (line in Coconut source)
        [InfixL(_operator(_binary, "^")),],  #1069 (line in Coconut source)
        [InfixL(_operator(_binary, "*", "/", "%")),],  #1070 (line in Coconut source)
        [InfixL(_operator(_binary, "+", "-")),],  #1071 (line in Coconut source)
        [InfixR(_operator(_binary, "||", "&", "|")), _prefix("~")],  #1072 (line in Coconut source)
        [InfixN(_operator(_binary, "overlaps")),], [  #1073 (line in Coconut source)
            InfixN(_operator(_binary, "like")),  #1075 (line in Coconut source)
            _postfix(try_(_in), _between),  #1076 (line in Coconut source)
            InfixN(_binary_phrases("not like", "is similar to", "is not similar to")),  #1077 (line in Coconut source)
            InfixL(_multiset_op)], [  #1078 (line in Coconut source)
            InfixN(_operator(_binary, "<", ">", ">=", "<=")),  #1081 (line in Coconut source)
            InfixR(_operator(_binary, "!=", "<>", "="))], [  #1082 (line in Coconut source)
            _postfix(  #1085 (line in Coconut source)
                try_(  #1086 (line in Coconut source)
                    _phrases((  #1087 (line in Coconut source)
                        "is null",  #1088 (line in Coconut source)
                        "is not null",  #1089 (line in Coconut source)
                        "is true",  #1090 (line in Coconut source)
                        "is not true",  #1091 (line in Coconut source)
                        "is false",  #1092 (line in Coconut source)
                        "is not false",  #1093 (line in Coconut source)
                        "is unknown",  #1094 (line in Coconut source)
                        "is not unknown"))  #1095 (line in Coconut source)
                ).__fmap__(lambda op: _coconut_partial(PostfixOp, _named(op)))),  #1097 (line in Coconut source)
            InfixN(_binary_phrases("is distinct from", "is not distinct from"))],  #1099 (line in Coconut source)
        [_prefix("not"),],  #1101 (line in Coconut source)
        *([[InfixL(_operator(_binary, "and")),],] if with_and else []),  #1102 (line in Coconut source)
        [InfixL(_operator(_binary, "or")),]]  #1103 (line in Coconut source)


#: Says which keyword it was that a name was expected instead of.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_operators)  #1057 (line in Coconut source)


_no_keyword: Parsec[T.Any] = (  #1108 (line in Coconut source)
    _asked(lambda d: frozenset(d.diKeywords))  #1109 (line in Coconut source)
    .__bind__(lambda keywords: lookAhead(_tok(_word(keywords))))  #1110 (line in Coconut source)
    .__bind__(lambda text: failure(Just(Label("keyword " + text)), ())))  #1111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals()  #1108 (line in Coconut source)
    , _coconut.globals())  #1111 (line in Coconut source)


@_coconut_tco  #1115 (line in Coconut source)
def _expression(p: Parsec[ScalarExpr]) -> Parsec[ScalarExpr]:  #1115 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(label("expression", p), _no_keyword)  #1116 (line in Coconut source)


# (each of these can fail without parsing anything, for a function or a name)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expression)  #1115 (line in Coconut source)


_BY_FIRST_WORD: T.Dict[str, Parsec[ScalarExpr]] = {  #1120 (line in Coconut source)
    **_special_ops,  #1121 (line in Coconut source)
    "case": _case,  #1122 (line in Coconut source)
    "cast": _cast,  #1123 (line in Coconut source)
    "convert": (_coconut_op_U3c_U7c_U3e)(_convert, _special_ops["convert"]),  #1124 (line in Coconut source)
    "array": _array,  #1125 (line in Coconut source)
    "multiset": _multiset,  #1126 (line in Coconut source)
    "table": _multiset,  #1127 (line in Coconut source)
    "next": _next_value,  #1128 (line in Coconut source)
    "exists": _subquery,  #1129 (line in Coconut source)
    "unique": _subquery,  #1130 (line in Coconut source)
    "interval": _interval_lit}  #1131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1120 (line in Coconut source)


if TYPE_CHECKING:  #1135 (line in Coconut source)
    @_coconut_tco  #1135 (line in Coconut source)
    def _term_from(tok: Token) -> Parsec[ScalarExpr]:  #1135 (line in Coconut source)
        """A parser of the terms that can start with a token, which is quicker than trying all of them."""  #1135 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, SqlNumber, 'SqlNumber', 1)  # type: _coconut_matched_fields  #1138 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, SqlString, 'SqlString', 3)  # type: _coconut_matched_fields  #1138 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, PrefixedVariable, 'PrefixedVariable', 2)  # type: _coconut_matched_fields  #1139 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, PositionalArgToken, 'PositionalArgToken', 1)  # type: _coconut_matched_fields  #1139 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #1139 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #1140 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #1141 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Identifier, 'Identifier', 2)  # type: _coconut_matched_fields  #1142 (line in Coconut source)
        if (_coconut.isinstance(tok, SqlNumber) or _coconut.isinstance(tok, SqlString)):  #1138 (line in Coconut source)
            return _literal  #1138 (line in Coconut source)
        if (_coconut.isinstance(tok, PrefixedVariable) or _coconut.isinstance(tok, PositionalArgToken) or _coconut.isinstance(tok, Symbol)) and _coconut.bool():  #1139 (line in Coconut source)
            return _parameter  #1139 (line in Coconut source)
        if _coconut.isinstance(tok, Symbol) and _coconut.bool():  #1140 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Symbol)(tok))[0]  #1140 (line in Coconut source)
            assert _coconut_case_item_2 == "("  #1140 (line in Coconut source)
            return _in_parens  #1140 (line in Coconut source)
        if _coconut.isinstance(tok, Symbol):  #1141 (line in Coconut source)
            return _odbc  #1141 (line in Coconut source)
        if _coconut.isinstance(tok, Identifier):  #1143 (line in Coconut source)
            quotes = _coconut.data_fields_tuple(_coconut.fields_of(Identifier)(tok))[0]  #1143 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Identifier)(tok))[1]  #1143 (line in Coconut source)
            if quotes == nothing and text.lower() in _BY_FIRST_WORD:  #1144 (line in Coconut source)
                return ((_coconut_op_U3c_U7c_U3e)(_BY_FIRST_WORD[text.lower()], _name_or_call))  #1146 (line in Coconut source)
        return _name_or_call  #1148 (line in Coconut source)


else:  #1135 (line in Coconut source)
    @_coconut_tco  #1135 (line in Coconut source)
    @_coconut_match_params('1 tok', {"tok": 'Token', "return": 'Parsec[ScalarExpr]'})  #1135 (line in Coconut source)
    def _term_from(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1135 (line in Coconut source)
        """A parser of the terms that can start with a token, which is quicker than trying all of them."""  #1135 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #1135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1135 (line in Coconut source)
        if not TYPE_CHECKING:  #1135 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_sentinel  #1135 (line in Coconut source)
        if not _coconut_match_check_11:  #1138 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1138 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #1138 (line in Coconut source)
                if not _coconut_match_kwargs:  #1138 (line in Coconut source)
                    _coconut_match_check_11 = True  #1138 (line in Coconut source)
            if _coconut_match_check_11:  #1138 (line in Coconut source)
                _coconut_match_check_11 = False  #1138 (line in Coconut source)
                if not _coconut_match_check_11:  #1138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_47, SqlNumber if TYPE_CHECKING or _coconut_type(SqlNumber) is _coconut_type else _coconut_checkable(SqlNumber)):  #1138 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, SqlNumber, 'SqlNumber', 1)  # type: _coconut_matched_fields  #1138 (line in Coconut source)
                        if _coconut_match_temp_48 is not None:  #1138 (line in Coconut source)
                            _coconut_match_check_11 = True  #1138 (line in Coconut source)

                if not _coconut_match_check_11:  #1138 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_temp_47  #1138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_49, SqlString if TYPE_CHECKING or _coconut_type(SqlString) is _coconut_type else _coconut_checkable(SqlString)):  #1138 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_49, SqlString, 'SqlString', 3)  # type: _coconut_matched_fields  #1138 (line in Coconut source)
                        if _coconut_match_temp_50 is not None:  #1138 (line in Coconut source)
                            _coconut_match_check_11 = True  #1138 (line in Coconut source)

            if _coconut_match_check_11:  #1138 (line in Coconut source)

                return _literal  #1138 (line in Coconut source)

        if not _coconut_match_check_11:  #1139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1139 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #1139 (line in Coconut source)
                if not _coconut_match_kwargs:  #1139 (line in Coconut source)
                    _coconut_match_check_11 = True  #1139 (line in Coconut source)
            if _coconut_match_check_11:  #1139 (line in Coconut source)
                _coconut_match_check_11 = False  #1139 (line in Coconut source)
                if not _coconut_match_check_11:  #1139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_51, PrefixedVariable if TYPE_CHECKING or _coconut_type(PrefixedVariable) is _coconut_type else _coconut_checkable(PrefixedVariable)):  #1139 (line in Coconut source)
                        _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_51, PrefixedVariable, 'PrefixedVariable', 2)  # type: _coconut_matched_fields  #1139 (line in Coconut source)
                        if _coconut_match_temp_52 is not None:  #1139 (line in Coconut source)
                            _coconut_match_check_11 = True  #1139 (line in Coconut source)

                if not _coconut_match_check_11:  #1139 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_temp_51  #1139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_53, PositionalArgToken if TYPE_CHECKING or _coconut_type(PositionalArgToken) is _coconut_type else _coconut_checkable(PositionalArgToken)):  #1139 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, PositionalArgToken, 'PositionalArgToken', 1)  # type: _coconut_matched_fields  #1139 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #1139 (line in Coconut source)
                            _coconut_match_check_11 = True  #1139 (line in Coconut source)

                if not _coconut_match_check_11:  #1139 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_51  #1139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_55, Symbol if TYPE_CHECKING or _coconut_type(Symbol) is _coconut_type else _coconut_checkable(Symbol)):  #1139 (line in Coconut source)
                        _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_55, Symbol, 'Symbol', 1)  # type: _coconut_matched_fields  #1139 (line in Coconut source)
                        if (_coconut_match_temp_46 is not None) and (_coconut_match_temp_46[0] == "?"):  #1139 (line in Coconut source)
                            _coconut_match_check_11 = True  #1139 (line in Coconut source)

            if _coconut_match_check_11:  #1139 (line in Coconut source)

                return _parameter  #1139 (line in Coconut source)

        if not _coconut_match_check_11:  #1140 (line in Coconut source)
            if not TYPE_CHECKING:  #1140 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Symbol if TYPE_CHECKING or _coconut_type(Symbol) is _coconut_type else _coconut_checkable(Symbol))) if _coconut_match_args_len == 1 else False  #1140 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #1140 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1140 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #1140 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_56, Symbol if TYPE_CHECKING or _coconut_type(Symbol) is _coconut_type else _coconut_checkable(Symbol))):  #1140 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, Symbol, 'Symbol', 1) if TYPE_CHECKING or _coconut_match_temp_46 is not _coconut_match_temp_56 else _coconut_match_temp_56  # type: _coconut_matched_fields  #1140 (line in Coconut source)
                        if (_coconut_match_temp_57 is not None) and (_coconut_match_temp_57[0] == "("):  #1140 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1140 (line in Coconut source)
                                _coconut_match_check_11 = True  #1140 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #1140 (line in Coconut source)
                            _coconut_match_check_11 = None  #1140 (line in Coconut source)
                            _coconut_match_left_out_10 = (_coconut_match_temp_56, Symbol, 'Symbol', 1, ())  #1140 (line in Coconut source)
                if _coconut_match_check_11:  #1140 (line in Coconut source)

                    return _in_parens  #1140 (line in Coconut source)

        if not _coconut_match_check_11:  #1141 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #1141 (line in Coconut source)
                if _coconut_match_args_len == 1:  #1141 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0]  #1141 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_58, Symbol if TYPE_CHECKING or _coconut_type(Symbol) is _coconut_type else _coconut_checkable(Symbol))):  #1141 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, Symbol, 'Symbol', 1) if TYPE_CHECKING or _coconut_match_temp_46 is not _coconut_match_temp_58 else _coconut_match_temp_58  # type: _coconut_matched_fields  #1141 (line in Coconut source)
                        if _coconut_match_temp_59 is not None:  #1141 (line in Coconut source)
                            if not _coconut_match_kwargs:  #1141 (line in Coconut source)
                                _coconut_match_check_11 = True  #1141 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #1141 (line in Coconut source)
                            _coconut_match_check_11 = None  #1141 (line in Coconut source)
                            _coconut_match_left_out_10 = (_coconut_match_temp_58, Symbol, 'Symbol', 1, ())  #1141 (line in Coconut source)
                if _coconut_match_check_11:  #1141 (line in Coconut source)

                    return _odbc  #1141 (line in Coconut source)

        if not _coconut_match_check_11:  #1142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1142 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #1142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Identifier if TYPE_CHECKING or _coconut_type(  #1142 (line in Coconut source)
                    Identifier) is _coconut_type else _coconut_checkable(Identifier)):  #1143 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, Identifier, 'Identifier', 2)  # type: _coconut_matched_fields  #1142 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #1142 (line in Coconut source)
                        _coconut_match_set_name_quotes = _coconut_match_temp_61[0]  #1142 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_61[1]  #1142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1142 (line in Coconut source)
                            _coconut_match_check_11 = True  #1142 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #1142 (line in Coconut source)
                        _coconut_match_check_11 = None  #1142 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_60, Identifier, 'Identifier', 2, ())  #1142 (line in Coconut source)
            if _coconut_match_check_11:  #1142 (line in Coconut source)
                quotes = _coconut_match_set_name_quotes  #1142 (line in Coconut source)
                text = _coconut_match_set_name_text  #1142 (line in Coconut source)
                if quotes == nothing and text.lower() in _BY_FIRST_WORD:  #1144 (line in Coconut source)

                    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(_BY_FIRST_WORD[text.lower()], _name_or_call)  #1146 (line in Coconut source)
                else:  #1144 (line in Coconut source)
                    _coconut_match_check_11 = False  #1142 (line in Coconut source)

        if not _coconut_match_check_11:  #1148 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1148 (line in Coconut source)
                if not _coconut_match_kwargs:  #1148 (line in Coconut source)
                    _coconut_match_check_11 = True  #1148 (line in Coconut source)
            if _coconut_match_check_11:  #1148 (line in Coconut source)

                return _name_or_call  #1148 (line in Coconut source)



        if not _coconut_match_check_11:  #1135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _term_from', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_10)  #1135 (line in Coconut source)




_term: Parsec[ScalarExpr] = _expression(  #1151 (line in Coconut source)
    lookAhead(_tok(Just)).__bind__(_term_from))  #1152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1151 (line in Coconut source)
_scalar_expr: Parsec[ScalarExpr] = _expression(makeExprParser(_term, _operators(True)))  #1154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1154 (line in Coconut source)
_scalar_expr_b: Parsec[ScalarExpr] = label(  #1155 (line in Coconut source)
    "expression", makeExprParser(_term, _operators(False)))  #1156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1155 (line in Coconut source)


# Queries:


_select_list: Parsec[T.List[(_coconut.typing.Tuple[ScalarExpr, Maybe[Name]])]] = _commas1(  #1163 (line in Coconut source)
    label(  #1164 (line in Coconut source)
        "select item", (_coconut_op_U3c_U7c_U3e)(  #1165 (line in Coconut source)
        _star.__fmap__(lambda star: (star, nothing)),  #1166 (line in Coconut source)
        _made(  #1167 (line in Coconut source)
            (_coconut_comma_op),  #1168 (line in Coconut source)
            _expr,  #1169 (line in Coconut source)
            optional(label("alias", (_coconut_op_U2a_U3e)(optional(_kw("as")), _name("alias"))))))))  #1170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1163 (line in Coconut source)

_alias: Parsec[Alias] = _made(  #1175 (line in Coconut source)
    Alias, (_coconut_op_U2a_U3e)(_maybe(_kw("as")), _name("alias")), _maybe(_columns()))  #1176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1175 (line in Coconut source)

_table_with_joins: Parsec[TableRef] = _made(  #1179 (line in Coconut source)
    lambda table, joins: reduce(lambda t, f: f(t), joins, table),  #1180 (line in Coconut source)
    lazy(lambda: _table_ref),  #1181 (line in Coconut source)
    many(hidden(lazy(lambda: _join))))  #1182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1179 (line in Coconut source)

_table_ref: Parsec[TableRef] = _made(  #1185 (line in Coconut source)
    lambda table, alias: TRAlias(table, alias.x) if (isinstance)(alias, Just) else table,  #1186 (line in Coconut source)
    label(  #1187 (line in Coconut source)
        "table ref",  #1188 (line in Coconut source)
        choice([  #1189 (line in Coconut source)
            hidden(  #1190 (line in Coconut source)
                _parens((_coconut_op_U3c_U7c_U3e)(  #1191 (line in Coconut source)
                    _query_without_parens.__fmap__(TRQueryExpr),  #1192 (line in Coconut source)
                    _table_with_joins.__fmap__(TRParens))))  #1193 (line in Coconut source)
            , (_coconut_op_U2a_U3e)(  #1195 (line in Coconut source)
            hidden(_kw("lateral")), lazy(lambda: _table_ref).__fmap__(TRLateral)),  #1196 (line in Coconut source)
            _names("table name").__bind__(  #1197 (line in Coconut source)
                lambda names: ((_coconut_op_U3c_U7c_U3e)(  #1198 (line in Coconut source)
                    hidden(_parens(_commas(_expr))).__fmap__(_coconut_partial(TRFunction, names)),  #1199 (line in Coconut source)
                    pure(TRSimple(names))))),  #1200 (line in Coconut source)
            hidden(_braces((_coconut_op_U2a_U3e)(_kw("oj"), _table_with_joins))).__fmap__(TROdbc)])),  #1203 (line in Coconut source)
    optional(_alias))  #1206 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1185 (line in Coconut source)

_join_type: Parsec[JoinType] = choice([(_coconut_op_U3c_U2a)(  #1209 (line in Coconut source)
    _is("cross", JCross()), _kw("join")), (_coconut_op_U3c_U2a)(  #1210 (line in Coconut source)
    _is("inner", JInner()), _kw("join")),  #1211 (line in Coconut source)
    *((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a)(  #1212 (line in Coconut source)
        _is(side, kind), optional(_kw("outer"))), _kw("join"))  #1213 (line in Coconut source)
        for side, kind in (("left", JLeft()), ("right", JRight()), ("full", JFull()))),  #1214 (line in Coconut source)
    _is("join", JInner())])  #1216 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1209 (line in Coconut source)

_join: Parsec[_coconut.typing.Callable[[TableRef], TableRef]] = _made(  #1219 (line in Coconut source)
    lambda natural, kind, right, condition: _coconut_complex_partial(TRJoin, {1: natural, 2: kind, 3: right, 4: condition}, 5, ()),  #1220 (line in Coconut source)
    option(False, _is("natural", True)),  #1221 (line in Coconut source)
    _join_type,  #1222 (line in Coconut source)
    _table_ref,  #1223 (line in Coconut source)
    _maybe((_coconut_op_U3c_U7c_U3e)((_coconut_op_U2a_U3e)(  #1224 (line in Coconut source)
        _kw("on"), _expr.__fmap__(JoinOn)), ((_coconut_op_U2a_U3e)(  #1225 (line in Coconut source)
        _kw("using"), _columns().__fmap__(JoinUsing))))))  #1226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1219 (line in Coconut source)

_from: Parsec[T.List[TableRef]] = label(  #1230 (line in Coconut source)
    "from", (_coconut_op_U2a_U3e)(_kw("from"), _commas1(_table_with_joins)))  #1231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1230 (line in Coconut source)

_where: Parsec[ScalarExpr] = label("where", (_coconut_op_U2a_U3e)(_kw("where"), _expr))  #1234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1234 (line in Coconut source)
_having: Parsec[ScalarExpr] = label("having", (_coconut_op_U2a_U3e)(_kw("having"), _expr))  #1235 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1235 (line in Coconut source)

_coconut_where__groups_0 = _parens(_commas(lazy(lambda: _group)))  #1247 (line in Coconut source)

_group: Parsec[GroupingExpr] = label(  #1237 (line in Coconut source)
    "grouping expression",  #1238 (line in Coconut source)
    choice([(_coconut_op_U2a_U3e)(  #1239 (line in Coconut source)
        _kw("cube"), _coconut_where__groups_0.__fmap__(Cube)), (_coconut_op_U2a_U3e)(  #1240 (line in Coconut source)
        _kw("rollup"), _coconut_where__groups_0.__fmap__(Rollup)),  #1241 (line in Coconut source)
        _coconut_where__groups_0.__fmap__(GroupingParens), (_coconut_op_U2a_U3e)(  #1242 (line in Coconut source)
        _kw("grouping sets"), _coconut_where__groups_0.__fmap__(GroupingSets)),  #1243 (line in Coconut source)
        _expr.__fmap__(SimpleGroup)]))  #1244 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1237 (line in Coconut source)

_group_by: Parsec[T.List[GroupingExpr]] = label(  #1249 (line in Coconut source)
    "group by", (_coconut_op_U2a_U3e)(_kw("group by"), _commas1(_group)))  #1250 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1249 (line in Coconut source)


@_coconut_tco  #1254 (line in Coconut source)
def _in_any_order(*parts: Parsec[T.Any]) -> Parsec[T.List[Maybe[T.Any]]]:  #1254 (line in Coconut source)
    """The results of the parts that are there, whose order is free."""  #1255 (line in Coconut source)
    return _coconut_tail_call_of(runPermutation)(  #1256 (line in Coconut source)
        sequenceA([toPermutationWithDefault(nothing, p.__fmap__(Just)) for p in parts]))  #1257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_any_order)  #1254 (line in Coconut source)


_offset: Parsec[ScalarExpr] = label(  #1261 (line in Coconut source)
    "offset", (_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)(  #1262 (line in Coconut source)
    _kw("offset"), _expr), option("", (_coconut_op_U3c_U7c_U3e)(_kw("rows"), _kw("row")))))  #1263 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1261 (line in Coconut source)

_fetch: Parsec[ScalarExpr] = (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U2a)((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #1266 (line in Coconut source)
    _only_if(((lambda _coconut_obj: _coconut_obj.diFetchFirst) if TYPE_CHECKING else _coconut.operator.attrgetter("diFetchFirst"))),  #1267 (line in Coconut source)
    _phrases(("fetch first", "fetch next"))),  #1268 (line in Coconut source)
    _expr),  #1269 (line in Coconut source)
    _phrases(("rows only", "row only")))), ((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #1270 (line in Coconut source)
    _only_if(((lambda _coconut_obj: _coconut_obj.diLimit) if TYPE_CHECKING else _coconut.operator.attrgetter("diLimit"))), _kw("limit")), _expr)))  #1271 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1266 (line in Coconut source)

_after_select_list: Parsec[T.Any] = label(  #1273 (line in Coconut source)
    "from",  #1274 (line in Coconut source)
    _made(  #1275 (line in Coconut source)
        lambda *parts: (*parts[:-1], *parts[-1]),  #1276 (line in Coconut source)
        _from,  #1277 (line in Coconut source)
        optional(_where),  #1278 (line in Coconut source)
        option([], _group_by),  #1279 (line in Coconut source)
        optional(_having),  #1280 (line in Coconut source)
        option([], _order_by),  #1281 (line in Coconut source)
        hidden(_in_any_order(_offset, _fetch))))  #1282 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1273 (line in Coconut source)

_select: Parsec[QueryExpr] = (_coconut_op_U2a_U3e)(_kw("select"), _made(  #1286 (line in Coconut source)
    lambda quantifier, items, rest: Select(quantifier, items, *rest),  #1287 (line in Coconut source)
    _or(SQDefault(), _duplicates),  #1288 (line in Coconut source)
    _select_list,  #1289 (line in Coconut source)
    option(([], nothing, [], nothing, [], nothing, nothing), _after_select_list)))  #1290 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1286 (line in Coconut source)

_with: Parsec[QueryExpr] = (_coconut_op_U2a_U3e)(_kw("with"), _made(  #1293 (line in Coconut source)
    With,  #1294 (line in Coconut source)
    _or(False, _is("recursive", True)),  #1295 (line in Coconut source)
    _commas1(  #1296 (line in Coconut source)
        _made(  #1297 (line in Coconut source)
            (_coconut_comma_op), (_coconut_op_U3c_U2a)(  #1298 (line in Coconut source)
            _made(Alias, _name("alias"), _maybe(_columns("column alias"))), _kw("as")),  #1299 (line in Coconut source)
            _parens(_query))),  #1300 (line in Coconut source)
    _query))  #1303 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1293 (line in Coconut source)

_values: Parsec[QueryExpr] = (_coconut_op_U2a_U3e)(_kw("values"), _commas(_parens(_commas(_expr))).__fmap__(  #1306 (line in Coconut source)
    Values))  #1307 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1306 (line in Coconut source)

_table: Parsec[QueryExpr] = (_coconut_op_U2a_U3e)(_kw("table"), _names("table name").__fmap__(Table))  #1310 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1310 (line in Coconut source)


@_coconut_tco  #1313 (line in Coconut source)
def _set_op(op: str, made: T.Any) -> Operator:  #1313 (line in Coconut source)
    return _coconut_tail_call_of(InfixL)(  #1314 (line in Coconut source)
        hidden(  #1315 (line in Coconut source)
            _made(  #1316 (line in Coconut source)
                lambda quantifier, corresponding:  #1317 (line in Coconut source)
                    (lambda q1, q2: QueryExprSetOp(q1, made, quantifier, corresponding, q2))  #1318 (line in Coconut source)
                , (_coconut_op_U2a_U3e)(  #1319 (line in Coconut source)
                _kw(op), _or(SQDefault(), _duplicates)),  #1320 (line in Coconut source)
                _or(Respectively(), _is("corresponding", Corresponding())))))  #1321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_op)  #1313 (line in Coconut source)


@_coconut_tco  #1327 (line in Coconut source)
def _queries(*more: Parsec[QueryExpr]) -> Parsec[QueryExpr]:  #1327 (line in Coconut source)
    return _coconut_tail_call_of(label)(  #1328 (line in Coconut source)
        "query expr",  #1329 (line in Coconut source)
        makeExprParser(  #1330 (line in Coconut source)
            label("query expr", choice([_with, _select, _table, _values, *more])), [  #1331 (line in Coconut source)
                [_set_op("intersect", Intersect()),],  #1333 (line in Coconut source)
                [_set_op("except", Except()), _set_op("union", Union())]]))  #1334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_queries)  #1327 (line in Coconut source)


_query_expr: Parsec[QueryExpr] = _queries(_parens(_query).__fmap__(QueryExprParens))  #1340 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1340 (line in Coconut source)
_bare_query_expr: Parsec[QueryExpr] = _queries()  #1341 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1341 (line in Coconut source)


# Tables:


_behaviour: Parsec[DropBehaviour] = option(  #1347 (line in Coconut source)
    DefaultDropBehaviour(), _one_of({"restrict": Restrict(), "cascade": Cascade()}))  #1348 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1347 (line in Coconut source)

_constraint_name: Parsec[Maybe[_Names]] = optional((_coconut_op_U2a_U3e)(  #1351 (line in Coconut source)
    _kw("constraint"), _names("constraint name")))  #1352 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1351 (line in Coconut source)

_check: Parsec[ScalarExpr] = (_coconut_op_U2a_U3e)(_kw("check"), _parens(_expr))  #1355 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1355 (line in Coconut source)

_reference_match: Parsec[ReferenceMatch] = _or(  #1357 (line in Coconut source)
    DefaultReferenceMatch(), (_coconut_op_U2a_U3e)(  #1358 (line in Coconut source)
    _kw("match"), _one_of(  #1359 (line in Coconut source)
        {"full": MatchFull(), "partial": MatchPartial(), "simple": MatchSimple()})))  #1360 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1357 (line in Coconut source)

_referential_action: Parsec[ReferentialAction] = choice([  #1364 (line in Coconut source)
    _is("cascade", RefCascade()),  #1365 (line in Coconut source)
    _tried({"set null": RefSetNull(), "set default": RefSetDefault()}),  #1366 (line in Coconut source)
    _is("restrict", RefRestrict()),  #1367 (line in Coconut source)
    _is("no action", RefNoAction())])  #1368 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1364 (line in Coconut source)

#: What to do on update, and on delete.
_reference_actions: Parsec[T.List[ReferentialAction]] = _in_any_order((_coconut_op_U2a_U3e)(  #1372 (line in Coconut source)
    try_(_kw("on update")), _referential_action), (_coconut_op_U2a_U3e)(  #1373 (line in Coconut source)
    try_(_kw("on delete")), _referential_action)  #1374 (line in Coconut source)
    ).__fmap__(lambda actions: [fromMaybe(DefaultReferentialAction(), x) for x in actions])  #1375 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1372 (line in Coconut source)

_table_constraint: Parsec[(_coconut.typing.Tuple[Maybe[_Names], TableConstraint])] = label(  #1377 (line in Coconut source)
    "table constraint",  #1378 (line in Coconut source)
    _made(  #1379 (line in Coconut source)
        (_coconut_comma_op),  #1380 (line in Coconut source)
        _constraint_name,  #1381 (line in Coconut source)
        choice([(_coconut_op_U2a_U3e)(  #1382 (line in Coconut source)
            _kw("unique"), _columns().__fmap__(TableUniqueConstraint)), (_coconut_op_U2a_U3e)(  #1383 (line in Coconut source)
            _kw("primary key"), _columns().__fmap__(TablePrimaryKeyConstraint)),  #1384 (line in Coconut source)
            _check.__fmap__(TableCheckConstraint), (_coconut_op_U2a_U3e)(  #1385 (line in Coconut source)
            _kw("foreign key"), _made(  #1386 (line in Coconut source)
                lambda columns, table, others, matching, actions: (  #1387 (line in Coconut source)
                    TableReferencesConstraint(columns, table, others, matching, *actions)),  #1388 (line in Coconut source)
                _columns(), (_coconut_op_U2a_U3e)(  #1390 (line in Coconut source)
                _kw("references"), _names("table name")),  #1391 (line in Coconut source)
                _maybe(_columns()),  #1392 (line in Coconut source)
                _reference_match,  #1393 (line in Coconut source)
                _reference_actions))])))  #1394 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1377 (line in Coconut source)

_sequence_options: Parsec[T.List[SequenceGeneratorOption]] = _in_any_order((_coconut_op_U2a_U3e)(  #1400 (line in Coconut source)
    _kw("start with"), _integer.__fmap__(SGOStartWith)), (_coconut_op_U2a_U3e)(  #1401 (line in Coconut source)
    _kw("as"), _type.__fmap__(SGODataType)), (_coconut_op_U2a_U3e)(  #1402 (line in Coconut source)
    _kw("restart"), optional((_coconut_op_U2a_U3e)(_kw("with"), _integer)).__fmap__(SGORestart)), (_coconut_op_U2a_U3e)(  #1403 (line in Coconut source)
    _kw("increment by"), _integer.__fmap__(SGOIncrementBy)), (_coconut_op_U2a_U3e)(  #1404 (line in Coconut source)
    _kw("maxvalue"), _integer.__fmap__(SGOMaxValue)),  #1405 (line in Coconut source)
    try_(_is("no maxvalue", SGONoMaxValue())), (_coconut_op_U2a_U3e)(  #1406 (line in Coconut source)
    _kw("minvalue"), _integer.__fmap__(SGOMinValue)),  #1407 (line in Coconut source)
    try_(_is("no minvalue", SGONoMinValue())),  #1408 (line in Coconut source)
    _is("cycle", SGOCycle()),  #1409 (line in Coconut source)
    try_(_is("no cycle", SGONoCycle()))  #1410 (line in Coconut source)
    ).__fmap__(_coconut_base_compose(catMaybes, (list, 0, False)))  #1411 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1400 (line in Coconut source)

_column_constraint: Parsec[ColConstraintDef] = _made(  #1413 (line in Coconut source)
    ColConstraintDef,  #1414 (line in Coconut source)
    _constraint_name,  #1415 (line in Coconut source)
    choice([  #1416 (line in Coconut source)
        _is("null", ColNullableConstraint()),  #1417 (line in Coconut source)
        _is("not null", ColNotNullConstraint()),  #1418 (line in Coconut source)
        _is("unique", ColUniqueConstraint()), (_coconut_op_U2a_U3e)(  #1419 (line in Coconut source)
        _kw("primary key"), _asked(((lambda _coconut_obj: _coconut_obj.diAutoincrement) if TYPE_CHECKING else _coconut.operator.attrgetter("diAutoincrement"))).__bind__(  #1420 (line in Coconut source)
            lambda allowed: (  #1421 (line in Coconut source)
                option(False, _is("autoincrement", True)) if allowed else pure(False))  #1422 (line in Coconut source)
        ).__fmap__(ColPrimaryKeyConstraint)),  #1424 (line in Coconut source)
        _check.__fmap__(ColCheckConstraint), (_coconut_op_U2a_U3e)(  #1425 (line in Coconut source)
        _kw("references"), _made(  #1426 (line in Coconut source)
            lambda table, column, matching, actions: (  #1427 (line in Coconut source)
                ColReferencesConstraint(table, column, matching, *actions)),  #1428 (line in Coconut source)
            _names("table name"),  #1430 (line in Coconut source)
            optional(_parens(_name("column name"))),  #1431 (line in Coconut source)
            _reference_match,  #1432 (line in Coconut source)
            _reference_actions)),  #1433 (line in Coconut source)
        label(  #1435 (line in Coconut source)
            "column default clause",  #1436 (line in Coconut source)
            choice([(_coconut_op_U2a_U3e)(  #1437 (line in Coconut source)
                _kw("default"), _expr.__fmap__(DefaultClause)),  #1438 (line in Coconut source)
                try_((_coconut_op_U2a_U3e)(  #1439 (line in Coconut source)
                    _kw("generated always as"),  #1440 (line in Coconut source)
                    _parens(_expr).__fmap__(GenerationClause)))  #1441 (line in Coconut source)
                , (_coconut_op_U2a_U3e)(  #1442 (line in Coconut source)
                _kw("generated"), _made(  #1443 (line in Coconut source)
                    IdentityColumnSpec,  #1444 (line in Coconut source)
                    _one_of(  #1445 (line in Coconut source)
                        {"always": GeneratedAlways(), "by default": GeneratedByDefault()})  #1446 (line in Coconut source)
                    , (_coconut_op_U2a_U3e)(  #1447 (line in Coconut source)
                    _kw("as identity"), option([], _parens(_sequence_options)))))])  #1448 (line in Coconut source)
        ).__fmap__(ColDefaultClause)]))  #1451 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1413 (line in Coconut source)

_column: Parsec[ColumnDef] = _made(  #1455 (line in Coconut source)
    ColumnDef,  #1456 (line in Coconut source)
    _name("column name"),  #1457 (line in Coconut source)
    _asked(((lambda _coconut_obj: _coconut_obj.diOptionalColumnTypes) if TYPE_CHECKING else _coconut.operator.attrgetter("diOptionalColumnTypes"))).__bind__(  #1458 (line in Coconut source)
        lambda not_needed: optional(_type) if not_needed else _type.__fmap__(Just)),  #1459 (line in Coconut source)
    many(_column_constraint))  #1461 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1455 (line in Coconut source)


@do  #1465 (line in Coconut source)
@_coconut_lazy_annotated  #1466 (line in Coconut source)
async def _table_definition() -> Parsec[Statement]:  #1466 (line in Coconut source)
    d = await _asked(ident)  #1467 (line in Coconut source)
    constraints: Parsec[T.List[T.Any]] = sepBy(  #1468 (line in Coconut source)
        _table_constraint.__fmap__(lambda parts: TableConstraintDef(*parts)),  #1469 (line in Coconut source)
        hidden(  #1470 (line in Coconut source)
            optional(_comma) if d.diNonCommaSeparatedConstraints  #1471 (line in Coconut source)
            else _comma.__fmap__(Just)))  #1472 (line in Coconut source)
    elements: Parsec[T.List[T.Any]] = (_coconut_op_U3c_U7c_U3e)(_made(  #1475 (line in Coconut source)
        lambda column, rest: [TableColumnDef(column), *rest],  #1476 (line in Coconut source)
        _column,  #1477 (line in Coconut source)
        (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U2a_U3e)(_comma, lazy(lambda: elements))), pure([]))),  #1478 (line in Coconut source)
        constraints)  #1479 (line in Coconut source)
    return _made(  #1480 (line in Coconut source)
        CreateTable,  #1481 (line in Coconut source)
        _names("table name"),  #1482 (line in Coconut source)
        _parens(elements),  #1483 (line in Coconut source)
        option(False, _is("without rowid", True)) if d.diWithoutRowidTables  #1484 (line in Coconut source)
        else pure(False))  #1485 (line in Coconut source)



_alter_column: Parsec[T.Any] = _name("column name").__bind__(  #1489 (line in Coconut source)
    lambda name: choice([(_coconut_op_U2a_U3e)(  #1490 (line in Coconut source)
        try_(_kw("set default")), _expr.__fmap__(_coconut_partial(AlterColumnSetDefault, name))),  #1491 (line in Coconut source)
        _tried({  #1492 (line in Coconut source)
            "drop default": AlterColumnDropDefault(name),  #1493 (line in Coconut source)
            "set not null": AlterColumnSetNotNull(name),  #1494 (line in Coconut source)
            "drop not null": AlterColumnDropNotNull(name)}), (_coconut_op_U2a_U3e)(  #1495 (line in Coconut source)
        try_(_kw("set data type")), _type.__fmap__(_coconut_partial(AlterColumnSetDataType, name)))]))  #1497 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1489 (line in Coconut source)

_maybe_column: Parsec[T.Any] = optional(_kw("column"))  #1501 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1501 (line in Coconut source)

_alter_table: Parsec[Statement] = _made(  #1503 (line in Coconut source)
    AlterTable,  #1504 (line in Coconut source)
    _names("table name"),  #1505 (line in Coconut source)
    choice([  #1506 (line in Coconut source)
        try_((_coconut_op_U2a_U3e)(  #1507 (line in Coconut source)
            _kw("add"),  #1508 (line in Coconut source)
            _table_constraint.__fmap__(lambda parts: AddTableConstraintDef(*parts))))  #1509 (line in Coconut source)
        , (_coconut_op_U2a_U3e)(  #1510 (line in Coconut source)
        try_(_kw("drop constraint")), _made(  #1511 (line in Coconut source)
            DropTableConstraintDef, _names("constraint name"), _behaviour))  #1512 (line in Coconut source)
        , (_coconut_op_U2a_U3e)(  #1513 (line in Coconut source)
        try_((_coconut_op_U2a_U3e)(_kw("add"), _maybe_column)), _column.__fmap__(AddColumnDef)), (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #1514 (line in Coconut source)
        _kw("alter"), _maybe_column), _alter_column), (_coconut_op_U2a_U3e)(  #1515 (line in Coconut source)
        try_((_coconut_op_U2a_U3e)(_kw("drop"), _maybe_column)), _made(  #1516 (line in Coconut source)
            DropColumn, _name("column name"), _behaviour))]))  #1517 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1503 (line in Coconut source)


# Other statements:


_create_index: Parsec[Statement] = _made(  #1526 (line in Coconut source)
    CreateIndex,  #1527 (line in Coconut source)
    _one_of({"index": False, "unique index": True}),  #1528 (line in Coconut source)
    _names("index name"), (_coconut_op_U2a_U3e)(  #1529 (line in Coconut source)
    _kw("on"), _names("table name")),  #1530 (line in Coconut source)
    _columns())  #1531 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1526 (line in Coconut source)

_create_view: Parsec[Statement] = _made(  #1534 (line in Coconut source)
    CreateView, (_coconut_op_U3c_U2a)(  #1535 (line in Coconut source)
    _or(False, _is("recursive", True)), _kw("view")),  #1536 (line in Coconut source)
    _names("view name"),  #1537 (line in Coconut source)
    optional(_columns()), (_coconut_op_U2a_U3e)(  #1538 (line in Coconut source)
    _kw("as"), _query),  #1539 (line in Coconut source)
    _maybe(  #1540 (line in Coconut source)
        _tried({  #1541 (line in Coconut source)
            "with check option": DefaultCheckOption(),  #1542 (line in Coconut source)
            "with cascaded check option": CascadedCheckOption(),  #1543 (line in Coconut source)
            "with local check option": LocalCheckOption()})))  #1544 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1534 (line in Coconut source)

_create_domain: Parsec[Statement] = (_coconut_op_U2a_U3e)(_kw("domain"), _made(  #1549 (line in Coconut source)
    CreateDomain,  #1550 (line in Coconut source)
    _names("domain name"),  #1551 (line in Coconut source)
    label("alias", (_coconut_op_U2a_U3e)(optional(_kw("as")), _type)),  #1552 (line in Coconut source)
    optional((_coconut_op_U2a_U3e)(_kw("default"), _expr)),  #1553 (line in Coconut source)
    many(_made((_coconut_comma_op), _constraint_name, _check))))  #1554 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1549 (line in Coconut source)

_alter_domain: Parsec[Statement] = (_coconut_op_U2a_U3e)(_kw("domain"), _made(  #1557 (line in Coconut source)
    AlterDomain,  #1558 (line in Coconut source)
    _names("domain name"),  #1559 (line in Coconut source)
    choice([(_coconut_op_U2a_U3e)(  #1560 (line in Coconut source)
        _kw("set default"), _expr.__fmap__(ADSetDefault)), (_coconut_op_U2a_U3e)(  #1561 (line in Coconut source)
        _kw("add"), _made(ADAddConstraint, _constraint_name, _check)), (_coconut_op_U2a_U3e)(  #1562 (line in Coconut source)
        _kw("drop"), ((_coconut_op_U3c_U7c_U3e)(  #1563 (line in Coconut source)
            _is("default", ADDropDefault()), ((_coconut_op_U2a_U3e)(  #1564 (line in Coconut source)
                _kw("constraint"), _names("constraint name").__fmap__(ADDropConstraint))))))])))  #1566 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1557 (line in Coconut source)


@_coconut_tco  #1573 (line in Coconut source)
def _sequence(made: T.Any) -> Parsec[Statement]:  #1573 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(_kw("sequence"), _made(made, _names("sequence name"), _sequence_options))  #1574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #1573 (line in Coconut source)


@_coconut_tco  #1577 (line in Coconut source)
def _drop(kind: str, made: T.Any) -> Parsec[Statement]:  #1577 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(_kw(kind), _made(made, _names(f"{kind} name"), _behaviour))  #1578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drop)  #1577 (line in Coconut source)


@_coconut_tco  #1581 (line in Coconut source)
def _role(made: T.Any) -> Parsec[Statement]:  #1581 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U3e))(_kw("role"), _name("role name").__fmap__(made))  #1582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_role)  #1581 (line in Coconut source)


_condition: Parsec[Maybe[ScalarExpr]] = optional((_coconut_op_U2a_U3e)(_kw("where"), _expr))  #1585 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1585 (line in Coconut source)

_insert: Parsec[Statement] = (_coconut_op_U2a_U3e)(_kw("insert into"), _made(  #1587 (line in Coconut source)
    Insert,  #1588 (line in Coconut source)
    _names("table name"),  #1589 (line in Coconut source)
    _maybe(_columns()), (_coconut_op_U3c_U7c_U3e)(  #1590 (line in Coconut source)
    label("values", _is("default values", DefaultInsertValues())),  #1591 (line in Coconut source)
    _query.__fmap__(InsertQuery))))  #1592 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1587 (line in Coconut source)

_set_clause: Parsec[SetClause] = label(  #1595 (line in Coconut source)
    "set clause", (_coconut_op_U3c_U7c_U3e)(  #1596 (line in Coconut source)
    _made(  #1597 (line in Coconut source)
        SetMultiple,  #1598 (line in Coconut source)
        _parens(_commas1(_names("column name"))), (_coconut_op_U2a_U3e)(  #1599 (line in Coconut source)
        _sym("="), _parens(_commas1(_expr)))),  #1600 (line in Coconut source)
    _made(Set, _names("column name"), (_coconut_op_U2a_U3e)(_sym("="), _expr))))  #1602 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1595 (line in Coconut source)

_update: Parsec[Statement] = (_coconut_op_U2a_U3e)(_kw("update"), _made(  #1605 (line in Coconut source)
    Update,  #1606 (line in Coconut source)
    _names("table name"),  #1607 (line in Coconut source)
    label("alias", optional((_coconut_op_U2a_U3e)(optional(_kw("as")), _name("alias")))), (_coconut_op_U2a_U3e)(  #1608 (line in Coconut source)
    _kw("set"), _commas1(_set_clause)),  #1609 (line in Coconut source)
    _condition))  #1610 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1605 (line in Coconut source)

_delete: Parsec[Statement] = (_coconut_op_U2a_U3e)(_kw("delete from"), _made(  #1613 (line in Coconut source)
    Delete,  #1614 (line in Coconut source)
    _names("table name"),  #1615 (line in Coconut source)
    optional((_coconut_op_U2a_U3e)(_maybe(_kw("as")), _name("alias"))),  #1616 (line in Coconut source)
    _condition))  #1617 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1613 (line in Coconut source)

_truncate: Parsec[Statement] = (_coconut_op_U2a_U3e)(_kw("truncate table"), _made(  #1620 (line in Coconut source)
    Truncate,  #1621 (line in Coconut source)
    _names("table name"),  #1622 (line in Coconut source)
    _or(  #1623 (line in Coconut source)
        DefaultIdentityRestart(),  #1624 (line in Coconut source)
        _one_of({  #1625 (line in Coconut source)
                "continue identity": ContinueIdentity(),  #1627 (line in Coconut source)
                "restart identity": RestartIdentity()}))))  #1628 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1620 (line in Coconut source)

_roles: Parsec[_Names] = _commas(_name("role name"))  #1634 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1634 (line in Coconut source)

_some_columns: Parsec[_Names] = option([], _parens(_commas(_name("column name"))))  #1636 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1636 (line in Coconut source)

_privileges: Parsec[T.List[PrivilegeAction]] = _commas(  #1638 (line in Coconut source)
    choice([  #1639 (line in Coconut source)
        _is("all privileges", PrivAll()), (_coconut_op_U2a_U3e)(  #1640 (line in Coconut source)
        _kw("select"), _some_columns.__fmap__(PrivSelect)),  #1641 (line in Coconut source)
        _is("delete", PrivDelete()),  #1642 (line in Coconut source)
        _is("usage", PrivUsage()),  #1643 (line in Coconut source)
        _is("trigger", PrivTrigger()),  #1644 (line in Coconut source)
        _is("execute", PrivExecute()), (_coconut_op_U2a_U3e)(  #1645 (line in Coconut source)
        _kw("insert"), _some_columns.__fmap__(PrivInsert)), (_coconut_op_U2a_U3e)(  #1646 (line in Coconut source)
        _kw("update"), _some_columns.__fmap__(PrivUpdate)), (_coconut_op_U2a_U3e)(  #1647 (line in Coconut source)
        _kw("references"), _some_columns.__fmap__(PrivReferences))]))  #1648 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1638 (line in Coconut source)

_privilege_object: Parsec[PrivilegeObject] = (_coconut_op_U2a_U3e)(_kw("on"), choice([(_coconut_op_U2a_U3e)(  #1652 (line in Coconut source)
    _kw("domain"), _names("domain name").__fmap__(PrivDomain)), (_coconut_op_U2a_U3e)(  #1653 (line in Coconut source)
    _kw("type"), _names("type name").__fmap__(PrivType)), (_coconut_op_U2a_U3e)(  #1654 (line in Coconut source)
    _kw("sequence"), _names("sequence name").__fmap__(PrivSequence)), (_coconut_op_U2a_U3e)(  #1655 (line in Coconut source)
    _kw("specific function"), _names("function name").__fmap__(PrivFunction)), (_coconut_op_U2a_U3e)(  #1656 (line in Coconut source)
    optional(_kw("table")), _names("table name").__fmap__(PrivTable))]))  #1657 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1652 (line in Coconut source)

_grant: Parsec[Statement] = (_coconut_op_U2a_U3e)(_kw("grant"), ((_coconut_op_U3c_U7c_U3e)(  #1660 (line in Coconut source)
    try_(  #1661 (line in Coconut source)
        _made(  #1662 (line in Coconut source)
            GrantPrivilege,  #1663 (line in Coconut source)
            _privileges,  #1664 (line in Coconut source)
            _privilege_object, (_coconut_op_U2a_U3e)(  #1665 (line in Coconut source)
            _kw("to"), _roles),  #1666 (line in Coconut source)
            option(WithoutGrantOption(), _is("with grant option", WithGrantOption())))),  #1667 (line in Coconut source)
    _made(  #1670 (line in Coconut source)
        GrantRole,  #1671 (line in Coconut source)
        _roles, (_coconut_op_U2a_U3e)(  #1672 (line in Coconut source)
        _kw("to"), _roles),  #1673 (line in Coconut source)
        option(WithoutAdminOption(), _is("with admin option", WithAdminOption()))))))  #1674 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1660 (line in Coconut source)

_revoke: Parsec[Statement] = (_coconut_op_U2a_U3e)(_kw("revoke"), ((_coconut_op_U3c_U7c_U3e)(  #1678 (line in Coconut source)
    try_(  #1679 (line in Coconut source)
        _made(  #1680 (line in Coconut source)
            RevokePrivilege,  #1681 (line in Coconut source)
            option(NoGrantOptionFor(), _is("grant option for", GrantOptionFor())),  #1682 (line in Coconut source)
            _privileges,  #1683 (line in Coconut source)
            _privilege_object, (_coconut_op_U2a_U3e)(  #1684 (line in Coconut source)
            _kw("from"), _roles),  #1685 (line in Coconut source)
            _behaviour)),  #1686 (line in Coconut source)
    _made(  #1689 (line in Coconut source)
        RevokeRole,  #1690 (line in Coconut source)
        option(NoAdminOptionFor(), _is("admin option for", AdminOptionFor())),  #1691 (line in Coconut source)
        _roles, (_coconut_op_U2a_U3e)(  #1692 (line in Coconut source)
        _kw("from"), _roles),  #1693 (line in Coconut source)
        _behaviour))))  #1694 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1678 (line in Coconut source)

_maybe_work: Parsec[T.Any] = _maybe(_kw("work"))  #1698 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1698 (line in Coconut source)

_statement: Parsec[Statement] = (_coconut_op_U3c_U7c_U3e)(((_coconut_op_U3c_U2a)(  #1700 (line in Coconut source)
    label(  #1701 (line in Coconut source)
        "statement",  #1702 (line in Coconut source)
        choice([(_coconut_op_U2a_U3e)(  #1703 (line in Coconut source)
            _kw("create"), choice([(_coconut_op_U2a_U3e)(  #1704 (line in Coconut source)
                _kw("schema"), _names("schema name").__fmap__(CreateSchema)), (_coconut_op_U2a_U3e)(  #1705 (line in Coconut source)
                _kw("table"), _table_definition()),  #1706 (line in Coconut source)
                _create_index,  #1707 (line in Coconut source)
                _create_view,  #1708 (line in Coconut source)
                _create_domain,  #1709 (line in Coconut source)
                _sequence(CreateSequence),  #1710 (line in Coconut source)
                _role(CreateRole), (_coconut_op_U2a_U3e)(  #1711 (line in Coconut source)
                _kw("assertion"), _made(  #1712 (line in Coconut source)
                    CreateAssertion, _names("assertion name"), _check))]))  #1713 (line in Coconut source)
                , (_coconut_op_U2a_U3e)(  #1714 (line in Coconut source)
            _kw("alter"), choice([(_coconut_op_U2a_U3e)(  #1716 (line in Coconut source)
                _kw("table"), _alter_table),  #1717 (line in Coconut source)
                _alter_domain,  #1718 (line in Coconut source)
                _sequence(AlterSequence)])), (_coconut_op_U2a_U3e)(  #1719 (line in Coconut source)
            _kw("drop"), choice([  #1721 (line in Coconut source)
                _drop("schema", DropSchema),  #1722 (line in Coconut source)
                _drop("table", DropTable),  #1723 (line in Coconut source)
                _drop("view", DropView),  #1724 (line in Coconut source)
                _drop("domain", DropDomain),  #1725 (line in Coconut source)
                _drop("sequence", DropSequence),  #1726 (line in Coconut source)
                _role(DropRole),  #1727 (line in Coconut source)
                _drop("assertion", DropAssertion)])),  #1728 (line in Coconut source)
            _delete,  #1730 (line in Coconut source)
            _truncate,  #1731 (line in Coconut source)
            _insert,  #1732 (line in Coconut source)
            _update,  #1733 (line in Coconut source)
            _is("start transaction", StartTransaction()), (_coconut_op_U2a_U3e)(  #1734 (line in Coconut source)
            _kw("savepoint"), _name("savepoint name").__fmap__(Savepoint)), (_coconut_op_U2a_U3e)(  #1735 (line in Coconut source)
            _kw("release savepoint"), _name("savepoint name").__fmap__(  #1736 (line in Coconut source)
                ReleaseSavepoint))  #1737 (line in Coconut source)
            , (_coconut_op_U3c_U2a)(  #1738 (line in Coconut source)
            _is("commit", Commit()), _maybe_work), (_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(  #1739 (line in Coconut source)
            _kw("rollback"), _maybe_work), optional((_coconut_op_U2a_U3e)(  #1740 (line in Coconut source)
                _kw("to savepoint"), _name("savepoint name"))).  #1741 (line in Coconut source)
            __fmap__(Rollback)),  #1742 (line in Coconut source)
            _grant,  #1743 (line in Coconut source)
            _revoke,  #1744 (line in Coconut source)
            _query.__fmap__(SelectStatement)])),  #1745 (line in Coconut source)
    optional(_semi))),  #1748 (line in Coconut source)
    hidden(_semi).__fmap__(const(EmptyStatement())))  #1749 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1700 (line in Coconut source)


# Running them:


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #1755 (line in Coconut source)

@_coconut_tco  #1762 (line in Coconut source)
def _parse(  #1755 (line in Coconut source)
    p: Parsec[_coconut_typevar_A_12],  #1756 (line in Coconut source)
    dialect: Dialect,  #1757 (line in Coconut source)
    filename: str,  #1758 (line in Coconut source)
    start: Maybe[(_coconut.typing.Tuple[int, int])],  #1759 (line in Coconut source)
    text: str  #1760 (line in Coconut source)
    ) -> Either[ParseError, _coconut_typevar_A_12]:  #1761 (line in Coconut source)
    return _coconut_tail_call_of(lexSQLWithPositions(dialect, True, filename, start, text).__bind__)(  #1762 (line in Coconut source)
        lambda toks: runParser((_coconut_op_U3c_U2a)(  #1763 (line in Coconut source)
            p, hidden(eof)),  #1764 (line in Coconut source)
            filename,  #1765 (line in Coconut source)
            SQLStream([  #1766 (line in Coconut source)
                    tok for tok in toks  #1768 (line in Coconut source)
                    if not (isinstance)(tok.tokenVal, (  #1769 (line in Coconut source)
                        Whitespace,  #1770 (line in Coconut source)
                        LineComment,  #1771 (line in Coconut source)
                        BlockComment))],  #1772 (line in Coconut source)
                text,  #1775 (line in Coconut source)
                start.x[0] if (isinstance)(start, Just) else 1,  #1776 (line in Coconut source)
                dialect)))  #1777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse)  #1755 (line in Coconut source)


@_coconut_tco  #1783 (line in Coconut source)
def parseQueryExpr(  #1783 (line in Coconut source)
    dialect: Dialect,  #1784 (line in Coconut source)
    filename: str,  #1785 (line in Coconut source)
    start: Maybe[(_coconut.typing.Tuple[int, int])],  #1786 (line in Coconut source)
    text: str  #1787 (line in Coconut source)
    ) -> Either[ParseError, QueryExpr]:  #1788 (line in Coconut source)
    """
    parseQueryExpr :: Dialect -> Text -> Maybe (Int, Int) -> Text -> Either ParseError QueryExpr
    -- a query, which can end with a semicolon
    """  #1792 (line in Coconut source)
    return _coconut_tail_call_of(_parse)((_coconut_op_U3c_U2a)(_query, _maybe(_semi)), dialect, filename, start, text)  #1793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseQueryExpr)  #1783 (line in Coconut source)


@_coconut_tco  #1796 (line in Coconut source)
def parseScalarExpr(  #1796 (line in Coconut source)
    dialect: Dialect,  #1797 (line in Coconut source)
    filename: str,  #1798 (line in Coconut source)
    start: Maybe[(_coconut.typing.Tuple[int, int])],  #1799 (line in Coconut source)
    text: str  #1800 (line in Coconut source)
    ) -> Either[ParseError, ScalarExpr]:  #1801 (line in Coconut source)
    """
    parseScalarExpr :: Dialect -> Text -> Maybe (Int, Int) -> Text -> Either ParseError ScalarExpr
    """  #1804 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(_expr, dialect, filename, start, text)  #1805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseScalarExpr)  #1796 (line in Coconut source)


@_coconut_tco  #1808 (line in Coconut source)
def parseStatement(  #1808 (line in Coconut source)
    dialect: Dialect,  #1809 (line in Coconut source)
    filename: str,  #1810 (line in Coconut source)
    start: Maybe[(_coconut.typing.Tuple[int, int])],  #1811 (line in Coconut source)
    text: str  #1812 (line in Coconut source)
    ) -> Either[ParseError, Statement]:  #1813 (line in Coconut source)
    """
    parseStatement :: Dialect -> Text -> Maybe (Int, Int) -> Text -> Either ParseError Statement
    -- a query is one too (a SelectStatement)
    """  #1817 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(_statement, dialect, filename, start, text)  #1818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseStatement)  #1808 (line in Coconut source)


@_coconut_tco  #1821 (line in Coconut source)
def parseStatements(  #1821 (line in Coconut source)
    dialect: Dialect,  #1822 (line in Coconut source)
    filename: str,  #1823 (line in Coconut source)
    start: Maybe[(_coconut.typing.Tuple[int, int])],  #1824 (line in Coconut source)
    text: str  #1825 (line in Coconut source)
    ) -> Either[ParseError, T.List[Statement]]:  #1826 (line in Coconut source)
    """
    parseStatements :: Dialect -> Text -> Maybe (Int, Int) -> Text -> Either ParseError [Statement]
    -- statements with semicolons between them
    """  #1830 (line in Coconut source)
    return _coconut_tail_call_of(_parse)(many(_statement), dialect, filename, start, text)  #1831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseStatements)  #1821 (line in Coconut source)


__all__ = [  #1834 (line in Coconut source)
    "parseQueryExpr",  #1835 (line in Coconut source)
    "parseScalarExpr",  #1836 (line in Coconut source)
    "parseStatement",  #1837 (line in Coconut source)
    "parseStatements",  #1838 (line in Coconut source)
    "ParseError",  #1839 (line in Coconut source)
    "prettyError"]  #1840 (line in Coconut source)
