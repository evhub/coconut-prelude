#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9581808b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/Trifecta/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Trifecta: parsers whose errors show the line that they're about (the
trifecta package).

    from prelude.Text.Trifecta import *

    @do
    async def pair() -> Parser[(str; int)]:
        name = await identifier(emptyIdents)
        await symbolic("=")
        n = await natural
        return pure((name, n))

    parseString(pair(), mempty, "width 3")
    # (interactive):1:7: error: expected: "="
    # 1 | width 3<EOF>
    #   |       ^

Like Haskell's, a parser doesn't try another one after it has read something,
unless it's in try_. Delta has places in a text, Rendering what's drawn of its
lines, Token numbers, strings, and names, and Expr expressions with operators.
spanned and careted give where something was with it, to draw later errors:

    prettyRendering(render(x)) for an x from spanned(p)

Everything here is for trifecta's own Parser, including the functions that are
from the parsers package, where they work with any kind of parser.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import prelude.Text.Trifecta.Delta  # NOQA (first, since its name is also a type's)  #30 (line in Coconut source)
import prelude.Text.Trifecta.Parser  # NOQA (first, since its name is also a type's)  #31 (line in Coconut source)
import prelude.Text.Trifecta.Rendering  # NOQA (first, since its name is also a type's)  #32 (line in Coconut source)
import prelude.Text.Trifecta.Result  # NOQA (first, since its name is also a type's)  #33 (line in Coconut source)

from prelude.Control.Applicative import many  #35 (line in Coconut source)
from prelude.Control.Applicative import optional  #35 (line in Coconut source)
from prelude.Control.Applicative import some  #35 (line in Coconut source)
from prelude.Control.Monad.Combinators import between  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import choice  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import count  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import endBy  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import endBy1  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import manyTill  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import option  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import sepBy  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import sepBy1  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import sepEndBy  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import sepEndBy1  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import skipMany  #36 (line in Coconut source)
from prelude.Control.Monad.Combinators import skipSome  #36 (line in Coconut source)
from prelude.Text.Trifecta.Combinators import chainl  #40 (line in Coconut source)
from prelude.Text.Trifecta.Combinators import chainl1  #40 (line in Coconut source)
from prelude.Text.Trifecta.Combinators import chainr  #40 (line in Coconut source)
from prelude.Text.Trifecta.Combinators import chainr1  #40 (line in Coconut source)
from prelude.Text.Trifecta.Combinators import skipOptional  #40 (line in Coconut source)
from prelude.Text.Trifecta.Combinators import surroundedBy  #40 (line in Coconut source)
from prelude.Text.Trifecta.Delta import column  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import columnByte  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import Columns  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import delta  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import Delta  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import Directed  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import Lines  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import near  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import nextTab  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import prettyDelta  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import rewind  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import Tab  #43 (line in Coconut source)
from prelude.Text.Trifecta.Delta import bytes_  #43 (line in Coconut source)
from prelude.Text.Trifecta.Parser import alphaNum  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import anyChar  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import careted  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import careting  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import char  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import digit  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import eof  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import feed  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import fixiting  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import hexDigit  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import label  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import lazy  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import letter  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import line  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import lookAhead  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import lower  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import mark  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import newline  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import noneOf  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import notChar  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import notFollowedBy  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import octDigit  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import oneOf  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import parseByteString  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import parseFromFile  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import parseFromFileEx  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import Parser  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import parseString  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import parseTest  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import position  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import raiseErr  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import release  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import rend  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import restOfLine  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import runParser  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import satisfy  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import satisfyRange  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import sliced  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import slicedWith  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import space  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import spaces  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import spanned  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import spanning  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import starve  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import Step  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import StepCont  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import StepDone  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import StepFail  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import stepParser  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import stepResult  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import string  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import tab  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import text  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import try_  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import unexpected  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import upper  #58 (line in Coconut source)
from prelude.Text.Trifecta.Parser import _coconut_op_U3c_U3f_U3e  #58 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import addCaret  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import addFixit  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import addSpan  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import Caret  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import Careted  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import draw  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import drawCaret  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import drawFixit  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import drawSpan  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import emptyRendering  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import Fixit  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import ifNear  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import nullRendering  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import prettyRendering  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import render  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import Rendered  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import rendered  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import Rendering  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import renderingCaret  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import Span  #117 (line in Coconut source)
from prelude.Text.Trifecta.Rendering import Spanned  #117 (line in Coconut source)
from prelude.Text.Trifecta.Result import Err  #140 (line in Coconut source)
from prelude.Text.Trifecta.Result import ErrInfo  #140 (line in Coconut source)
from prelude.Text.Trifecta.Result import explain  #140 (line in Coconut source)
from prelude.Text.Trifecta.Result import failed  #140 (line in Coconut source)
from prelude.Text.Trifecta.Result import Failure  #140 (line in Coconut source)
from prelude.Text.Trifecta.Result import foldResult  #140 (line in Coconut source)
from prelude.Text.Trifecta.Result import Result  #140 (line in Coconut source)
from prelude.Text.Trifecta.Result import resultToMaybe  #140 (line in Coconut source)
from prelude.Text.Trifecta.Result import Success  #140 (line in Coconut source)
from prelude.Text.Trifecta.Token import angles  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import braces  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import brackets  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import buildSomeSpaceParser  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import characterChar  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import charLiteral  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import colon  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import comma  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import commaSep  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import commaSep1  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import CommentStyle  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import decimal  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import dot  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import double  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import emptyCommentStyle  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import emptyIdents  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import emptyOps  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import haskell98Idents  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import haskell98Ops  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import haskellCommentStyle  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import haskellIdents  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import haskellOps  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import hexadecimal  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import identifier  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import IdentifierStyle  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import integer  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import integer_  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import integerOrDouble  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import integerOrScientific  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import javaCommentStyle  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import natural  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import naturalOrDouble  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import naturalOrScientific  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import octal  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import parens  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import reserve  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import reserveText  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import scalaCommentStyle  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import scientific  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import semi  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import semiSep  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import semiSep1  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import someSpace  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import stringLiteral  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import stringLiteral_  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import symbol  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import symbolic  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import textSymbol  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import token  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import unlined  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import unspaced  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import whiteSpace  #143 (line in Coconut source)
from prelude.Text.Trifecta.Token import withSomeSpace  #143 (line in Coconut source)


__all__ = [  #200 (line in Coconut source)
    "addCaret",  #201 (line in Coconut source)
    "addFixit",  #202 (line in Coconut source)
    "addSpan",  #203 (line in Coconut source)
    "alphaNum",  #204 (line in Coconut source)
    "angles",  #205 (line in Coconut source)
    "anyChar",  #206 (line in Coconut source)
    "between",  #207 (line in Coconut source)
    "braces",  #208 (line in Coconut source)
    "brackets",  #209 (line in Coconut source)
    "buildSomeSpaceParser",  #210 (line in Coconut source)
    "bytes_",  #211 (line in Coconut source)
    "Caret",  #212 (line in Coconut source)
    "careted",  #213 (line in Coconut source)
    "Careted",  #214 (line in Coconut source)
    "careting",  #215 (line in Coconut source)
    "chainl",  #216 (line in Coconut source)
    "chainl1",  #217 (line in Coconut source)
    "chainr",  #218 (line in Coconut source)
    "chainr1",  #219 (line in Coconut source)
    "char",  #220 (line in Coconut source)
    "characterChar",  #221 (line in Coconut source)
    "charLiteral",  #222 (line in Coconut source)
    "choice",  #223 (line in Coconut source)
    "colon",  #224 (line in Coconut source)
    "column",  #225 (line in Coconut source)
    "columnByte",  #226 (line in Coconut source)
    "Columns",  #227 (line in Coconut source)
    "comma",  #228 (line in Coconut source)
    "commaSep",  #229 (line in Coconut source)
    "commaSep1",  #230 (line in Coconut source)
    "CommentStyle",  #231 (line in Coconut source)
    "count",  #232 (line in Coconut source)
    "decimal",  #233 (line in Coconut source)
    "delta",  #234 (line in Coconut source)
    "Delta",  #235 (line in Coconut source)
    "digit",  #236 (line in Coconut source)
    "Directed",  #237 (line in Coconut source)
    "dot",  #238 (line in Coconut source)
    "double",  #239 (line in Coconut source)
    "draw",  #240 (line in Coconut source)
    "drawCaret",  #241 (line in Coconut source)
    "drawFixit",  #242 (line in Coconut source)
    "drawSpan",  #243 (line in Coconut source)
    "emptyCommentStyle",  #244 (line in Coconut source)
    "emptyIdents",  #245 (line in Coconut source)
    "emptyOps",  #246 (line in Coconut source)
    "emptyRendering",  #247 (line in Coconut source)
    "endBy",  #248 (line in Coconut source)
    "endBy1",  #249 (line in Coconut source)
    "eof",  #250 (line in Coconut source)
    "Err",  #251 (line in Coconut source)
    "ErrInfo",  #252 (line in Coconut source)
    "explain",  #253 (line in Coconut source)
    "failed",  #254 (line in Coconut source)
    "Failure",  #255 (line in Coconut source)
    "feed",  #256 (line in Coconut source)
    "Fixit",  #257 (line in Coconut source)
    "fixiting",  #258 (line in Coconut source)
    "foldResult",  #259 (line in Coconut source)
    "haskell98Idents",  #260 (line in Coconut source)
    "haskell98Ops",  #261 (line in Coconut source)
    "haskellCommentStyle",  #262 (line in Coconut source)
    "haskellIdents",  #263 (line in Coconut source)
    "haskellOps",  #264 (line in Coconut source)
    "hexadecimal",  #265 (line in Coconut source)
    "hexDigit",  #266 (line in Coconut source)
    "identifier",  #267 (line in Coconut source)
    "IdentifierStyle",  #268 (line in Coconut source)
    "ifNear",  #269 (line in Coconut source)
    "integer",  #270 (line in Coconut source)
    "integer_",  #271 (line in Coconut source)
    "integerOrDouble",  #272 (line in Coconut source)
    "integerOrScientific",  #273 (line in Coconut source)
    "javaCommentStyle",  #274 (line in Coconut source)
    "label",  #275 (line in Coconut source)
    "lazy",  #276 (line in Coconut source)
    "letter",  #277 (line in Coconut source)
    "line",  #278 (line in Coconut source)
    "Lines",  #279 (line in Coconut source)
    "lookAhead",  #280 (line in Coconut source)
    "lower",  #281 (line in Coconut source)
    "many",  #282 (line in Coconut source)
    "manyTill",  #283 (line in Coconut source)
    "mark",  #284 (line in Coconut source)
    "natural",  #285 (line in Coconut source)
    "naturalOrDouble",  #286 (line in Coconut source)
    "naturalOrScientific",  #287 (line in Coconut source)
    "near",  #288 (line in Coconut source)
    "newline",  #289 (line in Coconut source)
    "nextTab",  #290 (line in Coconut source)
    "noneOf",  #291 (line in Coconut source)
    "notChar",  #292 (line in Coconut source)
    "notFollowedBy",  #293 (line in Coconut source)
    "nullRendering",  #294 (line in Coconut source)
    "octal",  #295 (line in Coconut source)
    "octDigit",  #296 (line in Coconut source)
    "oneOf",  #297 (line in Coconut source)
    "option",  #298 (line in Coconut source)
    "optional",  #299 (line in Coconut source)
    "parens",  #300 (line in Coconut source)
    "parseByteString",  #301 (line in Coconut source)
    "parseFromFile",  #302 (line in Coconut source)
    "parseFromFileEx",  #303 (line in Coconut source)
    "Parser",  #304 (line in Coconut source)
    "parseString",  #305 (line in Coconut source)
    "parseTest",  #306 (line in Coconut source)
    "position",  #307 (line in Coconut source)
    "prettyDelta",  #308 (line in Coconut source)
    "prettyRendering",  #309 (line in Coconut source)
    "raiseErr",  #310 (line in Coconut source)
    "release",  #311 (line in Coconut source)
    "rend",  #312 (line in Coconut source)
    "render",  #313 (line in Coconut source)
    "Rendered",  #314 (line in Coconut source)
    "rendered",  #315 (line in Coconut source)
    "Rendering",  #316 (line in Coconut source)
    "renderingCaret",  #317 (line in Coconut source)
    "reserve",  #318 (line in Coconut source)
    "reserveText",  #319 (line in Coconut source)
    "restOfLine",  #320 (line in Coconut source)
    "Result",  #321 (line in Coconut source)
    "resultToMaybe",  #322 (line in Coconut source)
    "rewind",  #323 (line in Coconut source)
    "runParser",  #324 (line in Coconut source)
    "satisfy",  #325 (line in Coconut source)
    "satisfyRange",  #326 (line in Coconut source)
    "scalaCommentStyle",  #327 (line in Coconut source)
    "scientific",  #328 (line in Coconut source)
    "semi",  #329 (line in Coconut source)
    "semiSep",  #330 (line in Coconut source)
    "semiSep1",  #331 (line in Coconut source)
    "sepBy",  #332 (line in Coconut source)
    "sepBy1",  #333 (line in Coconut source)
    "sepEndBy",  #334 (line in Coconut source)
    "sepEndBy1",  #335 (line in Coconut source)
    "skipMany",  #336 (line in Coconut source)
    "skipOptional",  #337 (line in Coconut source)
    "skipSome",  #338 (line in Coconut source)
    "sliced",  #339 (line in Coconut source)
    "slicedWith",  #340 (line in Coconut source)
    "some",  #341 (line in Coconut source)
    "someSpace",  #342 (line in Coconut source)
    "space",  #343 (line in Coconut source)
    "spaces",  #344 (line in Coconut source)
    "Span",  #345 (line in Coconut source)
    "Spanned",  #346 (line in Coconut source)
    "spanned",  #347 (line in Coconut source)
    "spanning",  #348 (line in Coconut source)
    "starve",  #349 (line in Coconut source)
    "Step",  #350 (line in Coconut source)
    "StepCont",  #351 (line in Coconut source)
    "StepDone",  #352 (line in Coconut source)
    "StepFail",  #353 (line in Coconut source)
    "stepParser",  #354 (line in Coconut source)
    "stepResult",  #355 (line in Coconut source)
    "string",  #356 (line in Coconut source)
    "stringLiteral",  #357 (line in Coconut source)
    "stringLiteral_",  #358 (line in Coconut source)
    "Success",  #359 (line in Coconut source)
    "surroundedBy",  #360 (line in Coconut source)
    "symbol",  #361 (line in Coconut source)
    "symbolic",  #362 (line in Coconut source)
    "tab",  #363 (line in Coconut source)
    "Tab",  #364 (line in Coconut source)
    "text",  #365 (line in Coconut source)
    "textSymbol",  #366 (line in Coconut source)
    "token",  #367 (line in Coconut source)
    "try_",  #368 (line in Coconut source)
    "unexpected",  #369 (line in Coconut source)
    "unlined",  #370 (line in Coconut source)
    "unspaced",  #371 (line in Coconut source)
    "upper",  #372 (line in Coconut source)
    "whiteSpace",  #373 (line in Coconut source)
    "withSomeSpace", "_coconut_op_U3c_U3f_U3e"]  #374 (line in Coconut source)
