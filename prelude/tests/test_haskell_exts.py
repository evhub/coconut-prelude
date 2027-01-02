#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6355ad4b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_haskell_exts.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Language.Haskell.Exts, which the package's own examples check: their
trees and pretty printing are compared with Haskell's, by their hashes, and
the exact printer has to give back the same files.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import hashlib  #7 (line in Coconut source)
import re  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude.base.foldable import toList  #13 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.show import show  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #17 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Language.Haskell.Exts")  # NOQA (all of it is tested)  #18 (line in Coconut source)
from prelude.Language.Haskell.Exts import *  # NOQA (all of it is tested)  #18 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #18 (line in Coconut source)
from prelude.Language.Haskell.Exts import _coconut_op_U3d_U7e_U3d  #19 (line in Coconut source)
from prelude.Language.Preprocessor.Unlit import unlit  #20 (line in Coconut source)
from prelude.tests.haskell_examples import FILES  #21 (line in Coconut source)
from prelude.tests.haskell_examples import HASHES  #21 (line in Coconut source)
from prelude.tests.helpers import raised  #22 (line in Coconut source)


@_coconut_tco  #25 (line in Coconut source)
def ok(found: T.Any) -> T.Any:  #25 (line in Coconut source)
    """What was parsed, whose constructor only the test knows."""  #26 (line in Coconut source)
    return _coconut_tail_call_of(fromParseResult)(found)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ok)  #25 (line in Coconut source)


def digest(text: str) -> str:  #30 (line in Coconut source)
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(digest)  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def mode_of(name: str) -> ParseMode:  #33 (line in Coconut source)
    return _coconut_tail_call_of(ParseMode)(parseFilename=f"tests/examples/{name}")  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mode_of)  #33 (line in Coconut source)


@memoize()  #36 (line in Coconut source)
@_coconut_tco  #37 (line in Coconut source)
@_coconut_lazy_annotated  #37 (line in Coconut source)
def parsed(name: str) -> T.Any:  #37 (line in Coconut source)
    return _coconut_tail_call_of(parseFileContentsWithComments)(  #37 (line in Coconut source)
        mode_of(name), FILES[name])  #38 (line in Coconut source)



def printed(name: str) -> str:  #42 (line in Coconut source)
    """What the tests of the package write: each character's last eight bits."""  #43 (line in Coconut source)
    found = parsed(name).__fmap__(_coconut.operator.itemgetter((0)))  #44 (line in Coconut source)
    text = prettyPrint(found.x) if (isinstance)(found, ParseOk) else show(found)  #45 (line in Coconut source)
    return "".join([chr(ord(c) & 255) for c in text]) + "\n"  #46 (line in Coconut source)


# The package's tests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(printed)  #42 (line in Coconut source)


def test_trees():  #52 (line in Coconut source)
    assert [  #53 (line in Coconut source)
        name for name, (tree, _) in HASHES.items()  #54 (line in Coconut source)
        if digest(re.sub(r"[\s()]", "", show(parsed(name)))) != tree  #55 (line in Coconut source)
        ] == []  #56 (line in Coconut source)



def test_pretty_printer():  #59 (line in Coconut source)
    assert [  #60 (line in Coconut source)
        name for name, (_, pretty) in HASHES.items() if digest(printed(name)) != pretty  #61 (line in Coconut source)
        ] == []  #62 (line in Coconut source)



def test_exact_printer():  #65 (line in Coconut source)
    # These have things that the syntax doesn't keep: Unicode's arrows, tabs, a
    # hexadecimal fixity, and other ways to write pragmas and quotations.
    assert sorted(  #68 (line in Coconut source)
        (name for name in FILES  #69 (line in Coconut source)
        for result in [parsed(name),] if  #70 (line in Coconut source)
        (isinstance)(result, ParseOk) and exactPrint(*result.x) != FILES[name])  #71 (line in Coconut source)
        ) == [  #72 (line in Coconut source)
        "HexPrec.hs",  #73 (line in Coconut source)
        "QuasiQuoteOld.hs",  #74 (line in Coconut source)
        "SpecializeInstance.hs",  #75 (line in Coconut source)
        "StarInType.hs",  #76 (line in Coconut source)
        "THTypedSplices.hs",  #77 (line in Coconut source)
        "TabWhitespace.hs",  #78 (line in Coconut source)
        "Unicode.hs",  #79 (line in Coconut source)
        "UnicodeArrow.hs",  #80 (line in Coconut source)
        "UnicodeRelation.hs",  #81 (line in Coconut source)
        "UnicodeSubscript.hs",  #82 (line in Coconut source)
        "UnicodeSuperscript.hs",  #83 (line in Coconut source)
        "UnicodeSyntax.hs"]  #84 (line in Coconut source)



def test_printed_programs_parse():  #88 (line in Coconut source)
    # Haskell's printer has the same trouble with these.
    found = {name: parsed(name) for name in FILES}  #90 (line in Coconut source)
    again = {  #91 (line in Coconut source)
        name: (result.x[0], parseFileContents(prettyPrint(result.x[0])))  #92 (line in Coconut source)
        for name, result in found.items() if (isinstance)(result, ParseOk)}  #93 (line in Coconut source)
    assert sum(  #95 (line in Coconut source)
        ((isinstance)(other, ParseOk) and (_coconut_op_U3d_U7e_U3d)(module, other.x)  #96 (line in Coconut source)
        for module, other in again.values())  #97 (line in Coconut source)
        ) > 170  #98 (line in Coconut source)


# Expressions and the rest:



def test_expressions():  #104 (line in Coconut source)
    assert parseExp("f . g $ x").__fmap__(prettyPrint) == ParseOk("f . g $ x")  #105 (line in Coconut source)
    assert ok(parseExp("1 + 2 * 3")).__fmap__(const(())) == InfixApp((),  #106 (line in Coconut source)
        intE(1),  #108 (line in Coconut source)
        op(sym("+")),  #109 (line in Coconut source)
        InfixApp((), intE(2), op(sym("*")), intE(3)))  #110 (line in Coconut source)



def test_errors():  #114 (line in Coconut source)
    assert parseExp("(1") == ParseFailed(  #115 (line in Coconut source)
        SrcLoc("<unknown>.hs", 1, 3), "Parse error: EOF")  #116 (line in Coconut source)
    assert (isinstance)(parseExp("a == b == c"), ParseFailed)  #118 (line in Coconut source)
    assert (isinstance)(parseExp(r"\case 1 -> 2"), ParseFailed)  #119 (line in Coconut source)
    assert raised(lambda: fromParseResult(parseExp(")"))) is not None  #120 (line in Coconut source)



def test_extensions():  #123 (line in Coconut source)
    mode = ParseMode(extensions=[EnableExtension(LambdaCase),])  #124 (line in Coconut source)
    assert (isinstance)(ok(parseExpWithMode(mode, r"\case 1 -> 2")), LCase)  #125 (line in Coconut source)



def test_fixities():  #128 (line in Coconut source)
    mode = ParseMode(fixities=Just([*infixl_(6, ["<+>",]), *infixr_(5, ["`to`",])]))  #129 (line in Coconut source)
    exp = ok(parseExpWithMode(mode, "a <+> b `to` c <+> d"))  #130 (line in Coconut source)
    assert prettyPrint(exp.left) == "a <+> b" and prettyPrint(exp.right) == "c <+> d"  #131 (line in Coconut source)
    plain = ok(parseExpWithMode(ParseMode(fixities=nothing), "1 * 2 + 3 * 4"))  #132 (line in Coconut source)
    assert prettyPrint(plain.left) == "1 * 2 + 3"  #133 (line in Coconut source)



def test_other_parts():  #136 (line in Coconut source)
    assert (isinstance)(ok(parseType("Maybe a -> [b]")), TyFun)  #137 (line in Coconut source)
    assert (isinstance)(ok(parsePat("x@(Just _)")), PAsPat)  #138 (line in Coconut source)
    assert (isinstance)(ok(parseDecl("data T = A | B deriving Show")), DataDecl)  #139 (line in Coconut source)
    assert (isinstance)(ok(parseStmt("x <- getLine")), Generator)  #140 (line in Coconut source)
    assert ok(parseImportDecl("import qualified Data.Map as M")).importQualified  #141 (line in Coconut source)



def test_annotations():  #144 (line in Coconut source)
    exp = ok(parseExp("f x"))  #145 (line in Coconut source)
    assert [l.srcInfoSpan.srcSpanStartColumn for l in toList(exp)] == [  #146 (line in Coconut source)
        1,  #147 (line in Coconut source)
        1,  #148 (line in Coconut source)
        1,  #149 (line in Coconut source)
        1,  #150 (line in Coconut source)
        3,  #151 (line in Coconut source)
        3,  #152 (line in Coconut source)
        3]  #153 (line in Coconut source)
    assert (_coconut_op_U3d_U7e_U3d)(exp, ok(parseExp("f  (\n x)".replace("(", "").replace(")", ""))))  #155 (line in Coconut source)
    assert not (_coconut_op_U3d_U7e_U3d)(exp, ok(parseExp("f y")))  #156 (line in Coconut source)



def test_top_of_a_file():  #159 (line in Coconut source)
    text = "{-# LANGUAGE Haskell98, GADTs #-}\n{-# LANGUAGE NoCPP #-}\nmodule A.B where\nx = = 1\n"  #160 (line in Coconut source)
    assert readExtensions(text) == Just((  #161 (line in Coconut source)
        Just(Haskell98()), [DisableExtension(CPP), EnableExtension(GADTs)]))  #162 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and NonGreedy[PragmasAndModuleName[SrcSpanInfo]]  #164 (line in Coconut source)
    found: T.Any = parse(_coconut.Annotated['NonGreedy[PragmasAndModuleName[SrcSpanInfo]]', _coconut_type_expr_0], text)  #164 (line in Coconut source)
    assert prettyPrint(fromJust(found.x.unNonGreedy.name)) == "A.B"  #165 (line in Coconut source)



def test_files(tmp_path):  #168 (line in Coconut source)
    path = tmp_path / "Main.hs"  #169 (line in Coconut source)
    path.write_text("#!/usr/bin/env runghc\nmain = pure ()\n", encoding="utf-8")  #170 (line in Coconut source)
    found: T.Any = unIO(parseFile(str(path)))  #171 (line in Coconut source)
    assert prettyPrint(found.x) == "main = pure ()"  #172 (line in Coconut source)
    literate = tmp_path / "Main.lhs"  #173 (line in Coconut source)
    literate.write_text(  #174 (line in Coconut source)
        "A program:\n\n> main = pure ()\n\nThat's all.\n", encoding="utf-8")  #175 (line in Coconut source)
    assert prettyPrint(ok(unIO(parseFile(str(literate))))) == "main = pure ()"  #177 (line in Coconut source)



def test_unlit():  #180 (line in Coconut source)
    assert unlit("A.lhs", "\\begin{code}\nx = 1\n\\end{code}\n").strip() == "x = 1"  #181 (line in Coconut source)
    assert raised(lambda: unlit("A.lhs", "text\n> x = 1\n")) is not None  #182 (line in Coconut source)



def test_unknown_pragmas():  #185 (line in Coconut source)
    text = "{-# HLINT ignore #-}\n-- text\nx = 1\n"  #186 (line in Coconut source)
    found = ok(parseFileContentsWithCommentsAndPragmas(defaultParseMode, text))  #187 (line in Coconut source)
    assert [c.text for c in found[1]] == [" text",]  #188 (line in Coconut source)
    assert [p.text for p in found[2]] == [" HLINT ignore ",]  #189 (line in Coconut source)



def test_haddock():  #192 (line in Coconut source)
    text = (  #193 (line in Coconut source)
        "-- Not one.\nmodule M where\n-- | The first.\n-- Goes on.\nf = 1 -- ^ After it.\n"  #194 (line in Coconut source)
        + "g = 2 -- Goes nowhere.\n")  #195 (line in Coconut source)
    module = associateHaddock(*ok(parseFileContentsWithComments(defaultParseMode, text)))  #197 (line in Coconut source)
    assert [c.text for c in module.decls[0].ann[1]] == [" | The first.", " Goes on."]  #198 (line in Coconut source)
    assert [c.text for _, comments in toList(module) for c in comments] == [  #199 (line in Coconut source)
        " | The first.", " Goes on.", " ^ After it."]  #200 (line in Coconut source)



def test_tokens():  #204 (line in Coconut source)
    tokens = [t.unLoc for t in ok(lexTokenStream("f (x, 'a') -- text"))]  #205 (line in Coconut source)
    assert tokens == [  #206 (line in Coconut source)
        VarId("f"), LeftParen(), VarId("x"), Comma(), Character(("a", "a")), RightParen()]  #207 (line in Coconut source)


# Building and printing:



def test_build():  #214 (line in Coconut source)
    x, y = name("x"), name("y")  #215 (line in Coconut source)
    plus = infixApp(var(x), op(sym("+")), intE(1))  #216 (line in Coconut source)
    assert prettyPrint(lamE([pvar(x),], plus)) == r"\ x -> x + 1"  #217 (line in Coconut source)
    assert prettyPrint(appFun(function("f"), [strE('a\n"'), charE("'"), eList])) == (  #218 (line in Coconut source)
        r'''f "a\n\"" '\'' []''')  #219 (line in Coconut source)
    assert prettyPrint(intP(-3)) == "-3"  #221 (line in Coconut source)
    assert (  #222 (line in Coconut source)
        prettyPrint(letE([nameBind(x, intE(1)),], paren(plus))) == "let x = 1 in (x + 1)")  #223 (line in Coconut source)
    assert prettyPrint(simpleFun(y, x, varTuple([x, y]))) == "y x = (x, y)"  #225 (line in Coconut source)
    assert prettyPrint(  #226 (line in Coconut source)
        doE([  #227 (line in Coconut source)
                genStmt(wildcard, function("get")),  #229 (line in Coconut source)
                letStmt([nameBind(y, intE(2)),]),  #230 (line in Coconut source)
                qualStmt(var(y))])  #231 (line in Coconut source)
        ) == "do _ <- get\n   let y = 2\n   y"  #234 (line in Coconut source)
    assert prettyPrint(caseE(var(x), [  #235 (line in Coconut source)
        alt(metaConPat("Just", [pvar(y),]), var(y)),  #236 (line in Coconut source)
        altGW(wildcard, [qualStmt(var(x)),], intE(0), binds([nameBind(y, intE(1)),]))  #237 (line in Coconut source)
        ])) == "case x of\n    Just y -> y\n    _ | x -> 0\n      where y = 1"  #238 (line in Coconut source)
    assert genNames("a", 2) == [name("a1"), name("a2")]  #239 (line in Coconut source)



def test_built_programs_parse():  #242 (line in Coconut source)
    exp = lamE([pTuple([pvar(name("x")), intP(1)]),], tuple_([strE("\x01b"), listE([])]))  #243 (line in Coconut source)
    assert (_coconut_op_U3d_U7e_U3d)(exp, ok(parseExp(prettyPrint(exp))))  #244 (line in Coconut source)



def test_modes():  #247 (line in Coconut source)
    module = ok(parseModule("f x = do { a; b }\n  where { a = 1 }\n"))  #248 (line in Coconut source)
    assert prettyPrintWithMode(defaultMode._replace(layout=PPNoLayout()), module) == (  #249 (line in Coconut source)
        "f x = do { a; b} where { a = 1}")  #250 (line in Coconut source)
    assert prettyPrintStyleMode(  #252 (line in Coconut source)
        style._replace(lineLength=20),  #253 (line in Coconut source)
        defaultMode,  #254 (line in Coconut source)
        ok(parseExp("f aaaaaaaa bbbbbbbbb ccccccc"))  #255 (line in Coconut source)
        ).count("\n") > 0  #256 (line in Coconut source)



@pytest.mark.parametrize("text", [  #259 (line in Coconut source)
    "{-# LANGUAGE PatternSynonyms #-}\npattern x :+ y <- (x, y)\n",  #260 (line in Coconut source)
    "module M (f, T(..), module N) where\nimport safe \"p\" N as O hiding (g)\n\n\nf = 1\n",  #261 (line in Coconut source)
    "x = if a then b else c -- end\n{- last -}\n",  #262 (line in Coconut source)
    "f 0 = 1; f n = n\n  where\n    g | a, b = 1\n      | otherwise = 2\n"])  #263 (line in Coconut source)
def test_exact_printer_of_more(text):  #265 (line in Coconut source)
    assert exactPrint(*ok(parseFileContentsWithComments(  #266 (line in Coconut source)
        ParseMode(extensions=[EnableExtension(Safe), EnableExtension(PackageImports)]),  #267 (line in Coconut source)
        text  #268 (line in Coconut source)
        ))) == text  #269 (line in Coconut source)



def test_exact_printer_of_changes():  #272 (line in Coconut source)
    module, comments = ok(parseFileContentsWithComments(  #273 (line in Coconut source)
        defaultParseMode, "f x = x -- same\ng   =   f\n"))  #274 (line in Coconut source)
    renamed = module._replace(decls=[  #276 (line in Coconut source)
        module.decls[0],  #277 (line in Coconut source)
        module.decls[1]._replace(  #278 (line in Coconut source)
            pat=PVar(  #279 (line in Coconut source)
                module.decls[1].pat.ann, Ident(noInfoSpan(module.ann.srcInfoSpan), "h")))])  #280 (line in Coconut source)
    assert exactPrint(renamed, comments) == "f x = x -- same\nh   =   f\n"  #284 (line in Coconut source)
    bare = ok(parseExp("(a, b)")).__fmap__(((lambda _coconut_obj: _coconut_obj._replace(srcInfoPoints=())) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", srcInfoPoints=())))  #285 (line in Coconut source)
    assert "annotation" in str(raised(lambda: exactPrint(bare, [])))  #286 (line in Coconut source)
