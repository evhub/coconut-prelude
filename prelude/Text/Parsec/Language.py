#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf37f4e6a

# Compiled with Coconut version 3.4.0-post_dev17
# This file was compiled from ../../../prelude-source/Text/Parsec/Language.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Parsec.Language: language definitions for Text.Parsec.Token.

A LanguageDef describes a language's lexical structure (comments,
identifiers, operators, and reserved words); emptyDef, haskellStyle,
javaStyle, haskell98Def, and haskellDef are ready-made ones, and
._replace(...) makes a variant:

    from prelude.Text.Parsec.Language import javaStyle

    calc = javaStyle._replace(reservedNames=["let", "in"], reservedOpNames=["=", "+", "*"])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev17', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.Text.Parsec import Parsec  #16 (line in Coconut source)
from prelude.Text.Parsec import letter  #16 (line in Coconut source)
from prelude.Text.Parsec import alphaNum  #16 (line in Coconut source)
from prelude.Text.Parsec import oneOf  #16 (line in Coconut source)
from prelude.Text.Parsec import char  #16 (line in Coconut source)


#: the characters Haskell's operators are made of
_op_chars = ":!#$%&*+./<=>?@\\^|-~"  #20 (line in Coconut source)


class LanguageDef(_coconut.typing.NamedTuple("LanguageDef", [("commentStart", 'str'), ("commentEnd", 'str'), ("commentLine", 'str'), ("nestedComments", 'bool'), ("identStart", 'T.Any'), ("identLetter", 'T.Any'), ("opStart", 'T.Any'), ("opLetter", 'T.Any'), ("reservedNames", '_coconut.typing.Sequence[str]'), ("reservedOpNames", '_coconut.typing.Sequence[str]'), ("caseSensitive", 'bool')])):  #23 (line in Coconut source)
    """
    data GenLanguageDef s u m = LanguageDef {
        commentStart, commentEnd, commentLine :: String,
        nestedComments :: Bool,
        identStart, identLetter, opStart, opLetter :: ParsecT s u m Char,
        reservedNames, reservedOpNames :: [String],
        caseSensitive :: Bool}
    -- (an empty comment string means the language has no such comments)
    """  #44 (line in Coconut source)


    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('commentStart', 'commentEnd', 'commentLine', 'nestedComments', 'identStart', 'identLetter', 'opStart', 'opLetter', 'reservedNames', 'reservedOpNames', 'caseSensitive')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        commentStart: str  #23 (line in Coconut source)
        commentEnd: str  #23 (line in Coconut source)
        commentLine: str  #23 (line in Coconut source)
        nestedComments: bool  #23 (line in Coconut source)
        identStart: T.Any  #23 (line in Coconut source)
        identLetter: T.Any  #23 (line in Coconut source)
        opStart: T.Any  #23 (line in Coconut source)
        opLetter: T.Any  #23 (line in Coconut source)
        reservedNames: _coconut.typing.Sequence[str]  #23 (line in Coconut source)
        reservedOpNames: _coconut.typing.Sequence[str]  #23 (line in Coconut source)
        caseSensitive: bool  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (commentStart, commentEnd, commentLine, nestedComments, identStart, identLetter, opStart, opLetter, reservedNames, reservedOpNames, caseSensitive,) = _coconut.data_field_getters(11)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
    def __new__(cls,  #23 (line in Coconut source)
        commentStart: str="",  #24 (line in Coconut source)
        commentEnd: str="",  #25 (line in Coconut source)
        commentLine: str="",  #26 (line in Coconut source)
        nestedComments: bool=True,  #27 (line in Coconut source)
        identStart: T.Any=None,  #28 (line in Coconut source)
        identLetter: T.Any=None,  #29 (line in Coconut source)
        opStart: T.Any=None,  #30 (line in Coconut source)
        opLetter: T.Any=None,  #31 (line in Coconut source)
        reservedNames: _coconut.typing.Sequence[str]=(),  #32 (line in Coconut source)
        reservedOpNames: _coconut.typing.Sequence[str]=(),  #33 (line in Coconut source)
        caseSensitive: bool=True):  #34 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (commentStart, commentEnd, commentLine, nestedComments, identStart, identLetter, opStart, opLetter, reservedNames, reservedOpNames, caseSensitive))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10]}  #23 (line in Coconut source)
        _field_defaults = {"commentStart": __new__.__defaults__[0], "commentEnd": __new__.__defaults__[1], "commentLine": __new__.__defaults__[2], "nestedComments": __new__.__defaults__[3], "identStart": __new__.__defaults__[4], "identLetter": __new__.__defaults__[5], "opStart": __new__.__defaults__[6], "opLetter": __new__.__defaults__[7], "reservedNames": __new__.__defaults__[8], "reservedOpNames": __new__.__defaults__[9], "caseSensitive": __new__.__defaults__[10]}  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('commentStart', 'commentEnd', 'commentLine', 'nestedComments', 'identStart', 'identLetter', 'opStart', 'opLetter', 'reservedNames', 'reservedOpNames', 'caseSensitive'))  #23 (line in Coconut source)

GenLanguageDef = LanguageDef  #47 (line in Coconut source)


@_coconut_tco  #50 (line in Coconut source)
def _alt(p: T.Any, q: T.Any) -> Parsec:  #50 (line in Coconut source)
    return _coconut_tail_call_of(p.__alt__)(q)  #50 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alt)  #50 (line in Coconut source)


_ident_letter: Parsec = (_alt)(alphaNum, oneOf("_'"))  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
_op_letter: Parsec = oneOf(_op_chars)  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


#: emptyDef :: LanguageDef st
#: -- no comments or reserved words; identifiers start with a letter or _
emptyDef: LanguageDef = LanguageDef(  #58 (line in Coconut source)
    identStart=(_alt)(letter, char("_")),  #59 (line in Coconut source)
    identLetter=_ident_letter,  #60 (line in Coconut source)
    opStart=_op_letter,  #61 (line in Coconut source)
    opLetter=_op_letter)  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)

#: haskellStyle :: LanguageDef st
#: -- Haskell's comments ({- -} nested, and --), identifiers, and operators
haskellStyle: LanguageDef = emptyDef._replace(  #67 (line in Coconut source)
    commentStart="{-",  #68 (line in Coconut source)
    commentEnd="-}",  #69 (line in Coconut source)
    commentLine="--",  #70 (line in Coconut source)
    identStart=letter)  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)

#: javaStyle :: LanguageDef st
#: -- Java's comments (/* */ and //) and identifiers; not case sensitive
javaStyle: LanguageDef = emptyDef._replace(  #76 (line in Coconut source)
    commentStart="/*",  #77 (line in Coconut source)
    commentEnd="*/",  #78 (line in Coconut source)
    commentLine="//",  #79 (line in Coconut source)
    identStart=letter,  #80 (line in Coconut source)
    caseSensitive=False)  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)

#: haskell98Def :: LanguageDef st
haskell98Def: LanguageDef = haskellStyle._replace(  #85 (line in Coconut source)
    reservedOpNames=("::", "..", "=", "\\", "|", "<-", "->", "@", "~", "=>"),  #86 (line in Coconut source)
    reservedNames=(  #87 (line in Coconut source)
        "let", "in", "case", "of", "if", "then", "else", "data", "type", "class", "default", "deriving", "do",  #88 (line in Coconut source)
        "import", "infix", "infixl", "infixr", "instance", "module", "newtype", "where", "primitive"))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)

#: haskellDef :: LanguageDef st
#: -- Haskell 98 plus GHC's extra reserved words and # in identifiers
haskellDef: LanguageDef = haskell98Def._replace(  #95 (line in Coconut source)
    identLetter=(_alt)(_ident_letter, char("#")),  #96 (line in Coconut source)
    reservedNames=tuple(haskell98Def.reservedNames) + (  #97 (line in Coconut source)
        "foreign", "import", "export", "primitive", "_ccall_", "_casm_", "forall"))  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)


#: mondrianDef :: LanguageDef st
mondrianDef: LanguageDef = javaStyle._replace(  #104 (line in Coconut source)
    reservedNames=(  #105 (line in Coconut source)
        "case", "class", "default", "extends", "import", "in", "infix", "instance", "let", "new", "of", "package"),  #106 (line in Coconut source)
    caseSensitive=True)  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)

from prelude.Text.Parsec.Token import GenTokenParser  # NOQA (it needs LanguageDef)  #111 (line in Coconut source)
from prelude.Text.Parsec.Token import makeTokenParser  # NOQA (it needs LanguageDef)  #111 (line in Coconut source)

#: haskell :: TokenParser st
#: -- a lexer for Haskell
haskell: GenTokenParser = makeTokenParser(haskellDef)  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)

#: mondrian :: TokenParser st
mondrian: GenTokenParser = makeTokenParser(mondrianDef)  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


__all__ = [  #121 (line in Coconut source)
    "LanguageDef",  #122 (line in Coconut source)
    "GenLanguageDef",  #123 (line in Coconut source)
    "emptyDef",  #124 (line in Coconut source)
    "haskellStyle",  #125 (line in Coconut source)
    "javaStyle",  #126 (line in Coconut source)
    "haskell98Def",  #127 (line in Coconut source)
    "haskellDef",  #128 (line in Coconut source)
    "mondrianDef",  #129 (line in Coconut source)
    "haskell",  #130 (line in Coconut source)
    "mondrian"]  #131 (line in Coconut source)
