#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3c38a8e0

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Text/Megaparsec/Char/Lexer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Megaparsec.Char.Lexer: parsing text without a separate lexer. Import
it with a name, since several of its names are common ones:

    import prelude.Text.Megaparsec.Char.Lexer as L

Each token skips the white space after it, using a parser that also knows
about comments:

    spaces = L.space(space1, L.skipLineComment("//"), L.skipBlockComment("/*", "*/"))
    lexeme = L.lexeme$(spaces)
    symbol = L.symbol$(spaces)
    integer = lexeme(L.decimal)

For indentation, make spaces only skip what's on the same line (with
hspace1 in place of space1), and use indentBlock or lineFold, with another
parser that also skips newlines.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)
from builtins import float as _Float  #21 (line in Coconut source)

from prelude.base.classes import fmap  #23 (line in Coconut source)
from prelude.base.classes import bind  #23 (line in Coconut source)
from prelude.base.classes import pure  #23 (line in Coconut source)
from prelude.base.do_notation import do  #24 (line in Coconut source)
from prelude.base.foldable import _push  #25 (line in Coconut source)
from prelude.base.foldable import _pushed  #25 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Nothing  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.base.types import Ordering  #26 (line in Coconut source)
from prelude.base.types import Unit  #26 (line in Coconut source)
from prelude.base.types import compare  #26 (line in Coconut source)
from prelude.base.types import eq  #26 (line in Coconut source)
from prelude.base.types import gt  #26 (line in Coconut source)
from prelude.Data.Char import isDigit  #27 (line in Coconut source)
from prelude.Data.Char import isHexDigit  #27 (line in Coconut source)
from prelude.Data.Char import isOctDigit  #27 (line in Coconut source)
from prelude.Data.Char import readLitChar  #27 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #28 (line in Coconut source)
from prelude.Data.Scientific import _from_text  #28 (line in Coconut source)
from prelude.Text.Megaparsec import ErrorIndentation  #29 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #29 (line in Coconut source)
from prelude.Text.Megaparsec import Pos  #29 (line in Coconut source)
from prelude.Text.Megaparsec import Tokens  #29 (line in Coconut source)
from prelude.Text.Megaparsec import anySingle  #29 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #29 (line in Coconut source)
from prelude.Text.Megaparsec import chunk  #29 (line in Coconut source)
from prelude.Text.Megaparsec import count_  #29 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #29 (line in Coconut source)
from prelude.Text.Megaparsec import fancyFailure  #29 (line in Coconut source)
from prelude.Text.Megaparsec import getSourcePos  #29 (line in Coconut source)
from prelude.Text.Megaparsec import hidden  #29 (line in Coconut source)
from prelude.Text.Megaparsec import label  #29 (line in Coconut source)
from prelude.Text.Megaparsec import lazy  #29 (line in Coconut source)
from prelude.Text.Megaparsec import lookAhead  #29 (line in Coconut source)
from prelude.Text.Megaparsec import manyTill  #29 (line in Coconut source)
from prelude.Text.Megaparsec import option  #29 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #29 (line in Coconut source)
from prelude.Text.Megaparsec import pos1  #29 (line in Coconut source)
from prelude.Text.Megaparsec import skipCount  #29 (line in Coconut source)
from prelude.Text.Megaparsec import skipMany  #29 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhileP  #29 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #29 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #29 (line in Coconut source)
from prelude.Text.Megaparsec import unexpected  #29 (line in Coconut source)
from prelude.Text.Megaparsec import _made_of  #29 (line in Coconut source)
from prelude.Text.Megaparsec import _parser  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char  #58 (line in Coconut source)
from prelude.Text.Megaparsec.Char import char_  #58 (line in Coconut source)
from prelude.Text.Megaparsec.Char import eol  #58 (line in Coconut source)
from prelude.Text.Megaparsec.Char import string_  #58 (line in Coconut source)


# White space:


@_coconut_tco  #64 (line in Coconut source)
def space(spaces: Parsec[T.Any], line_comment: Parsec[T.Any], block_comment: Parsec[T.Any]) -> Parsec[Unit]:  #64 (line in Coconut source)
    """
    space :: MonadParsec e s m => m () -> m () -> m () -> m ()
    -- skips white space and comments, given parsers of (one or more) white
    --  space characters and of each kind of comment (empty for none); each
    --  has to consume input when it succeeds, so use space1, not space
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(skipMany)(choice([hidden(spaces), hidden(line_comment), hidden(block_comment)]))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(space)  #64 (line in Coconut source)


if TYPE_CHECKING:  #74 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #74 (line in Coconut source)
    _coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #74 (line in Coconut source)
    @_coconut.typing.overload  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def lexeme(spaces: Parsec[T.Any], p: Parsec[_coconut_typevar_A_0]) -> Parsec[_coconut_typevar_A_0]:  #74 (line in Coconut source)
        """
    lexeme :: MonadParsec e s m => m () -> m a -> m a
    -- p, and then the white space after it
    """  #74 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #74 (line in Coconut source)
    @_coconut.typing.overload  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def lexeme(spaces: T.Any, p: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #74 (line in Coconut source)
        """
    lexeme :: MonadParsec e s m => m () -> m a -> m a
    -- p, and then the white space after it
    """  #74 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def lexeme(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """
    lexeme :: MonadParsec e s m => m () -> m a -> m a
    -- p, and then the white space after it
    """  #74 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('0 spaces, p')  #78 (line in Coconut source)
    def lexeme(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)
        """
    lexeme :: MonadParsec e s m => m () -> m a -> m a
    -- p, and then the white space after it
    """  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_sentinel  #81 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #81 (line in Coconut source)
                spaces = _coconut_sentinel  #81 (line in Coconut source)
                p = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("spaces" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spaces")  #81 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #81 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_match_temp_0  #81 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_1  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                spaces = _coconut_match_set_name_spaces  #81 (line in Coconut source)
                p = _coconut_match_set_name_p  #81 (line in Coconut source)

                return _coconut_tail_call_of(_made_of)((p, spaces), (bind)(_parser(p), (lambda x: (fmap)(const(x), _parser(spaces)))))  #81 (line in Coconut source)



        if _coconut_match_check_0 is False:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lexeme[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #74 (line in Coconut source)




@_coconut_tco  #84 (line in Coconut source)
def symbol(spaces: Parsec[T.Any], s: T.Any) -> Parsec[T.Any]:  #84 (line in Coconut source)
    """
    symbol :: MonadParsec e s m => m () -> Tokens s -> m (Tokens s)
    -- exactly s, and then white space
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(lexeme)(spaces, chunk(s))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol)  #84 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def symbol_(spaces: Parsec[T.Any], s: str) -> Parsec[str]:  #92 (line in Coconut source)
    """
    symbol' :: MonadParsec e s m => m () -> Tokens s -> m (Tokens s)
    -- s in any case, and then white space
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(lexeme)(spaces, string_(s))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol_)  #92 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def skipLineComment(prefix: str) -> Parsec[Unit]:  #100 (line in Coconut source)
    """
    skipLineComment :: MonadParsec e s m => Tokens s -> m ()
    -- a comment from prefix to the end of the line (not including the newline)
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(_made_of)((), chunk(prefix).__bind__(lambda _: takeWhileP(Just("character"), (_coconut_complex_partial(_coconut.operator.ne, {1: "\n"}, 2, ()))).__fmap__(const(()))))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipLineComment)  #100 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def skipBlockComment(start: str, end: str) -> Parsec[Unit]:  #108 (line in Coconut source)
    """
    skipBlockComment :: MonadParsec e s m => Tokens s -> Tokens s -> m ()
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_made_of)((), chunk(start).__bind__(lambda _: manyTill(anySingle, chunk(end)).__fmap__(const(()))))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipBlockComment)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def skipBlockCommentNested(start: str, end: str) -> Parsec[Unit]:  #115 (line in Coconut source)
    """
    skipBlockCommentNested :: MonadParsec e s m => Tokens s -> Tokens s -> m ()
    -- like skipBlockComment, but the comments can be nested
    """  #119 (line in Coconut source)
    _coconut_where_inside_0 = lazy(lambda: skipBlockCommentNested(start, end)).__alt__(anySingle)  #121 (line in Coconut source)


# Indentation:


#: indentLevel :: MonadParsec e s m => m Pos
#: -- the current column
    return _coconut_tail_call_of(_made_of)((), chunk(start).__bind__(lambda _: manyTill(_coconut_where_inside_0, chunk(end)).__fmap__(const(()))))  #120 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(skipBlockCommentNested)  #115 (line in Coconut source)


indentLevel: Parsec[Pos] = getSourcePos.__fmap__(((lambda _coconut_obj: _coconut_obj.sourceColumn) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceColumn")))  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def incorrectIndent(ordering: Ordering, reference: Pos, actual: Pos) -> Parsec[T.Any]:  #132 (line in Coconut source)
    """
    incorrectIndent :: MonadParsec e s m => Ordering -> Pos -> Pos -> m a
    -- fails, saying that actual should be less than, equal to, or greater
    --  than reference
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(fancyFailure)({ErrorIndentation(ordering, reference, actual)})  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(incorrectIndent)  #132 (line in Coconut source)


@do  #141 (line in Coconut source)
async def indentGuard(spaces: Parsec[T.Any], ordering: Ordering, reference: Pos) -> Parsec[Pos]:  #142 (line in Coconut source)
    """
    indentGuard :: MonadParsec e s m => m () -> Ordering -> Pos -> m Pos
    -- skips white space, and checks how the column after it compares to
    --  reference
    """  #147 (line in Coconut source)
    await spaces  #148 (line in Coconut source)
    actual = await indentLevel  #149 (line in Coconut source)
    return pure(actual) if compare(actual, reference) == ordering else incorrectIndent(  #150 (line in Coconut source)
        ordering, reference, actual)  #151 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(indentGuard)  #141 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #155 (line in Coconut source)
    _coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #155 (line in Coconut source)
    @_coconut.typing.overload  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def nonIndented(spaces: Parsec[T.Any], p: Parsec[_coconut_typevar_A_1]) -> Parsec[_coconut_typevar_A_1]:  #155 (line in Coconut source)
        """
    nonIndented :: MonadParsec e s m => m () -> m a -> m a
    -- p, which has to start in the first column
    """  #155 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #155 (line in Coconut source)
    @_coconut.typing.overload  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def nonIndented(spaces: T.Any, p: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #155 (line in Coconut source)
        """
    nonIndented :: MonadParsec e s m => m () -> m a -> m a
    -- p, which has to start in the first column
    """  #155 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def nonIndented(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """
    nonIndented :: MonadParsec e s m => m () -> m a -> m a
    -- p, which has to start in the first column
    """  #155 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('0 spaces, p')  #159 (line in Coconut source)
    def nonIndented(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """
    nonIndented :: MonadParsec e s m => m () -> m a -> m a
    -- p, which has to start in the first column
    """  #155 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        if not _coconut_match_check_1:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #162 (line in Coconut source)
                spaces = _coconut_sentinel  #162 (line in Coconut source)
                p = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("spaces" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spaces")  #162 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #162 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_match_temp_2  #162 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_3  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_1 = True  #162 (line in Coconut source)
            if _coconut_match_check_1:  #162 (line in Coconut source)
                spaces = _coconut_match_set_name_spaces  #162 (line in Coconut source)
                p = _coconut_match_set_name_p  #162 (line in Coconut source)

                return _coconut_tail_call_of(indentGuard(spaces, eq, pos1).__bind__)(const(p))  #162 (line in Coconut source)



        if _coconut_match_check_1 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def nonIndented[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #155 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #165 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #165 (line in Coconut source)
class _coconut_union_IndentOpt(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_0]):  #165 (line in Coconut source)
    """
    data IndentOpt m a b = IndentNone a
                         | IndentMany (Maybe Pos) ([b] -> m a) (m b)
                         | IndentSome (Maybe Pos) ([b] -> m a) (m b)
    -- what follows the first line of an indented block: nothing, or any
    --  number (or at least one) of indented items, given the column that
    --  they have to be in (Nothing for wherever the first one is), what to
    --  do with their results, and the parser of each (which can be an action
    --  of a transformer, like the header)
    """  #175 (line in Coconut source)
    __slots__ = ()  #165 (line in Coconut source)
    if TYPE_CHECKING:  #165 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_IndentOpt[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #165 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IndentOpt[_coconut.typing.Any, _coconut.typing.Any]]]'  #165 (line in Coconut source)
    else:  #165 (line in Coconut source)
        _coconut_union_variants = ('IndentNone', 'IndentMany', 'IndentSome')  #165 (line in Coconut source)
_coconut.class_named(_coconut_py_str('IndentOpt'))(_coconut_union_IndentOpt)  #165 (line in Coconut source)
if TYPE_CHECKING:  #176 (line in Coconut source)
    class _coconut_data_fields_IndentNone(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_0]):  #176 (line in Coconut source)
        __match_args__ = ('result',)  #176 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_A_2') -> 'IndentNone[_coconut_typevar_A_2, _coconut.typing.Any]':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
        @_coconut.property  #176 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_2':  #176 (line in Coconut source)
            raise _coconut.NotImplementedError()  #176 (line in Coconut source)
else:  #176 (line in Coconut source)
    class _coconut_data_fields_IndentNone(_coconut.typing.NamedTuple("IndentNone", [("result", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_0]):  #176 (line in Coconut source)
        __slots__ = ()  #176 (line in Coconut source)
class IndentNone(_coconut_union_IndentOpt[_coconut_typevar_A_2, _coconut_typevar_B_0], _coconut_data_fields_IndentNone[_coconut_typevar_A_2, _coconut_typevar_B_0], _coconut.union_variant):  #176 (line in Coconut source)
    __slots__ = ()  #176 (line in Coconut source)
    _coconut_is_data = True  #176 (line in Coconut source)
    __match_args__ = ('result',)  #176 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #176 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #176 (line in Coconut source)
    def __eq__(self, other):  #176 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #176 (line in Coconut source)
    def __hash__(self):  #176 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #176 (line in Coconut source)
    if not TYPE_CHECKING:  #176 (line in Coconut source)
        result: _coconut_typevar_A_2  #176 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #176 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #176 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #176 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #176 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #176 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #176 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #176 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #176 (line in Coconut source)
if TYPE_CHECKING:  #177 (line in Coconut source)
    class _coconut_data_fields_IndentMany(_coconut.typing.Tuple['Maybe[Pos]', '_coconut.typing.Callable[[T.List[_coconut_typevar_B_0]], T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_0]):  #177 (line in Coconut source)
        __match_args__ = ('indent', 'finish', 'item')  #177 (line in Coconut source)
        def __new__(cls, indent: 'Maybe[Pos]', finish: '_coconut.typing.Callable[[T.List[_coconut_typevar_B_0]], T.Any]', item: 'T.Any') -> 'IndentMany[_coconut.typing.Any, _coconut_typevar_B_0]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def indent(self) -> 'Maybe[Pos]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def finish(self) -> '_coconut.typing.Callable[[T.List[_coconut_typevar_B_0]], T.Any]':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
        @_coconut.property  #177 (line in Coconut source)
        def item(self) -> 'T.Any':  #177 (line in Coconut source)
            raise _coconut.NotImplementedError()  #177 (line in Coconut source)
else:  #177 (line in Coconut source)
    class _coconut_data_fields_IndentMany(_coconut.typing.NamedTuple("IndentMany", [("indent", 'Maybe[Pos]'), ("finish", '_coconut.typing.Callable[[T.List[_coconut_typevar_B_0]], T.Any]'), ("item", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_0]):  #177 (line in Coconut source)
        __slots__ = ()  #177 (line in Coconut source)
class IndentMany(_coconut_union_IndentOpt[_coconut_typevar_A_2, _coconut_typevar_B_0], _coconut_data_fields_IndentMany[_coconut_typevar_A_2, _coconut_typevar_B_0], _coconut.union_variant):  #177 (line in Coconut source)
    __slots__ = ()  #177 (line in Coconut source)
    _coconut_is_data = True  #177 (line in Coconut source)
    __match_args__ = ('indent', 'finish', 'item')  #177 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #177 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #177 (line in Coconut source)
    def __eq__(self, other):  #177 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #177 (line in Coconut source)
    def __hash__(self):  #177 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #177 (line in Coconut source)
    if not TYPE_CHECKING:  #177 (line in Coconut source)
        indent: Maybe[Pos]  #177 (line in Coconut source)
        finish: _coconut.typing.Callable[[T.List[_coconut_typevar_B_0]], T.Any]  #177 (line in Coconut source)
        item: T.Any  #177 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #177 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #177 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #177 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #177 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #177 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent, finish, item,) = _coconut.data_field_getters(3)  #177 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #177 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indent', 'finish', 'item'))  #177 (line in Coconut source)
if TYPE_CHECKING:  #178 (line in Coconut source)
    class _coconut_data_fields_IndentSome(_coconut.typing.Tuple['Maybe[Pos]', '_coconut.typing.Callable[[T.List[_coconut_typevar_B_0]], T.Any]', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_0]):  #178 (line in Coconut source)
        __match_args__ = ('indent', 'finish', 'item')  #178 (line in Coconut source)
        def __new__(cls, indent: 'Maybe[Pos]', finish: '_coconut.typing.Callable[[T.List[_coconut_typevar_B_0]], T.Any]', item: 'T.Any') -> 'IndentSome[_coconut.typing.Any, _coconut_typevar_B_0]':  #178 (line in Coconut source)
            raise _coconut.NotImplementedError()  #178 (line in Coconut source)
        @_coconut.property  #178 (line in Coconut source)
        def indent(self) -> 'Maybe[Pos]':  #178 (line in Coconut source)
            raise _coconut.NotImplementedError()  #178 (line in Coconut source)
        @_coconut.property  #178 (line in Coconut source)
        def finish(self) -> '_coconut.typing.Callable[[T.List[_coconut_typevar_B_0]], T.Any]':  #178 (line in Coconut source)
            raise _coconut.NotImplementedError()  #178 (line in Coconut source)
        @_coconut.property  #178 (line in Coconut source)
        def item(self) -> 'T.Any':  #178 (line in Coconut source)
            raise _coconut.NotImplementedError()  #178 (line in Coconut source)
else:  #178 (line in Coconut source)
    class _coconut_data_fields_IndentSome(_coconut.typing.NamedTuple("IndentSome", [("indent", 'Maybe[Pos]'), ("finish", '_coconut.typing.Callable[[T.List[_coconut_typevar_B_0]], T.Any]'), ("item", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_2, _coconut_typevar_B_0]):  #178 (line in Coconut source)
        __slots__ = ()  #178 (line in Coconut source)
class IndentSome(_coconut_union_IndentOpt[_coconut_typevar_A_2, _coconut_typevar_B_0], _coconut_data_fields_IndentSome[_coconut_typevar_A_2, _coconut_typevar_B_0], _coconut.union_variant):  #178 (line in Coconut source)
    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('indent', 'finish', 'item')  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        indent: Maybe[Pos]  #178 (line in Coconut source)
        finish: _coconut.typing.Callable[[T.List[_coconut_typevar_B_0]], T.Any]  #178 (line in Coconut source)
        item: T.Any  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent, finish, item,) = _coconut.data_field_getters(3)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('indent', 'finish', 'item'))  #178 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    IndentOpt = _coconut.typing.Union[IndentNone[_coconut_typevar_A_2, _coconut_typevar_B_0], IndentMany[_coconut_typevar_A_2, _coconut_typevar_B_0], IndentSome[_coconut_typevar_A_2, _coconut_typevar_B_0]]  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    _coconut_union_IndentOpt.__union_variants__ = (IndentNone, IndentMany, IndentSome)  #165 (line in Coconut source)
    _coconut_union_IndentOpt.__union__ = _coconut_union_IndentOpt  #165 (line in Coconut source)
    IndentOpt = _coconut_union_IndentOpt  #165 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def indentBlock(spaces: T.Any, header: T.Any) -> T.Any:  #181 (line in Coconut source)
    """
    indentBlock :: MonadParsec e s m => m () -> m (IndentOpt m a b) -> m a
    -- parses the first line of a block, which says what the indented lines
    --  under it are; spaces has to skip newlines too:
    --
    --      item = lexeme(some(letterChar))
    --      items = L.indentBlock(spaces_and_newlines, item.__fmap__(
    --          name => L.IndentMany(nothing, xs => pure((name, xs)), item)
    --      ))
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(_parser(spaces), (lambda _: indentLevel)),  #192 (line in Coconut source)
        (lambda reference: (bind)(_parser(header), _coconut_partial(_indented, spaces, reference))))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indentBlock)  #181 (line in Coconut source)


if TYPE_CHECKING:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def _indented(spaces: Parsec[T.Any], reference: Pos, opt: IndentOpt[T.Any, T.Any]) -> Parsec[T.Any]:  #197 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #197 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(spaces: Parsec[T.Any], reference: Pos, opt: IndentOpt[T.Any, T.Any]) -> None:  #197 (line in Coconut source)
        if _coconut.isinstance(opt, IndentNone) or _coconut.isinstance(opt, IndentMany) or _coconut.isinstance(opt, IndentSome):  #197 (line in Coconut source)
            pass  #197 (line in Coconut source)
        else:  #197 (line in Coconut source)
            _coconut.match_must_be_total(opt)  #197 (line in Coconut source)

else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('3 spaces, reference, opt', {"spaces": 'Parsec[T.Any]', "reference": 'Pos', "opt": 'IndentOpt[T.Any, T.Any]', "return": 'Parsec[T.Any]'})  #198 (line in Coconut source)
    def _indented(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #197 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        if not _coconut_match_check_2:  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #199 (line in Coconut source)
                spaces = _coconut_sentinel  #199 (line in Coconut source)
                x = _coconut_sentinel  #199 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("spaces" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, IndentNone):  #199 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is IndentNone and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, IndentNone, 'IndentNone', 1)  #199 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_match_check_2:  #199 (line in Coconut source)
                spaces = _coconut_match_set_name_spaces  #199 (line in Coconut source)
                x = _coconut_match_set_name_x  #199 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(const(x), _parser(spaces))  #199 (line in Coconut source)

        if not _coconut_match_check_2:  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #200 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #200 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_sentinel  #200 (line in Coconut source)
                spaces = _coconut_sentinel  #200 (line in Coconut source)
                reference = _coconut_sentinel  #200 (line in Coconut source)
                indent = _coconut_sentinel  #200 (line in Coconut source)
                finish = _coconut_sentinel  #200 (line in Coconut source)
                item = _coconut_sentinel  #200 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("spaces" not in _coconut_match_kwargs) and ("reference" not in _coconut_match_kwargs):  #200 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_match_args[0]  #200 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_args[1]  #200 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, IndentMany):  #200 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is IndentMany and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, IndentMany, 'IndentMany', 3)  #200 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_indent = _coconut_match_temp_7[0]  #200 (line in Coconut source)
                        _coconut_match_set_name_finish = _coconut_match_temp_7[1]  #200 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_7[2]  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_2 = True  #200 (line in Coconut source)
            if _coconut_match_check_2:  #200 (line in Coconut source)
                spaces = _coconut_match_set_name_spaces  #200 (line in Coconut source)
                reference = _coconut_match_set_name_reference  #200 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #200 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #200 (line in Coconut source)
                item = _coconut_match_set_name_item  #200 (line in Coconut source)

                return _coconut_tail_call_of(_indented_many)(spaces, reference, indent, finish, item)  #200 (line in Coconut source)

        if not _coconut_match_check_2:  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #201 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_indent = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_finish = _coconut_sentinel  #201 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_sentinel  #201 (line in Coconut source)
                spaces = _coconut_sentinel  #201 (line in Coconut source)
                reference = _coconut_sentinel  #201 (line in Coconut source)
                indent = _coconut_sentinel  #201 (line in Coconut source)
                finish = _coconut_sentinel  #201 (line in Coconut source)
                item = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("spaces" not in _coconut_match_kwargs) and ("reference" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_match_args[0]  #201 (line in Coconut source)
                _coconut_match_set_name_reference = _coconut_match_args[1]  #201 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, IndentSome):  #201 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is IndentSome and _coconut.len(_coconut_match_temp_8) == 3 else _coconut_match_data_fields(_coconut_match_temp_8, IndentSome, 'IndentSome', 3)  #201 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_indent = _coconut_match_temp_9[0]  #201 (line in Coconut source)
                        _coconut_match_set_name_finish = _coconut_match_temp_9[1]  #201 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_9[2]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_2 = True  #201 (line in Coconut source)
            if _coconut_match_check_2:  #201 (line in Coconut source)
                spaces = _coconut_match_set_name_spaces  #201 (line in Coconut source)
                reference = _coconut_match_set_name_reference  #201 (line in Coconut source)
                indent = _coconut_match_set_name_indent  #201 (line in Coconut source)
                finish = _coconut_match_set_name_finish  #201 (line in Coconut source)
                item = _coconut_match_set_name_item  #201 (line in Coconut source)

                return _coconut_tail_call_of(_indented_some)(spaces, reference, indent, finish, item)  #201 (line in Coconut source)



        if _coconut_match_check_2 is False:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _indented:', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)




@do  #204 (line in Coconut source)
async def _indented_many(  #205 (line in Coconut source)
    spaces: T.Any, reference: Pos, indent: Maybe[Pos], finish: T.Any, item: T.Any  #206 (line in Coconut source)
    ) -> Parsec[T.Any]:  #207 (line in Coconut source)
    level = await optional(try_(eol.__bind__(lambda _: indentGuard(spaces, gt, reference))))  #208 (line in Coconut source)
    done = await optional(eof)  #209 (line in Coconut source)
    _coconut_case_match_to_0 = (level, done)  #210 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #211 (line in Coconut source)
    if TYPE_CHECKING:  #211 (line in Coconut source)
        _coconut_match_set_name_actual = _coconut_sentinel  #211 (line in Coconut source)
        actual = _coconut_sentinel  #211 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #211 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_case_match_to_0[0]  #211 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_case_match_to_0[1]  #211 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_10, Just)) and (_coconut.isinstance(_coconut_match_temp_11, Nothing)):  #211 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Just, 'Just', 1)  # type: _coconut_matched_fields  #211 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #211 (line in Coconut source)
            if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #211 (line in Coconut source)
                _coconut_match_set_name_actual = _coconut_match_temp_12[0]  #211 (line in Coconut source)
                _coconut_case_match_check_0 = True  #211 (line in Coconut source)
    if _coconut_case_match_check_0:  #211 (line in Coconut source)
        actual = _coconut_match_set_name_actual  #211 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #211 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(actual), Nothing()):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #211 (line in Coconut source)
        items = await _items(reference, indent.x if (isinstance)(indent, Just) else actual, spaces, item)  #212 (line in Coconut source)
        return finish(items)  #213 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #214 (line in Coconut source)
        await spaces  #215 (line in Coconut source)
        return finish([])  #216 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented_many)  #204 (line in Coconut source)


@do  #219 (line in Coconut source)
async def _indented_some(  #220 (line in Coconut source)
    spaces: T.Any, reference: Pos, indent: Maybe[Pos], finish: T.Any, item: T.Any  #221 (line in Coconut source)
    ) -> Parsec[T.Any]:  #222 (line in Coconut source)
    actual = await eol.__bind__(lambda _: indentGuard(spaces, gt, reference))  #223 (line in Coconut source)
    level = indent.x if (isinstance)(indent, Just) else actual  #224 (line in Coconut source)
    first = await (item if actual == level else incorrectIndent(eq, level, actual))  #225 (line in Coconut source)
    rest = await _items(reference, level, spaces, item)  #226 (line in Coconut source)
    return finish([first,] + rest)  #227 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indented_some)  #219 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _items(reference: Pos, level: Pos, spaces: T.Any, item: T.Any) -> Parsec[T.List[T.Any]]:  #230 (line in Coconut source)
    """The items that are indented to level, up to a line that isn't indented past reference."""  #231 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def _coconut_where_step_0(acc):  #232 (line in Coconut source)
        return _coconut_tail_call_of((bind))((bind)(_parser(spaces), (lambda _: indentLevel)),  #233 (line in Coconut source)
            (lambda actual: optional(eof).__bind__(_coconut_partial(_coconut_where_next_item_0, acc, actual))))  #234 (line in Coconut source)

    @_coconut_tco  #236 (line in Coconut source)
    def _coconut_where_next_item_0(so_far, actual, done):  #236 (line in Coconut source)
        if (isinstance)(done, Just) or actual <= reference:  #237 (line in Coconut source)
            return _coconut_tail_call_of(pure)(_pushed(so_far))  #237 (line in Coconut source)
        if actual == level:  #238 (line in Coconut source)
            return _coconut_tail_call_of((bind))(_parser(item), (lambda x: _coconut_where_step_0(_push(so_far, x))))  #238 (line in Coconut source)
        return _coconut_tail_call_of(incorrectIndent)(eq, level, actual)  #239 (line in Coconut source)



    return _coconut_tail_call_of(_coconut_where_step_0)(())  #232 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_items)  #230 (line in Coconut source)


if TYPE_CHECKING:  #243 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #243 (line in Coconut source)
    _coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #243 (line in Coconut source)
    @_coconut.typing.overload  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def lineFold(spaces: Parsec[T.Any], action: _coconut.typing.Callable[[Parsec[Unit]], Parsec[_coconut_typevar_A_3]]) -> Parsec[_coconut_typevar_A_3]:  #243 (line in Coconut source)
        """
    lineFold :: MonadParsec e s m => m () -> (m () -> m a) -> m a
    -- something that can go on over several lines, as long as they're
    --  indented more than its start. action is given the parser to use for
    --  white space inside of it (which should not follow the last part):
    --
    --      L.lineFold(spaces, inside => sepBy1(word, try_(inside)))
    """  #243 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #243 (line in Coconut source)
    @_coconut.typing.overload  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def lineFold(spaces: T.Any, action: _coconut.typing.Callable[[Parsec[Unit]], _coconut_typevar_M_2]) -> _coconut_typevar_M_2:  #243 (line in Coconut source)
        """
    lineFold :: MonadParsec e s m => m () -> (m () -> m a) -> m a
    -- something that can go on over several lines, as long as they're
    --  indented more than its start. action is given the parser to use for
    --  white space inside of it (which should not follow the last part):
    --
    --      L.lineFold(spaces, inside => sepBy1(word, try_(inside)))
    """  #243 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def lineFold(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)
        """
    lineFold :: MonadParsec e s m => m () -> (m () -> m a) -> m a
    -- something that can go on over several lines, as long as they're
    --  indented more than its start. action is given the parser to use for
    --  white space inside of it (which should not follow the last part):
    --
    --      L.lineFold(spaces, inside => sepBy1(word, try_(inside)))
    """  #243 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #243 (line in Coconut source)
else:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    @_coconut_match_params('0 spaces, action')  #251 (line in Coconut source)
    def lineFold(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)
        """
    lineFold :: MonadParsec e s m => m () -> (m () -> m a) -> m a
    -- something that can go on over several lines, as long as they're
    --  indented more than its start. action is given the parser to use for
    --  white space inside of it (which should not follow the last part):
    --
    --      L.lineFold(spaces, inside => sepBy1(word, try_(inside)))
    """  #243 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #243 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #243 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
        if not _coconut_match_check_3:  #254 (line in Coconut source)
            if TYPE_CHECKING:  #254 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_sentinel  #254 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #254 (line in Coconut source)
                spaces = _coconut_sentinel  #254 (line in Coconut source)
                action = _coconut_sentinel  #254 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("spaces" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spaces")  #254 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #254 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_match_temp_14  #254 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_match_temp_15  #254 (line in Coconut source)
                if not _coconut_match_kwargs:  #254 (line in Coconut source)
                    _coconut_match_check_3 = True  #254 (line in Coconut source)
            if _coconut_match_check_3:  #254 (line in Coconut source)
                spaces = _coconut_match_set_name_spaces  #254 (line in Coconut source)
                action = _coconut_match_set_name_action  #254 (line in Coconut source)

                return _coconut_tail_call_of((bind))((bind)(_parser(spaces), (lambda _: indentLevel)),  #254 (line in Coconut source)
                    (lambda reference: action(indentGuard(spaces, gt, reference).__fmap__(const(())))))  #255 (line in Coconut source)


# Characters and numbers:



        if _coconut_match_check_3 is False:  #243 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def lineFold[A, M]:', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)




@_coconut_tco  #262 (line in Coconut source)
def _char_literal(s: str) -> Parsec[str]:  #262 (line in Coconut source)
    _coconut_case_match_to_1 = readLitChar(s)  #263 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #264 (line in Coconut source)
    if TYPE_CHECKING:  #264 (line in Coconut source)
        _coconut_match_set_name_c = _coconut_sentinel  #264 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #264 (line in Coconut source)
        c = _coconut_sentinel  #264 (line in Coconut source)
        rest = _coconut_sentinel  #264 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 1):  #264 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_case_match_to_1[0]  #264 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #264 (line in Coconut source)
            _coconut_match_set_name_c = _coconut_match_temp_16[0]  #264 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_16[1]  #264 (line in Coconut source)
            _coconut_case_match_check_1 = True  #264 (line in Coconut source)
    if _coconut_case_match_check_1:  #264 (line in Coconut source)
        c = _coconut_match_set_name_c  #264 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #264 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #264 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(c, rest)] = skipCount(len(s) - len(rest), anySingle).__fmap__(const(c))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #264 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #264 (line in Coconut source)
        return _coconut_tail_call_of(skipCount(len(s) - len(rest), anySingle).__fmap__)(const(c))  #264 (line in Coconut source)
    return _coconut_tail_call_of(unexpected)(Tokens(s[0]))  #265 (line in Coconut source)


#: charLiteral :: MonadParsec e s m => m Char
#: -- one character, or the escape sequence for one, as in a Haskell
#: --  literal; a string literal is then
#: --      char('"').__bind__(_ => manyTill(L.charLiteral, char('"')))
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char_literal)  #262 (line in Coconut source)


charLiteral: Parsec[str] = label(  #272 (line in Coconut source)
    "literal character", _made_of((), lookAhead(count_(1, 10, anySingle)).__bind__(_coconut_base_compose("".join, (_char_literal, 0, False)))))  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #272 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def _digits(name: Maybe[str], pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[str]:  #277 (line in Coconut source)
    """One or more digits, as a str even if the input is bytes."""  #278 (line in Coconut source)
    return _coconut_tail_call_of(takeWhile1P(name, pred).__fmap__)(lambda ds: ds.decode("ascii") if (isinstance)(ds, bytes) else ds)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_digits)  #277 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _integer(base: int, name: str, pred: _coconut.typing.Callable[[T.Any], bool]) -> Parsec[int]:  #282 (line in Coconut source)
    return _coconut_tail_call_of(label)(name, _digits(nothing, pred).__fmap__(_coconut_complex_partial(int, {1: base}, 2, ())))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_integer)  #282 (line in Coconut source)


_decimal: Parsec[str] = _digits(Just("digit"), isDigit)  #286 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #286 (line in Coconut source)

#: decimal :: (MonadParsec e s m, Num a) => m a
#: -- an integer, without a sign
decimal: Parsec[int] = label("integer", _decimal.__fmap__(int))  #290 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #290 (line in Coconut source)

#: binary :: (MonadParsec e s m, Num a) => m a
#: -- an integer in base 2, without any prefix; for 0b101, parse
#: --  string("0b") and then binary (and likewise for octal and hexadecimal)
binary: Parsec[int] = _integer(2, "binary integer", ((lambda _: _ in "01") if TYPE_CHECKING else _coconut_implicit_lambda(lambda _=None: _ in "01")))  #295 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #295 (line in Coconut source)
octal: Parsec[int] = _integer(8, "octal integer", isOctDigit)  #296 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #296 (line in Coconut source)
hexadecimal: Parsec[int] = _integer(16, "hexadecimal integer", isHexDigit)  #297 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #297 (line in Coconut source)


def _numbers(point: Parsec[T.Any], exponent: Parsec[T.Any], sign: Parsec[T.Any], digits: Parsec[str]) -> T.Any:  #300 (line in Coconut source)
    """The scientific and float parsers, given parsers of ".", "e", "-" or "+", and digits."""  #301 (line in Coconut source)
    _coconut_where_fraction_0 = point.__bind__(lambda _: digits).__fmap__((_coconut_left_section(_coconut.operator.add, ".")))  #311 (line in Coconut source)
    _coconut_where_power_0 = exponent.__bind__(lambda _: option("", sign)).__bind__(lambda s: digits.__fmap__(lambda ds: "e" + s + ds))  #312 (line in Coconut source)


    return (  #302 (line in Coconut source)
        digits.__bind__(lambda whole: option("", try_(_coconut_where_fraction_0)).__bind__(  #303 (line in Coconut source)
            lambda part: option("", try_(_coconut_where_power_0)).__fmap__(lambda e: T.cast(Just[Scientific], _from_text(whole + part + e)).x))),  #304 (line in Coconut source)
        digits.__bind__(lambda whole:  #306 (line in Coconut source)
            (_coconut_where_fraction_0.__bind__(lambda part: option("", try_(_coconut_where_power_0)).__fmap__((_coconut_left_section(_coconut.operator.add, part))))  #307 (line in Coconut source)
            .__alt__(_coconut_where_power_0).__fmap__(lambda rest: _Float(whole + rest)))))  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #300 (line in Coconut source)


_scientific, _float = _numbers(char("."), char_("e"), char("+").__alt__(char("-")), _decimal)  #315 (line in Coconut source)

#: scientific :: MonadParsec e s m => m Scientific
#: -- a number, with or without a decimal point and an exponent, and
#: --  without rounding it
scientific: Parsec[Scientific] = _made_of((), _scientific)  #320 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #320 (line in Coconut source)

#: float :: (MonadParsec e s m, RealFloat a) => m a
#: -- a number that has a decimal point, an exponent, or both; for numbers
#: --  that might have neither, use scientific or try_(float) <|> decimal
float: Parsec[_Float] = _made_of((), _float)  #325 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #325 (line in Coconut source)


if TYPE_CHECKING:  #328 (line in Coconut source)
    _coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #328 (line in Coconut source)
    _coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #328 (line in Coconut source)
    @_coconut.typing.overload  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def signed(spaces: Parsec[T.Any], p: Parsec[_coconut_typevar_N_0]) -> Parsec[_coconut_typevar_N_0]:  #328 (line in Coconut source)
        """
    signed :: (MonadParsec e s m, Num a) => m () -> m a -> m a
    -- a number that might have a sign before it, with spaces allowed after
    --  the sign (pure(()) for none)
    """  #328 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #328 (line in Coconut source)
    @_coconut.typing.overload  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def signed(spaces: T.Any, p: _coconut_typevar_M_3) -> _coconut_typevar_M_3:  #328 (line in Coconut source)
        """
    signed :: (MonadParsec e s m, Num a) => m () -> m a -> m a
    -- a number that might have a sign before it, with spaces allowed after
    --  the sign (pure(()) for none)
    """  #328 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def signed(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)
        """
    signed :: (MonadParsec e s m, Num a) => m () -> m a -> m a
    -- a number that might have a sign before it, with spaces allowed after
    --  the sign (pure(()) for none)
    """  #328 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #328 (line in Coconut source)
else:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    @_coconut_match_params('0 spaces, p')  #333 (line in Coconut source)
    def signed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)
        """
    signed :: (MonadParsec e s m, Num a) => m () -> m a -> m a
    -- a number that might have a sign before it, with spaces allowed after
    --  the sign (pure(()) for none)
    """  #328 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #328 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
        if not _coconut_match_check_4:  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_sentinel  #336 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_sentinel  #336 (line in Coconut source)
                spaces = _coconut_sentinel  #336 (line in Coconut source)
                p = _coconut_sentinel  #336 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("spaces" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #336 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spaces")  #336 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #336 (line in Coconut source)
                _coconut_match_set_name_spaces = _coconut_match_temp_17  #336 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_18  #336 (line in Coconut source)
                if not _coconut_match_kwargs:  #336 (line in Coconut source)
                    _coconut_match_check_4 = True  #336 (line in Coconut source)
            if _coconut_match_check_4:  #336 (line in Coconut source)
                spaces = _coconut_match_set_name_spaces  #336 (line in Coconut source)
                p = _coconut_match_set_name_p  #336 (line in Coconut source)

                _coconut_where_sign_0 = char("+").__fmap__(const(ident)).__alt__(char("-").__fmap__(const((_coconut_minus))))  #337 (line in Coconut source)


                return _coconut_tail_call_of(_made_of)((spaces, p), (bind)(option(ident, lexeme(spaces, _coconut_where_sign_0)), (lambda f: (fmap)(f, _parser(p)))))  #336 (line in Coconut source)


        if _coconut_match_check_4 is False:  #328 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def signed[N, M]:', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)




__all__ = [  #340 (line in Coconut source)
    "indentGuard",  #341 (line in Coconut source)
    "IndentNone",  #342 (line in Coconut source)
    "IndentMany",  #343 (line in Coconut source)
    "IndentSome",  #344 (line in Coconut source)
    "space",  #345 (line in Coconut source)
    "lexeme",  #346 (line in Coconut source)
    "symbol",  #347 (line in Coconut source)
    "symbol_",  #348 (line in Coconut source)
    "skipLineComment",  #349 (line in Coconut source)
    "skipBlockComment",  #350 (line in Coconut source)
    "skipBlockCommentNested",  #351 (line in Coconut source)
    "indentLevel",  #352 (line in Coconut source)
    "incorrectIndent",  #353 (line in Coconut source)
    "nonIndented",  #354 (line in Coconut source)
    "IndentOpt",  #355 (line in Coconut source)
    "indentBlock",  #356 (line in Coconut source)
    "lineFold",  #357 (line in Coconut source)
    "charLiteral",  #358 (line in Coconut source)
    "decimal",  #359 (line in Coconut source)
    "binary",  #360 (line in Coconut source)
    "octal",  #361 (line in Coconut source)
    "hexadecimal",  #362 (line in Coconut source)
    "scientific",  #363 (line in Coconut source)
    "float",  #364 (line in Coconut source)
    "signed"]  #365 (line in Coconut source)
