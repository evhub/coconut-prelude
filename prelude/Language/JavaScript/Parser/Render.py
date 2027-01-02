#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb8536d04

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Language/JavaScript/Parser/Render.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.JavaScript.Parser.Render: the source of a tree. A tree that was
parsed gives exactly what it was parsed from, and one that was made or changed
gives what its annotations say.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.JavaScript.Parser.AST")  # NOQA (all of it is printed)  #10 (line in Coconut source)
from prelude.Language.JavaScript.Parser.AST import *  # NOQA (all of it is printed)  #10 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is printed)  #10 (line in Coconut source)
from prelude.Language.JavaScript.Parser.SrcLocation import TokenPn  #11 (line in Coconut source)
from prelude.Language.JavaScript.Parser.SrcLocation import moved  #11 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Token import CommentA  #12 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Token import NoComment  #12 (line in Coconut source)
from prelude.Language.JavaScript.Parser.Token import WhiteSpace  #12 (line in Coconut source)


#: What's printed for each thing: its tokens, with the fields between them.
#: Each token is after its annotation.
_SYNTAX = templates({  #17 (line in Coconut source)
    JSAnnot: "{comments}{position}",  #18 (line in Coconut source)
    JSAnnotSpace: " ",  #19 (line in Coconut source)
    JSNoAnnot: "",  #20 (line in Coconut source)
    CommentA: "{position}{text}",  #21 (line in Coconut source)
    WhiteSpace: "{position}{text}",  #22 (line in Coconut source)
    NoComment: "",  #23 (line in Coconut source)
    JSLCons: "{before}{comma},{last}",  #24 (line in Coconut source)
    JSLOne: "{only}",  #25 (line in Coconut source)
    JSLNil: "",  #26 (line in Coconut source)
    JSCTLComma: "{items}{comma},",  #27 (line in Coconut source)
    JSCTLNone: "{items}",  #28 (line in Coconut source)
    JSAstProgram: "{stmts}{annot}",  #29 (line in Coconut source)
    JSAstModule: "{items}{annot}",  #30 (line in Coconut source)
    JSAstStatement: "{stmt}{annot}",  #31 (line in Coconut source)
    JSAstExpression: "{expr}{annot}",  #32 (line in Coconut source)
    JSAstLiteral: "{literal}{annot}",  #33 (line in Coconut source)
    JSModuleImportDeclaration: "{annot}import{decl}",  #34 (line in Coconut source)
    JSModuleExportDeclaration: "{annot}export{decl}",  #35 (line in Coconut source)
    JSModuleStatementListItem: "{stmt}",  #36 (line in Coconut source)
    JSImportDeclaration: "{clause}{source}{semi}",  #37 (line in Coconut source)
    JSImportDeclarationBare: "{annot}{module}{semi}",  #38 (line in Coconut source)
    JSImportClauseDefault: "{name}",  #39 (line in Coconut source)
    JSImportClauseNameSpace: "{names}",  #40 (line in Coconut source)
    JSImportClauseNamed: "{names}",  #41 (line in Coconut source)
    JSImportClauseDefaultNameSpace: "{name}{comma},{names}",  #42 (line in Coconut source)
    JSImportClauseDefaultNamed: "{name}{comma},{names}",  #43 (line in Coconut source)
    JSFromClause: "{annot}from{quote}{module}",  #44 (line in Coconut source)
    JSImportNameSpace: "{star}{annot}as{name}",  #45 (line in Coconut source)
    JSImportsNamed: "{lb}{{{names}{rb}}}",  #46 (line in Coconut source)
    JSImportSpecifier: "{name}",  #47 (line in Coconut source)
    JSImportSpecifierAs: "{name}{annot}as{alias}",  #48 (line in Coconut source)
    JSExportFrom: "{clause}{source}{semi}",  #49 (line in Coconut source)
    JSExportLocals: "{clause}{semi}",  #50 (line in Coconut source)
    JSExport: "{stmt}{semi}",  #51 (line in Coconut source)
    JSExportClause: "{lb}{{{names}{rb}}}",  #52 (line in Coconut source)
    JSExportSpecifier: "{name}",  #53 (line in Coconut source)
    JSExportSpecifierAs: "{name}{annot}as{alias}",  #54 (line in Coconut source)
    JSStatementBlock: "{lb}{{{stmts}{rb}}}{semi}",  #55 (line in Coconut source)
    JSBreak: "{annot}break{label}{semi}",  #56 (line in Coconut source)
    JSLet: "{annot}let{decls}{semi}",  #57 (line in Coconut source)
    JSClass: "{annot}class{name}{heritage}{lb}{{{body}{rb}}}{semi}",  #58 (line in Coconut source)
    JSConstant: "{annot}const{decls}{semi}",  #59 (line in Coconut source)
    JSContinue: "{annot}continue{label}{semi}",  #60 (line in Coconut source)
    JSDoWhile: "{annot}do{body}{loop}while{lb}({cond}{rb}){semi}",  #61 (line in Coconut source)
    JSFor: "{annot}for{lb}({init}{semi1};{cond}{semi2};{step}{rb}){body}",  #62 (line in Coconut source)
    JSForIn: "{annot}for{lb}({target}{op}{subject}{rb}){body}",  #63 (line in Coconut source)
    JSForVar: "{annot}for{lb}({var}var{init}{semi1};{cond}{semi2};{step}{rb}){body}",  #64 (line in Coconut source)
    JSForVarIn: "{annot}for{lb}({var}var{target}{op}{subject}{rb}){body}",  #65 (line in Coconut source)
    JSForLet: "{annot}for{lb}({var}let{init}{semi1};{cond}{semi2};{step}{rb}){body}",  #66 (line in Coconut source)
    JSForLetIn: "{annot}for{lb}({var}let{target}{op}{subject}{rb}){body}",  #67 (line in Coconut source)
    JSForLetOf: "{annot}for{lb}({var}let{target}{op}{subject}{rb}){body}",  #68 (line in Coconut source)
    JSForConst: "{annot}for{lb}({var}const{init}{semi1};{cond}{semi2};{step}{rb}){body}",  #69 (line in Coconut source)
    JSForConstIn: "{annot}for{lb}({var}const{target}{op}{subject}{rb}){body}",  #70 (line in Coconut source)
    JSForConstOf: "{annot}for{lb}({var}const{target}{op}{subject}{rb}){body}",  #71 (line in Coconut source)
    JSForOf: "{annot}for{lb}({target}{op}{subject}{rb}){body}",  #72 (line in Coconut source)
    JSForVarOf: "{annot}for{lb}({var}var{target}{op}{subject}{rb}){body}",  #73 (line in Coconut source)
    JSAsyncFunction: "{annot}async{function}function{name}{lb}({params}{rb}){body}{semi}",  #74 (line in Coconut source)
    JSFunction: "{annot}function{name}{lb}({params}{rb}){body}{semi}",  #75 (line in Coconut source)
    JSGenerator: "{annot}function{star}*{name}{lb}({params}{rb}){body}{semi}",  #76 (line in Coconut source)
    JSIf: "{annot}if{lb}({cond}{rb}){body}",  #77 (line in Coconut source)
    JSIfElse: "{annot}if{lb}({cond}{rb}){body}{otherwise}else{rest}",  #78 (line in Coconut source)
    JSLabelled: "{label}{colon}:{body}",  #79 (line in Coconut source)
    JSEmptyStatement: "{annot};",  #80 (line in Coconut source)
    JSExpressionStatement: "{expr}{semi}",  #81 (line in Coconut source)
    JSAssignStatement: "{target}{op}{value}{semi}",  #82 (line in Coconut source)
    JSMethodCall: "{func}{lb}({args}{rb}){semi}",  #83 (line in Coconut source)
    JSReturn: "{annot}return{value}{semi}",  #84 (line in Coconut source)
    JSSwitch: "{annot}switch{lp}({subject}{rp}){lb}{{{parts}{rb}}}{semi}",  #85 (line in Coconut source)
    JSThrow: "{annot}throw{value}{semi}",  #86 (line in Coconut source)
    JSTry: "{annot}try{body}{catches}{ending}",  #87 (line in Coconut source)
    JSVariable: "{annot}var{decls}{semi}",  #88 (line in Coconut source)
    JSWhile: "{annot}while{lb}({cond}{rb}){body}",  #89 (line in Coconut source)
    JSWith: "{annot}with{lb}({subject}{rb}){body}{semi}",  #90 (line in Coconut source)
    JSIdentifier: "{annot}{name}",  #91 (line in Coconut source)
    JSDecimal: "{annot}{literal}",  #92 (line in Coconut source)
    JSLiteral: "{annot}{literal}",  #93 (line in Coconut source)
    JSHexInteger: "{annot}{literal}",  #94 (line in Coconut source)
    JSOctal: "{annot}{literal}",  #95 (line in Coconut source)
    JSStringLiteral: "{annot}{literal}",  #96 (line in Coconut source)
    JSRegEx: "{annot}{literal}",  #97 (line in Coconut source)
    JSArrayLiteral: "{lb}[{elements}{rb}]",  #98 (line in Coconut source)
    JSAssignExpression: "{target}{op}{value}",  #99 (line in Coconut source)
    JSAwaitExpression: "{annot}await{expr}",  #100 (line in Coconut source)
    JSCallExpression: "{func}{lb}({args}{rb})",  #101 (line in Coconut source)
    JSCallExpressionDot: "{expr}{dot}.{name}",  #102 (line in Coconut source)
    JSCallExpressionSquare: "{expr}{lb}[{index_}{rb}]",  #103 (line in Coconut source)
    JSClassExpression: "{annot}class{name}{heritage}{lb}{{{body}{rb}}}",  #104 (line in Coconut source)
    JSCommaExpression: "{left}{comma},{right}",  #105 (line in Coconut source)
    JSExpressionBinary: "{left}{op}{right}",  #106 (line in Coconut source)
    JSExpressionParen: "{lb}({expr}{rb})",  #107 (line in Coconut source)
    JSExpressionPostfix: "{expr}{op}",  #108 (line in Coconut source)
    JSExpressionTernary: "{cond}{hook}?{yes}{colon}:{no}",  #109 (line in Coconut source)
    JSArrowExpression: "{params}{arrow}=>{body}",  #110 (line in Coconut source)
    JSFunctionExpression: "{annot}function{name}{lb}({params}{rb}){body}",  #111 (line in Coconut source)
    JSGeneratorExpression: "{annot}function{star}*{name}{lb}({params}{rb}){body}",  #112 (line in Coconut source)
    JSMemberDot: "{expr}{dot}.{name}",  #113 (line in Coconut source)
    JSMemberExpression: "{func}{lb}({args}{rb})",  #114 (line in Coconut source)
    JSMemberNew: "{annot}new{func}{lb}({args}{rb})",  #115 (line in Coconut source)
    JSMemberSquare: "{expr}{lb}[{index_}{rb}]",  #116 (line in Coconut source)
    JSNewExpression: "{annot}new{expr}",  #117 (line in Coconut source)
    JSObjectLiteral: "{lb}{{{properties}{rb}}}",  #118 (line in Coconut source)
    JSSpreadExpression: "{annot}...{expr}",  #119 (line in Coconut source)
    JSTemplateLiteral: "{tag}{annot}{start}{parts}",  #120 (line in Coconut source)
    JSUnaryExpression: "{op}{expr}",  #121 (line in Coconut source)
    JSVarInitExpression: "{target}{init}",  #122 (line in Coconut source)
    JSYieldExpression: "{annot}yield{expr}",  #123 (line in Coconut source)
    JSYieldFromExpression: "{annot}yield{star}*{expr}",  #124 (line in Coconut source)
    JSUnparenthesizedArrowParameter: "{name}",  #125 (line in Coconut source)
    JSParenthesizedArrowParameterList: "{lb}({params}{rb})",  #126 (line in Coconut source)
    JSSemi: "{annot};",  #127 (line in Coconut source)
    JSCatch: "{annot}catch{lb}({name}{rb}){body}",  #128 (line in Coconut source)
    JSCatchIf: "{annot}catch{lb}({name}{condition}if{cond}{rb}){body}",  #129 (line in Coconut source)
    JSFinally: "{annot}finally{body}",  #130 (line in Coconut source)
    JSNoFinally: "",  #131 (line in Coconut source)
    JSBlock: "{lb}{{{stmts}{rb}}}",  #132 (line in Coconut source)
    JSCase: "{annot}case{expr}{colon}:{stmts}",  #133 (line in Coconut source)
    JSDefault: "{annot}default{colon}:{stmts}",  #134 (line in Coconut source)
    JSVarInit: "{annot}={value}",  #135 (line in Coconut source)
    JSPropertyNameandValue: "{name}{colon}:{values}",  #136 (line in Coconut source)
    JSPropertyIdentRef: "{annot}{name}",  #137 (line in Coconut source)
    JSObjectMethod: "{method_}",  #138 (line in Coconut source)
    JSMethodDefinition: "{name}{lb}({params}{rb}){body}",  #139 (line in Coconut source)
    JSGeneratorMethodDefinition: "{annot}*{name}{lb}({params}{rb}){body}",  #140 (line in Coconut source)
    JSPropertyAccessor: "{accessor}{name}{lb}({params}{rb}){body}",  #141 (line in Coconut source)
    JSPropertyIdent: "{annot}{name}",  #142 (line in Coconut source)
    JSPropertyString: "{annot}{name}",  #143 (line in Coconut source)
    JSPropertyNumber: "{annot}{name}",  #144 (line in Coconut source)
    JSPropertyComputed: "{lb}[{expr}{rb}]",  #145 (line in Coconut source)
    JSAccessorGet: "{annot}get",  #146 (line in Coconut source)
    JSAccessorSet: "{annot}set",  #147 (line in Coconut source)
    JSIdentName: "{annot}{name}",  #148 (line in Coconut source)
    JSIdentNone: "",  #149 (line in Coconut source)
    JSArrayElement: "{expr}",  #150 (line in Coconut source)
    JSArrayComma: "{annot},",  #151 (line in Coconut source)
    JSTemplatePart: "{expr}{rb}{rest}",  #152 (line in Coconut source)
    JSExtends: "{annot}extends{expr}",  #153 (line in Coconut source)
    JSClassInstanceMethod: "{method_}",  #154 (line in Coconut source)
    JSClassStaticMethod: "{annot}static{method_}",  #155 (line in Coconut source)
    JSClassSemi: "{annot};",  #156 (line in Coconut source)
    JSBinOpAnd: "{annot}&&",  #157 (line in Coconut source)
    JSBinOpBitAnd: "{annot}&",  #158 (line in Coconut source)
    JSBinOpBitOr: "{annot}|",  #159 (line in Coconut source)
    JSBinOpBitXor: "{annot}^",  #160 (line in Coconut source)
    JSBinOpDivide: "{annot}/",  #161 (line in Coconut source)
    JSBinOpEq: "{annot}==",  #162 (line in Coconut source)
    JSBinOpGe: "{annot}>=",  #163 (line in Coconut source)
    JSBinOpGt: "{annot}>",  #164 (line in Coconut source)
    JSBinOpIn: "{annot}in",  #165 (line in Coconut source)
    JSBinOpInstanceOf: "{annot}instanceof",  #166 (line in Coconut source)
    JSBinOpLe: "{annot}<=",  #167 (line in Coconut source)
    JSBinOpLsh: "{annot}<<",  #168 (line in Coconut source)
    JSBinOpLt: "{annot}<",  #169 (line in Coconut source)
    JSBinOpMinus: "{annot}-",  #170 (line in Coconut source)
    JSBinOpMod: "{annot}%",  #171 (line in Coconut source)
    JSBinOpNeq: "{annot}!=",  #172 (line in Coconut source)
    JSBinOpOf: "{annot}of",  #173 (line in Coconut source)
    JSBinOpOr: "{annot}||",  #174 (line in Coconut source)
    JSBinOpPlus: "{annot}+",  #175 (line in Coconut source)
    JSBinOpRsh: "{annot}>>",  #176 (line in Coconut source)
    JSBinOpStrictEq: "{annot}===",  #177 (line in Coconut source)
    JSBinOpStrictNeq: "{annot}!==",  #178 (line in Coconut source)
    JSBinOpTimes: "{annot}*",  #179 (line in Coconut source)
    JSBinOpUrsh: "{annot}>>>",  #180 (line in Coconut source)
    JSUnaryOpDecr: "{annot}--",  #181 (line in Coconut source)
    JSUnaryOpDelete: "{annot}delete",  #182 (line in Coconut source)
    JSUnaryOpIncr: "{annot}++",  #183 (line in Coconut source)
    JSUnaryOpMinus: "{annot}-",  #184 (line in Coconut source)
    JSUnaryOpNot: "{annot}!",  #185 (line in Coconut source)
    JSUnaryOpPlus: "{annot}+",  #186 (line in Coconut source)
    JSUnaryOpTilde: "{annot}~",  #187 (line in Coconut source)
    JSUnaryOpTypeof: "{annot}typeof",  #188 (line in Coconut source)
    JSUnaryOpVoid: "{annot}void",  #189 (line in Coconut source)
    JSAssign: "{annot}=",  #190 (line in Coconut source)
    JSTimesAssign: "{annot}*=",  #191 (line in Coconut source)
    JSDivideAssign: "{annot}/=",  #192 (line in Coconut source)
    JSModAssign: "{annot}%=",  #193 (line in Coconut source)
    JSPlusAssign: "{annot}+=",  #194 (line in Coconut source)
    JSMinusAssign: "{annot}-=",  #195 (line in Coconut source)
    JSLshAssign: "{annot}<<=",  #196 (line in Coconut source)
    JSRshAssign: "{annot}>>=",  #197 (line in Coconut source)
    JSUrshAssign: "{annot}>>>=",  #198 (line in Coconut source)
    JSBwAndAssign: "{annot}&=",  #199 (line in Coconut source)
    JSBwXorAssign: "{annot}^=",  #200 (line in Coconut source)
    JSBwOrAssign: "{annot}|=",  #201 (line in Coconut source)
    JSSemiAuto: "",  #202 (line in Coconut source)
    JSVarInitNone: "",  #203 (line in Coconut source)
    JSExtendsNone: "",  #204 (line in Coconut source)
    Just: "{x}",  #205 (line in Coconut source)
    Nothing: ""})  #206 (line in Coconut source)


def renderToString(tree: JSNode) -> str:  #210 (line in Coconut source)
    """
    renderToString :: JSAST -> String
    -- also of any part of a tree
    """  #214 (line in Coconut source)
    return "".join((map)(_coconut.operator.itemgetter((1)), scan(_printed, sourceOf(tree), ((1, 1), ""))))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderToString)  #210 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def renderJS(tree: JSNode) -> str:  #218 (line in Coconut source)
    """
    renderJS :: JSAST -> Builder
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(renderToString)(tree)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderJS)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def renderToText(tree: JSNode) -> str:  #225 (line in Coconut source)
    """
    renderToText :: JSAST -> Text
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of(renderToString)(tree)  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderToText)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def sourceOf(tree: T.Any) -> _coconut.typing.Iterable[(_coconut.typing.Union[str, TokenPn])]:  #232 (line in Coconut source)
    """-- a tree's tokens, and the places where they should be"""  #233 (line in Coconut source)
    return _coconut_tail_call_of(filter)((_coconut_complex_partial(_coconut.operator.ne, {1: ""}, 2, ())), leavesOf(_parts, tree))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceOf)  #232 (line in Coconut source)


if TYPE_CHECKING:  #237 (line in Coconut source)
    def _parts(x: T.Any) -> _coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]:  #237 (line in Coconut source)

        _coconut_case_item_0 = x  #239 (line in Coconut source)
        if _coconut.bool():  #239 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #239 (line in Coconut source)
            return None  #239 (line in Coconut source)
        _coconut_case_item_1 = x  #240 (line in Coconut source)
        if _coconut.bool():  #240 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #240 (line in Coconut source)
            if type(_coconut_case_x_1) not in _SYNTAX:  #240 (line in Coconut source)
                return _coconut_case_x_1  #240 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #241 (line in Coconut source)
        return [  #241 (line in Coconut source)
            part  #242 (line in Coconut source)
            for text, name, _ in _SYNTAX[type(_coconut_case_x_2)]  #243 (line in Coconut source)
            for part in ((text,) if name is None else (text, getattr(_coconut_case_x_2, name)))]  #244 (line in Coconut source)


else:  #237 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": '_coconut.typing.Optional[_coconut.typing.Sequence[T.Any]]'})  #237 (line in Coconut source)
    def _parts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #237 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #237 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #237 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #237 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #237 (line in Coconut source)
        if not _coconut_match_check_0:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #239 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, (str, TokenPn)):  #239 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #239 (line in Coconut source)
                    if not _coconut_match_kwargs:  #239 (line in Coconut source)
                        _coconut_match_check_0 = True  #239 (line in Coconut source)
            if _coconut_match_check_0:  #239 (line in Coconut source)
                x = _coconut_match_set_name_x  #239 (line in Coconut source)

                return None  #239 (line in Coconut source)

        if not _coconut_match_check_0:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #240 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, (list, tuple)):  #240 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #240 (line in Coconut source)
                    if not _coconut_match_kwargs:  #240 (line in Coconut source)
                        _coconut_match_check_0 = True  #240 (line in Coconut source)
            if _coconut_match_check_0:  #240 (line in Coconut source)
                x = _coconut_match_set_name_x  #240 (line in Coconut source)
                if type(x) not in _SYNTAX:  #240 (line in Coconut source)

                    return x  #240 (line in Coconut source)
                else:  #240 (line in Coconut source)
                    _coconut_match_check_0 = False  #240 (line in Coconut source)

        if not _coconut_match_check_0:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #241 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #241 (line in Coconut source)
                if not _coconut_match_kwargs:  #241 (line in Coconut source)
                    _coconut_match_check_0 = True  #241 (line in Coconut source)
            if _coconut_match_check_0:  #241 (line in Coconut source)
                x = _coconut_match_set_name_x  #241 (line in Coconut source)

                return [part  #242 (line in Coconut source)
                    for text, name, _ in _SYNTAX[type(x)]  #243 (line in Coconut source)
                    for part in ((text,) if name is None else (text, getattr(x, name)))]  #244 (line in Coconut source)



        if _coconut_match_check_0 is False:  #237 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _parts', _coconut_match_args, _coconut_match_kwargs)  #237 (line in Coconut source)




if TYPE_CHECKING:  #248 (line in Coconut source)
    def _printed(state: (_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), str]), x: _coconut.typing.Union[str, TokenPn]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), str]):  #248 (line in Coconut source)
        """
    The line and column after something, and what's printed for it: a place
    gives the lines and spaces that are missing until there, if there are any.
    """  #248 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, TokenPn, 'TokenPn', 3)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #254 (line in Coconut source)
        _coconut_case_item_2 = state  #254 (line in Coconut source)
        if _coconut.isinstance(x, str) and _coconut.bool():  #254 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #254 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #254 (line in Coconut source)
            place = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #254 (line in Coconut source)
            text = x  #254 (line in Coconut source)
            return (moved(place, text), text)  #254 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((state,)))  #255 (line in Coconut source)
        _coconut_case_item_3 = state  #255 (line in Coconut source)
        if _coconut.isinstance(x, TokenPn) and _coconut.bool():  #255 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #255 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #255 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #255 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #255 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #255 (line in Coconut source)
            line = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #255 (line in Coconut source)
            column = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #255 (line in Coconut source)
            to_line = _coconut.data_fields_tuple(_coconut.fields_of(TokenPn)(x))[1]  #255 (line in Coconut source)
            to_column = _coconut.data_fields_tuple(_coconut.fields_of(TokenPn)(x))[2]  #255 (line in Coconut source)
            _coconut_where_start_0 = 1 if line < to_line else column  #259 (line in Coconut source)


            return ((max(line, to_line), max(_coconut_where_start_0, to_column)),  #256 (line in Coconut source)
                "\n" * (to_line - line) + " " * (to_column - _coconut_where_start_0))  #257 (line in Coconut source)

        raise _coconut.NotImplementedError  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    @_coconut_match_params('2 state, x', {"state": '(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), str])', "x": '_coconut.typing.Union[str, TokenPn]', "return": '(_coconut.typing.Tuple[(_coconut.typing.Tuple[int, int]), str])'})  #248 (line in Coconut source)
    def _printed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #248 (line in Coconut source)
        """
    The line and column after something, and what's printed for it: a place
    gives the lines and spaces that are missing until there, if there are any.
    """  #248 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #248 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #248 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #248 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #248 (line in Coconut source)
        if not _coconut_match_check_1:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #254 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #254 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2):  #254 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_3[0]  #254 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_4, str):  #254 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_4  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_1 = True  #254 (line in Coconut source)
            if _coconut_match_check_1:  #254 (line in Coconut source)
                place = _coconut_match_set_name_place  #254 (line in Coconut source)
                text = _coconut_match_set_name_text  #254 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #254 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((place, _), text `isinstance` str)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #254 (line in Coconut source)

                return (moved(place, text), text)  #254 (line in Coconut source)

        if not _coconut_match_check_1:  #255 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #255 (line in Coconut source)
            if _coconut_match_args_len == 2:  #255 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #255 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #255 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2) and (_coconut.isinstance(_coconut_match_temp_6, TokenPn if TYPE_CHECKING or _coconut_type(TokenPn) is _coconut_type else _coconut_checkable(TokenPn))):  #255 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5[0]  #255 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, TokenPn, 'TokenPn', 3)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2) and (_coconut_match_temp_8 is not None):  #255 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_temp_7[0]  #255 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_7[1]  #255 (line in Coconut source)
                        _coconut_match_set_name_to_line = _coconut_match_temp_8[1]  #255 (line in Coconut source)
                        _coconut_match_set_name_to_column = _coconut_match_temp_8[2]  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_1 = True  #255 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #255 (line in Coconut source)
                        _coconut_match_check_1 = None  #255 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, TokenPn, 'TokenPn', 3, ())  #255 (line in Coconut source)
            if _coconut_match_check_1:  #255 (line in Coconut source)
                line = _coconut_match_set_name_line  #255 (line in Coconut source)
                column = _coconut_match_set_name_column  #255 (line in Coconut source)
                to_line = _coconut_match_set_name_to_line  #255 (line in Coconut source)
                to_column = _coconut_match_set_name_to_column  #255 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #255 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(((line, column), _), TokenPn(_, to_line, to_column))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #255 (line in Coconut source)

                _coconut_where_start_0 = 1 if line < to_line else column  #259 (line in Coconut source)


                return ((max(line, to_line), max(_coconut_where_start_0, to_column)),  #256 (line in Coconut source)
                    "\n" * (to_line - line) + " " * (to_column - _coconut_where_start_0))  #257 (line in Coconut source)


        if not _coconut_match_check_1:  #248 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _printed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #248 (line in Coconut source)




__all__ = [  #262 (line in Coconut source)
    "renderJS",  #263 (line in Coconut source)
    "renderToString",  #264 (line in Coconut source)
    "renderToText",  #265 (line in Coconut source)
    "sourceOf"]  #266 (line in Coconut source)
