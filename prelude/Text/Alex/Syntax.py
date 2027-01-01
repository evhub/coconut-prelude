#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc9b27c00

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Alex/Syntax.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Alex.Syntax: reads the patterns and macros of a lexer. Spaces, and
comments from -- to the end of a line, can be anywhere in them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Text.Alex.CharSet import CharSet  #11 (line in Coconut source)
from prelude.Text.Alex.CharSet import charSet  #11 (line in Coconut source)
from prelude.Text.Alex.CharSet import charSetComplement  #11 (line in Coconut source)
from prelude.Text.Alex.CharSet import charSetMinus  #11 (line in Coconut source)
from prelude.Text.Alex.CharSet import charSetRange  #11 (line in Coconut source)
from prelude.Text.Alex.CharSet import charSetSingleton  #11 (line in Coconut source)
from prelude.Text.Alex.CharSet import setUnions  #11 (line in Coconut source)
from prelude.Text.Megaparsec import Parsec  #15 (line in Coconut source)
from prelude.Text.Megaparsec import between  #15 (line in Coconut source)
from prelude.Text.Megaparsec import choice  #15 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #15 (line in Coconut source)
from prelude.Text.Megaparsec import errorBundlePretty  #15 (line in Coconut source)
from prelude.Text.Megaparsec import many  #15 (line in Coconut source)
from prelude.Text.Megaparsec import notFollowedBy  #15 (line in Coconut source)
from prelude.Text.Megaparsec import option  #15 (line in Coconut source)
from prelude.Text.Megaparsec import optional  #15 (line in Coconut source)
from prelude.Text.Megaparsec import runParser  #15 (line in Coconut source)
from prelude.Text.Megaparsec import satisfy  #15 (line in Coconut source)
from prelude.Text.Megaparsec import sepBy1  #15 (line in Coconut source)
from prelude.Text.Megaparsec import single  #15 (line in Coconut source)
from prelude.Text.Megaparsec import some  #15 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhile1P  #15 (line in Coconut source)
from prelude.Text.Megaparsec import takeWhileP  #15 (line in Coconut source)
from prelude.Text.Megaparsec import try_  #15 (line in Coconut source)
from prelude.Text.Megaparsec.Char import string  #34 (line in Coconut source)


# What patterns are:


class _coconut_union_RExp(_coconut.union_base):  #40 (line in Coconut source)
    """
    data RExp = Eps | Ch CharSet | RExp :%% RExp | RExp :|| RExp | Star RExp | Plus RExp | Ques RExp
    -- a regular expression: nothing, one of some characters, one after
    --  another, one or the other, any number, at least one, or perhaps one
    """  #45 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Eps], _coconut.typing.Type[Ch], _coconut.typing.Type[Seq], _coconut.typing.Type[Alt], _coconut.typing.Type[Star], _coconut.typing.Type[Plus], _coconut.typing.Type[Ques]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RExp]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('Eps', 'Ch', 'Seq', 'Alt', 'Star', 'Plus', 'Ques')  #40 (line in Coconut source)

    def __showsPrec__(self: RExp, _d: int) -> (_coconut.typing.Callable[[str], str]):  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
        return (_coconut_left_section(_coconut.operator.add, shown(self)))  #55 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #40 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RExp = _coconut.class_named(_coconut_py_str('RExp'))(_coconut_union_RExp)  #40 (line in Coconut source)
class Eps(_coconut_union_RExp, _coconut.collections.namedtuple("Eps", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)

class Ch(_coconut_union_RExp, _coconut.NamedTuple("Ch", [("chars", 'CharSet')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('chars',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        chars: CharSet  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (chars,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('chars',))  #47 (line in Coconut source)
class Seq(_coconut_union_RExp, _coconut.NamedTuple("Seq", [("first", 'RExp'), ("second", 'RExp')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('first', 'second')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        first: RExp  #48 (line in Coconut source)
        second: RExp  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #48 (line in Coconut source)
class Alt(_coconut_union_RExp, _coconut.NamedTuple("Alt", [("first", 'RExp'), ("second", 'RExp')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('first', 'second')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        first: RExp  #49 (line in Coconut source)
        second: RExp  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #49 (line in Coconut source)
class Star(_coconut_union_RExp, _coconut.NamedTuple("Star", [("inside", 'RExp')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('inside',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        inside: RExp  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inside,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inside',))  #50 (line in Coconut source)
class Plus(_coconut_union_RExp, _coconut.NamedTuple("Plus", [("inside", 'RExp')]), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('inside',)  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        inside: RExp  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inside,) = _coconut.data_field_getters(1)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inside',))  #51 (line in Coconut source)
class Ques(_coconut_union_RExp, _coconut.NamedTuple("Ques", [("inside", 'RExp')]), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('inside',)  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        inside: RExp  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inside,) = _coconut.data_field_getters(1)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inside',))  #52 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    RExp: _coconut.typing.TypeAlias = Eps | Ch | Seq | Alt | Star | Plus | Ques  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_RExp.__union_variants__ = (Eps, Ch, Seq, Alt, Star, Plus, Ques)  #40 (line in Coconut source)
    _coconut_union_RExp.__union__ = _coconut_union_RExp  #40 (line in Coconut source)
    RExp = _coconut_union_RExp  #40 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    def shown(pattern: RExp) -> str:  #58 (line in Coconut source)
        """
    show :: RExp -> String
    -- without saying which characters
    """  #58 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #58 (line in Coconut source)
            if _coconut.isinstance(pattern, Eps) or _coconut.isinstance(pattern, Ch) or _coconut.isinstance(pattern, Seq) or _coconut.isinstance(pattern, Alt) or _coconut.isinstance(pattern, Star) or _coconut.isinstance(pattern, Plus) or _coconut.isinstance(pattern, Ques):  #58 (line in Coconut source)
                pass  #58 (line in Coconut source)
            else:  #58 (line in Coconut source)
                _coconut.match_must_be_total(pattern)  #58 (line in Coconut source)
        if _coconut.isinstance(pattern, Eps):  #64 (line in Coconut source)
            return "()"  #64 (line in Coconut source)
        if _coconut.isinstance(pattern, Ch):  #65 (line in Coconut source)
            return "[..]"  #65 (line in Coconut source)
        if _coconut.isinstance(pattern, Seq):  #66 (line in Coconut source)
            _coconut_case_a_0 = pattern.first  #66 (line in Coconut source)
            _coconut_case_b_0 = pattern.second  #66 (line in Coconut source)
            return shown(_coconut_case_a_0) + shown(_coconut_case_b_0)  #66 (line in Coconut source)
        if _coconut.isinstance(pattern, Alt):  #67 (line in Coconut source)
            _coconut_case_a_1 = pattern.first  #67 (line in Coconut source)
            _coconut_case_b_1 = pattern.second  #67 (line in Coconut source)
            return shown(_coconut_case_a_1) + "|" + shown(_coconut_case_b_1)  #67 (line in Coconut source)
        if _coconut.isinstance(pattern, Star):  #68 (line in Coconut source)
            _coconut_case_a_2 = pattern.inside  #68 (line in Coconut source)
            return shown(_coconut_case_a_2) + "*"  #68 (line in Coconut source)
        if _coconut.isinstance(pattern, Plus):  #69 (line in Coconut source)
            _coconut_case_a_3 = pattern.inside  #69 (line in Coconut source)
            return shown(_coconut_case_a_3) + "+"  #69 (line in Coconut source)
        if _coconut.isinstance(pattern, Ques):  #70 (line in Coconut source)
            _coconut_case_a_4 = pattern.inside  #70 (line in Coconut source)
            return shown(_coconut_case_a_4) + "?"  #70 (line in Coconut source)


        raise _coconut.NotImplementedError  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    @_coconut_match_params('1 pattern', {"pattern": 'RExp', "return": 'str'})  #58 (line in Coconut source)
    def shown(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
        """
    show :: RExp -> String
    -- without saying which characters
    """  #58 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Eps):  #64 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Eps and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Eps, 'Eps', 0)  #64 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)

                return "()"  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Ch):  #65 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Ch and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, Ch, 'Ch', 1)  #65 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)

                return "[..]"  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Seq):  #66 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Seq and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, Seq, 'Seq', 2)  #66 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_5[0]  #66 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_5[1]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                a = _coconut_match_set_name_a  #66 (line in Coconut source)
                b = _coconut_match_set_name_b  #66 (line in Coconut source)

                return shown(a) + shown(b)  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #67 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Alt):  #67 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Alt and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, Alt, 'Alt', 2)  #67 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #67 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_7[0]  #67 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_7[1]  #67 (line in Coconut source)
                        if not _coconut_match_kwargs:  #67 (line in Coconut source)
                            _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                a = _coconut_match_set_name_a  #67 (line in Coconut source)
                b = _coconut_match_set_name_b  #67 (line in Coconut source)

                return shown(a) + "|" + shown(b)  #67 (line in Coconut source)

        if not _coconut_match_check_0:  #68 (line in Coconut source)
            if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Star):  #68 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Star and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, Star, 'Star', 1)  #68 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_9[0]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_match_check_0:  #68 (line in Coconut source)
                a = _coconut_match_set_name_a  #68 (line in Coconut source)

                return shown(a) + "*"  #68 (line in Coconut source)

        if not _coconut_match_check_0:  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Plus):  #69 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Plus and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, Plus, 'Plus', 1)  #69 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #69 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[0]  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_match_check_0:  #69 (line in Coconut source)
                a = _coconut_match_set_name_a  #69 (line in Coconut source)

                return shown(a) + "+"  #69 (line in Coconut source)

        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if _coconut_match_args_len == 1:  #70 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Ques):  #70 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Ques and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, Ques, 'Ques', 1)  #70 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #70 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_13[0]  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                a = _coconut_match_set_name_a  #70 (line in Coconut source)

                return shown(a) + "?"  #70 (line in Coconut source)



        if _coconut_match_check_0 is False:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def shown', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




if TYPE_CHECKING:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def nullable(pattern: RExp) -> bool:  #73 (line in Coconut source)
        """
    nullable :: RExp -> Bool
    -- can it be of no characters?
    """  #73 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #73 (line in Coconut source)
            if _coconut.isinstance(pattern, Eps) or _coconut.isinstance(pattern, Star) or _coconut.isinstance(pattern, Ques) or _coconut.isinstance(pattern, Ch) or _coconut.isinstance(pattern, Seq) or _coconut.isinstance(pattern, Alt) or _coconut.isinstance(pattern, Plus):  #73 (line in Coconut source)
                pass  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(pattern)  #73 (line in Coconut source)
        if (_coconut.isinstance(pattern, Eps) or _coconut.isinstance(pattern, Star) or _coconut.isinstance(pattern, Ques)):  #79 (line in Coconut source)
            return True  #79 (line in Coconut source)
        if _coconut.isinstance(pattern, Ch):  #80 (line in Coconut source)
            return False  #80 (line in Coconut source)
        if _coconut.isinstance(pattern, Seq):  #81 (line in Coconut source)
            _coconut_case_a_5 = pattern.first  #81 (line in Coconut source)
            _coconut_case_b_2 = pattern.second  #81 (line in Coconut source)
            return nullable(_coconut_case_a_5) and nullable(_coconut_case_b_2)  #81 (line in Coconut source)
        if _coconut.isinstance(pattern, Alt):  #82 (line in Coconut source)
            _coconut_case_a_6 = pattern.first  #82 (line in Coconut source)
            _coconut_case_b_3 = pattern.second  #82 (line in Coconut source)
            return nullable(_coconut_case_a_6) or nullable(_coconut_case_b_3)  #82 (line in Coconut source)
        if _coconut.isinstance(pattern, Plus):  #83 (line in Coconut source)
            _coconut_case_a_7 = pattern.inside  #83 (line in Coconut source)
            return nullable(_coconut_case_a_7)  #83 (line in Coconut source)


        raise _coconut.NotImplementedError  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    @_coconut_match_params('1 pattern', {"pattern": 'RExp', "return": 'bool'})  #73 (line in Coconut source)
    def nullable(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """
    nullable :: RExp -> Bool
    -- can it be of no characters?
    """  #73 (line in Coconut source)
        while True:  #73 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #73 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
            if not _coconut_match_check_1:  #79 (line in Coconut source)
                if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_1 = True  #79 (line in Coconut source)
                if _coconut_match_check_1:  #79 (line in Coconut source)
                    _coconut_match_check_1 = False  #79 (line in Coconut source)
                    if not _coconut_match_check_1:  #79 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_14, Eps):  #79 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Eps and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, Eps, 'Eps', 0)  #79 (line in Coconut source)
                            if _coconut_match_temp_15 is not None:  #79 (line in Coconut source)
                                _coconut_match_check_1 = True  #79 (line in Coconut source)

                    if not _coconut_match_check_1:  #79 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14  #79 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_16, Star):  #79 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Star and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, Star, 'Star', 1)  #79 (line in Coconut source)
                            if _coconut_match_temp_17 is not None:  #79 (line in Coconut source)
                                _coconut_match_check_1 = True  #79 (line in Coconut source)

                    if not _coconut_match_check_1:  #79 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_14  #79 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, Ques):  #79 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Ques and _coconut.len(_coconut_match_temp_18) == 1 else _coconut_match_data_fields(_coconut_match_temp_18, Ques, 'Ques', 1)  #79 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #79 (line in Coconut source)
                                _coconut_match_check_1 = True  #79 (line in Coconut source)

                if _coconut_match_check_1:  #79 (line in Coconut source)

                    return True  #79 (line in Coconut source)

            if not _coconut_match_check_1:  #80 (line in Coconut source)
                if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #80 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, Ch):  #80 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is Ch and _coconut.len(_coconut_match_temp_20) == 1 else _coconut_match_data_fields(_coconut_match_temp_20, Ch, 'Ch', 1)  #80 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #80 (line in Coconut source)
                            if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                _coconut_match_check_1 = True  #80 (line in Coconut source)
                if _coconut_match_check_1:  #80 (line in Coconut source)

                    return False  #80 (line in Coconut source)

            if not _coconut_match_check_1:  #81 (line in Coconut source)
                if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #81 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, Seq):  #81 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Seq and _coconut.len(_coconut_match_temp_22) == 2 else _coconut_match_data_fields(_coconut_match_temp_22, Seq, 'Seq', 2)  #81 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #81 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_23[0]  #81 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_23[1]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_1 = True  #81 (line in Coconut source)
                if _coconut_match_check_1:  #81 (line in Coconut source)
                    a = _coconut_match_set_name_a  #81 (line in Coconut source)
                    b = _coconut_match_set_name_b  #81 (line in Coconut source)

                    if TYPE_CHECKING:  #81 (line in Coconut source)
                        return nullable(a) and nullable(b)  #81 (line in Coconut source)
                    else:  #81 (line in Coconut source)
                        _coconut_tail_operand_0 = nullable(a)  #81 (line in Coconut source)
                        if not _coconut_tail_operand_0:  #81 (line in Coconut source)
                            return _coconut_tail_operand_0  #81 (line in Coconut source)
                        try:  #81 (line in Coconut source)
                            _coconut_tre_check_0 = nullable is _coconut_recursive_func_0  #81 (line in Coconut source)
                        except _coconut.NameError:  #81 (line in Coconut source)
                            _coconut_tre_check_0 = False  #81 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #81 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (b,), {}  #81 (line in Coconut source)
                            continue  #81 (line in Coconut source)
                        else:  #81 (line in Coconut source)
                            return _coconut_tail_call_of(nullable)(b)  #81 (line in Coconut source)


            if not _coconut_match_check_1:  #82 (line in Coconut source)
                if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #82 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, Alt):  #82 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is Alt and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, Alt, 'Alt', 2)  #82 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #82 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_25[0]  #82 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_25[1]  #82 (line in Coconut source)
                            if not _coconut_match_kwargs:  #82 (line in Coconut source)
                                _coconut_match_check_1 = True  #82 (line in Coconut source)
                if _coconut_match_check_1:  #82 (line in Coconut source)
                    a = _coconut_match_set_name_a  #82 (line in Coconut source)
                    b = _coconut_match_set_name_b  #82 (line in Coconut source)

                    if TYPE_CHECKING:  #82 (line in Coconut source)
                        return nullable(a) or nullable(b)  #82 (line in Coconut source)
                    else:  #82 (line in Coconut source)
                        _coconut_tail_operand_0 = nullable(a)  #82 (line in Coconut source)
                        if _coconut_tail_operand_0:  #82 (line in Coconut source)
                            return _coconut_tail_operand_0  #82 (line in Coconut source)
                        try:  #82 (line in Coconut source)
                            _coconut_tre_check_0 = nullable is _coconut_recursive_func_0  #82 (line in Coconut source)
                        except _coconut.NameError:  #82 (line in Coconut source)
                            _coconut_tre_check_0 = False  #82 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #82 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (b,), {}  #82 (line in Coconut source)
                            continue  #82 (line in Coconut source)
                        else:  #82 (line in Coconut source)
                            return _coconut_tail_call_of(nullable)(b)  #82 (line in Coconut source)


            if not _coconut_match_check_1:  #83 (line in Coconut source)
                if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #83 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, Plus):  #83 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Plus and _coconut.len(_coconut_match_temp_26) == 1 else _coconut_match_data_fields(_coconut_match_temp_26, Plus, 'Plus', 1)  #83 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #83 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_27[0]  #83 (line in Coconut source)
                            if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                _coconut_match_check_1 = True  #83 (line in Coconut source)
                if _coconut_match_check_1:  #83 (line in Coconut source)
                    a = _coconut_match_set_name_a  #83 (line in Coconut source)

                    try:  #83 (line in Coconut source)
                        _coconut_tre_check_0 = nullable is _coconut_recursive_func_0  #83 (line in Coconut source)
                    except _coconut.NameError:  #83 (line in Coconut source)
                        _coconut_tre_check_0 = False  #83 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #83 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (a,), {}  #83 (line in Coconut source)
                        continue  #83 (line in Coconut source)
                    else:  #83 (line in Coconut source)
                        return _coconut_tail_call_of(nullable)(a)  #83 (line in Coconut source)




            if _coconut_match_check_1 is False:  #73 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def nullable', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)
            return None  #73 (line in Coconut source)

    _coconut_recursive_func_0 = nullable  #73 (line in Coconut source)



class _coconut_union_RightContext(_coconut.union_base):  #86 (line in Coconut source)
    """
    data RightContext r = NoRightContext | RightContextRExp r | RightContextCode Code
    -- what has to come next
    """  #90 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    if TYPE_CHECKING:  #86 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoRightContext], _coconut.typing.Type[RightContextRExp], _coconut.typing.Type[RightContextCode]], ...]]'  #86 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RightContext]]'  #86 (line in Coconut source)
    else:  #86 (line in Coconut source)
        _coconut_union_variants = ('NoRightContext', 'RightContextRExp', 'RightContextCode')  #86 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RightContext = _coconut.class_named(_coconut_py_str('RightContext'))(_coconut_union_RightContext)  #86 (line in Coconut source)
class NoRightContext(_coconut_union_RightContext, _coconut.collections.namedtuple("NoRightContext", ()), _coconut.union_variant):  #91 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    _coconut_is_data = True  #91 (line in Coconut source)
    __match_args__ = ()  #91 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #91 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #91 (line in Coconut source)
    def __eq__(self, other):  #91 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #91 (line in Coconut source)
    def __hash__(self):  #91 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #91 (line in Coconut source)
    if not TYPE_CHECKING:  #91 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #91 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #91 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #91 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #91 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #91 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #91 (line in Coconut source)

class RightContextRExp(_coconut_union_RightContext, _coconut.NamedTuple("RightContextRExp", [("pattern", 'RExp')]), _coconut.union_variant):  #92 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    _coconut_is_data = True  #92 (line in Coconut source)
    __match_args__ = ('pattern',)  #92 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #92 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #92 (line in Coconut source)
    def __eq__(self, other):  #92 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #92 (line in Coconut source)
    def __hash__(self):  #92 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        pattern: RExp  #92 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #92 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #92 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #92 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #92 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #92 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pattern,) = _coconut.data_field_getters(1)  #92 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pattern',))  #92 (line in Coconut source)
class RightContextCode(_coconut_union_RightContext, _coconut.NamedTuple("RightContextCode", [("name", 'str')]), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ('name',)  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        name: str  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #93 (line in Coconut source)


if TYPE_CHECKING:  #86 (line in Coconut source)
    RightContext: _coconut.typing.TypeAlias = NoRightContext | RightContextRExp | RightContextCode  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    _coconut_union_RightContext.__union_variants__ = (NoRightContext, RightContextRExp, RightContextCode)  #86 (line in Coconut source)
    _coconut_union_RightContext.__union__ = _coconut_union_RightContext  #86 (line in Coconut source)
    RightContext = _coconut_union_RightContext  #86 (line in Coconut source)

class Pattern(_coconut.NamedTuple("Pattern", [("startCodes", '_coconut.typing.Sequence[str]'), ("before", 'Maybe[CharSet]'), ("pattern", 'RExp'), ("after", 'RightContext')])):  #96 (line in Coconut source)
    """
    data RECtx = RECtx {reCtxStartCodes :: [(String, StartCode)], reCtxPreCtx :: Maybe CharSet, reCtxRE :: RExp, reCtxPostCtx :: RightContext RExp, ...}
    -- what a rule matches, and where: with any of some start codes, after one
    --  of some characters, and before something
    """  #106 (line in Coconut source)


    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('startCodes', 'before', 'pattern', 'after')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        startCodes: _coconut.typing.Sequence[str]  #96 (line in Coconut source)
        before: Maybe[CharSet]  #96 (line in Coconut source)
        pattern: RExp  #96 (line in Coconut source)
        after: RightContext  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (startCodes, before, pattern, after,) = _coconut.data_field_getters(4)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('startCodes', 'before', 'pattern', 'after'))  #96 (line in Coconut source)

class Macros(_coconut.NamedTuple("Macros", [("sets", 'T.Mapping[str, CharSet]'), ("patterns", 'T.Mapping[str, RExp]')])):  #109 (line in Coconut source)
    """
    (Map String CharSet, Map String RExp)
    -- what's written $name and @name
    """  #116 (line in Coconut source)


    #: initialParserEnv :: (Map String CharSet, Map String RExp)
    __slots__ = ()  #109 (line in Coconut source)
    _coconut_is_data = True  #109 (line in Coconut source)
    __match_args__ = ('sets', 'patterns')  #109 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #109 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #109 (line in Coconut source)
    def __eq__(self, other):  #109 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #109 (line in Coconut source)
    def __hash__(self):  #109 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #109 (line in Coconut source)
    if not TYPE_CHECKING:  #109 (line in Coconut source)
        sets: T.Mapping[str, CharSet]  #109 (line in Coconut source)
        patterns: T.Mapping[str, RExp]  #109 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #109 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #109 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #109 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #109 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #109 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sets, patterns,) = _coconut.data_field_getters(2)  #109 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #109 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sets', 'patterns'))  #109 (line in Coconut source)

predefined = Macros({  #120 (line in Coconut source)
        "white": charSet(" \t\n\v\f\r"),  #122 (line in Coconut source)
        "printable": charSetRange(" ", "\U0010FFFF"),  #123 (line in Coconut source)
        ".": charSetComplement(charSetSingleton("\n"))}, {})  #124 (line in Coconut source)


# Tokens:


_SPECIAL = frozenset(r".;,$|*+?#~-{}()[]^/%@<>" + '"\\')  #133 (line in Coconut source)

_ESCAPES = {"a": "\a", "b": "\b", "f": "\f", "n": "\n", "r": "\r", "t": "\t", "v": "\v"}  #135 (line in Coconut source)


_comment: Parsec[str] = try_(string("--")).__bind__(lambda _: takeWhileP(nothing, (_coconut_complex_partial(_coconut.operator.ne, {1: "\n"}, 2, ()))))  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)

_space: Parsec[T.Any] = many(choice([takeWhile1P(nothing, ((lambda _coconut_obj: _coconut_obj.isspace()) if TYPE_CHECKING else _coconut.operator.methodcaller("isspace"))), _comment]))  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def _token(p: Parsec[_coconut_typevar_A_0]) -> Parsec[_coconut_typevar_A_0]:  #143 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: _space.__fmap__(const(x)))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token)  #143 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _symbol(c: str) -> Parsec[str]:  #146 (line in Coconut source)
    return _coconut_tail_call_of(_token)(single(c))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbol)  #146 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _digits(base: int, allowed: str) -> Parsec[str]:  #149 (line in Coconut source)
    return _coconut_tail_call_of(takeWhile1P(Just("digits"), (_coconut_complex_partial(_coconut_in, {1: allowed}, 2, ()))).__fmap__)(lambda s: chr(int(s, base)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_digits)  #149 (line in Coconut source)


_escape: Parsec[str] = single("\\").__bind__(lambda _: choice([  #153 (line in Coconut source)
    _digits(10, "0123456789"),  #154 (line in Coconut source)
    try_(single("x").__bind__(lambda _: _digits(16, "0123456789abcdefABCDEF"))),  #155 (line in Coconut source)
    try_(single("o").__bind__(lambda _: _digits(8, "01234567"))),  #156 (line in Coconut source)
    satisfy(((lambda _coconut_obj: _coconut_obj.isprintable()) if TYPE_CHECKING else _coconut.operator.methodcaller("isprintable"))).__fmap__(lambda c: _ESCAPES[c] if c in _ESCAPES else c)]))  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)

_char: Parsec[str] = _token(choice([  #160 (line in Coconut source)
    _escape,  #161 (line in Coconut source)
    satisfy(lambda c: c not in _SPECIAL and c.isprintable() and not c.isspace())]))  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


def _is_id(c: str) -> bool:  #166 (line in Coconut source)
    return c.isalnum() or c in "_'"  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_id)  #166 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _name(sign: str) -> Parsec[str]:  #169 (line in Coconut source)
    return _coconut_tail_call_of(single(sign).__bind__)(lambda _: choice([  #169 (line in Coconut source)
        between(single("{"), single("}"), takeWhile1P(Just("a name"), _is_id)),  #170 (line in Coconut source)
        satisfy(((lambda _coconut_obj: _coconut_obj.isalpha()) if TYPE_CHECKING else _coconut.operator.methodcaller("isalpha"))).__bind__(lambda c: takeWhileP(nothing, _is_id).__fmap__((_coconut_left_section(_coconut.operator.add, c))))]))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #169 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _macro(sign: str) -> Parsec[str]:  #175 (line in Coconut source)
    """The name of a macro that's used, rather than the beginning of the next definition."""  #176 (line in Coconut source)
    return _coconut_tail_call_of(try_)(_token(_name(sign)).__bind__(  #177 (line in Coconut source)
        lambda name: notFollowedBy(single("=")).__fmap__(const(name))))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_macro)  #175 (line in Coconut source)


_number: Parsec[int] = _token(takeWhile1P(Just("a number"), ((lambda _coconut_obj: _coconut_obj.isdigit()) if TYPE_CHECKING else _coconut.operator.methodcaller("isdigit")))).__fmap__(int)  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)


# Sets:


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #188 (line in Coconut source)

@_coconut_tco  #188 (line in Coconut source)
def _found(kind: str, known: T.Mapping[str, _coconut_typevar_A_1], name: str) -> Parsec[_coconut_typevar_A_1]:  #188 (line in Coconut source)
    if name in known:  #189 (line in Coconut source)
        return _coconut_tail_call_of(pure)(known[name])  #189 (line in Coconut source)
    return T.cast(T.Any, Parsec).__fail__(f"unknown {kind} macro: {name}")  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #188 (line in Coconut source)


@do  #194 (line in Coconut source)
@_coconut_lazy_annotated  #195 (line in Coconut source)
async def _set(macros: Macros) -> Parsec[CharSet]:  #195 (line in Coconut source)
    first = await _set0(macros)  #196 (line in Coconut source)
    without = await many(_symbol("#").__bind__(lambda _: _set0(macros)))  #197 (line in Coconut source)
    return pure(reduce(charSetMinus, without, first))  #198 (line in Coconut source)



@_coconut_tco  #201 (line in Coconut source)
def _set0(macros: Macros) -> Parsec[CharSet]:  #201 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #201 (line in Coconut source)
        _range(),  #202 (line in Coconut source)
        _symbol(".").__fmap__(const(macros.sets["."])),  #203 (line in Coconut source)
        _macro("$").__bind__(_coconut_partial(_found, "set", macros.sets)),  #204 (line in Coconut source)
        _symbol("[").__bind__(lambda _: _inside_brackets(macros)),  #205 (line in Coconut source)
        _symbol("~").__bind__(lambda _: _set0(macros)).__fmap__(_coconut_partial(_all_but, macros))])  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set0)  #201 (line in Coconut source)


@do  #210 (line in Coconut source)
@_coconut_lazy_annotated  #211 (line in Coconut source)
async def _inside_brackets(macros: Macros) -> Parsec[CharSet]:  #211 (line in Coconut source)
    negated = await optional(_symbol("^"))  #212 (line in Coconut source)
    sets = await many(_set(macros))  #213 (line in Coconut source)
    await _symbol("]")  #214 (line in Coconut source)
    found = setUnions(sets)  #215 (line in Coconut source)
    return pure(found if negated == nothing else _all_but(macros, found))  #216 (line in Coconut source)



@_coconut_tco  #219 (line in Coconut source)
def _all_but(macros: Macros, chars: CharSet) -> CharSet:  #219 (line in Coconut source)
    """What isn't in a set, which never has the end of a line."""  #220 (line in Coconut source)
    return _coconut_tail_call_of((charSetMinus))(macros.sets["."], chars)  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_but)  #219 (line in Coconut source)


@do  #224 (line in Coconut source)
@_coconut_lazy_annotated  #225 (line in Coconut source)
async def _range() -> Parsec[CharSet]:  #225 (line in Coconut source)
    first = await _char  #226 (line in Coconut source)
    last = await option(first, _symbol("-").__bind__(lambda _: _char))  #227 (line in Coconut source)
    return pure(charSetRange(first, last))  #228 (line in Coconut source)


# Patterns:



def _seq(parts: _coconut.typing.Sequence[RExp]) -> RExp:  #234 (line in Coconut source)
    return reduce(Seq, parts) if parts else Eps()  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seq)  #234 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _rexp(macros: Macros) -> Parsec[RExp]:  #237 (line in Coconut source)
    return _coconut_tail_call_of(sepBy1(some(_term(macros)).__fmap__(_seq), _symbol("|")).__fmap__)(  #238 (line in Coconut source)
        lambda ps: reduce(Alt, ps))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rexp)  #237 (line in Coconut source)


@do  #243 (line in Coconut source)
@_coconut_lazy_annotated  #244 (line in Coconut source)
async def _term(macros: Macros) -> Parsec[RExp]:  #244 (line in Coconut source)
    inside = await _rexp0(macros)  #245 (line in Coconut source)
    repeat = await option(ident, _repeat)  #246 (line in Coconut source)
    return pure(repeat(inside))  #247 (line in Coconut source)



_repeat: Parsec[_coconut.typing.Callable[[RExp], RExp]] = choice([  #250 (line in Coconut source)
    _symbol("*").__fmap__(const(Star)),  #251 (line in Coconut source)
    _symbol("+").__fmap__(const(Plus)),  #252 (line in Coconut source)
    _symbol("?").__fmap__(const(Ques)),  #253 (line in Coconut source)
    _symbol("{").__bind__(lambda _: _times())])  #254 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)


@do  #258 (line in Coconut source)
@_coconut_lazy_annotated  #259 (line in Coconut source)
async def _times() -> Parsec[_coconut.typing.Callable[[RExp], RExp]]:  #259 (line in Coconut source)
    least = await _number  #260 (line in Coconut source)
    more = await optional(_symbol(",").__bind__(lambda _: optional(_number)))  #261 (line in Coconut source)
    await _symbol("}")  #262 (line in Coconut source)
    return pure(_coconut_partial(_repeated, least, more))  #263 (line in Coconut source)



if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def _repeated(least: int, more: Maybe[Maybe[int]], p: RExp) -> RExp:  #266 (line in Coconut source)
        """
    repeat_rng :: Int -> Maybe (Maybe Int) -> (RExp -> RExp)
    """  #266 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #266 (line in Coconut source)
            if _coconut.isinstance(more, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #266 (line in Coconut source)
                pass  #266 (line in Coconut source)
            elif _coconut.isinstance(more, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #266 (line in Coconut source)
                _coconut.match_unhandled(more)  #266 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(more))[0]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #266 (line in Coconut source)
                    pass  #266 (line in Coconut source)
                else:  #266 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #266 (line in Coconut source)
            else:  #266 (line in Coconut source)
                _coconut.match_must_be_total(more)  #266 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #271 (line in Coconut source)
        if _coconut.is_instance(more, _coconut_case_instance_0):  #271 (line in Coconut source)
            return _seq([p,] * least)  #271 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #272 (line in Coconut source)
        if _coconut.isinstance(more, Just) and _coconut.bool():  #272 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(more))[0]  #272 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_1)  #272 (line in Coconut source)
            return _seq([*([p,] * least), Star(p)])  #272 (line in Coconut source)
        if _coconut.isinstance(more, Just) and _coconut.bool():  #273 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(more))[0]  #273 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #273 (line in Coconut source)
            most = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #273 (line in Coconut source)
            return _seq([  #273 (line in Coconut source)
                *([p,] * least), *(()  #274 (line in Coconut source)
                    if most <= least  #277 (line in Coconut source)
                    else (  #278 (line in Coconut source)
                        reduce(  #279 (line in Coconut source)
                            lambda rest, _: Ques(Seq(p, rest)), range(most - least - 1), Ques(p)),))])  #280 (line in Coconut source)


        raise _coconut.NotImplementedError  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('2 least, more, p', {"least": 'int', "more": 'Maybe[Maybe[int]]', "p": 'RExp', "return": 'RExp'})  #266 (line in Coconut source)
    def _repeated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)
        """
    repeat_rng :: Int -> Maybe (Maybe Int) -> (RExp -> RExp)
    """  #266 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #266 (line in Coconut source)
        if not TYPE_CHECKING:  #266 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_sentinel  #266 (line in Coconut source)
        if not _coconut_match_check_2:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("least" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_match_args[0]  #271 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #271 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #271 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_29, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                    _coconut_match_set_name_p = _coconut_match_temp_30  #271 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_2 = True  #271 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #271 (line in Coconut source)
                        _coconut_match_check_2 = None  #271 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_29, Nothing, 'Nothing', 0, ())  #271 (line in Coconut source)
            if _coconut_match_check_2:  #271 (line in Coconut source)
                least = _coconut_match_set_name_least  #271 (line in Coconut source)
                p = _coconut_match_set_name_p  #271 (line in Coconut source)

                return _coconut_tail_call_of(_seq)([p,] * least)  #271 (line in Coconut source)

        if not _coconut_match_check_2:  #272 (line in Coconut source)
            if not TYPE_CHECKING:  #272 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if 2 <= _coconut_match_args_len <= 3 else False  #272 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #272 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("least" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #272 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  #272 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #272 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_32, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #272 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_32, Just, 'Just', 1)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_33  #272 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #272 (line in Coconut source)
                            _coconut_match_temp_34 = _coconut_match_temp_28[0]  #272 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_34, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #272 (line in Coconut source)
                                _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                                if _coconut_match_temp_35 is not None:  #272 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #272 (line in Coconut source)
                                        _coconut_match_check_2 = True  #272 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #272 (line in Coconut source)
                                    _coconut_match_check_2 = None  #272 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_34, Nothing, 'Nothing', 0, ())  #272 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #272 (line in Coconut source)
                            _coconut_match_check_2 = None  #272 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_32, Just, 'Just', 1, ())  #272 (line in Coconut source)
                if _coconut_match_check_2:  #272 (line in Coconut source)
                    least = _coconut_match_set_name_least  #272 (line in Coconut source)
                    p = _coconut_match_set_name_p  #272 (line in Coconut source)

                    return _coconut_tail_call_of(_seq)([*([p,] * least), Star(p)])  #272 (line in Coconut source)

        if not _coconut_match_check_2:  #273 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #273 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #273 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("least" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("p" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                    _coconut_match_set_name_least = _coconut_match_args[0]  #273 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #273 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("p")  #273 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_36, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #273 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_28 is not _coconut_match_temp_36 else _coconut_match_temp_36  # type: _coconut_matched_fields  #273 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_37  #273 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #273 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut_match_temp_38[0]  #273 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_39, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #273 (line in Coconut source)
                                _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Just, 'Just', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                                if _coconut_match_temp_40 is not None:  #273 (line in Coconut source)
                                    _coconut_match_set_name_most = _coconut_match_temp_40[0]  #273 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #273 (line in Coconut source)
                                        _coconut_match_check_2 = True  #273 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #273 (line in Coconut source)
                                    _coconut_match_check_2 = None  #273 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_39, Just, 'Just', 1, ())  #273 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #273 (line in Coconut source)
                            _coconut_match_check_2 = None  #273 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_36, Just, 'Just', 1, ())  #273 (line in Coconut source)
                if _coconut_match_check_2:  #273 (line in Coconut source)
                    least = _coconut_match_set_name_least  #273 (line in Coconut source)
                    most = _coconut_match_set_name_most  #273 (line in Coconut source)
                    p = _coconut_match_set_name_p  #273 (line in Coconut source)

                    return _coconut_tail_call_of(_seq)([*([p,  #273 (line in Coconut source)
                        ] * least), *(()  #274 (line in Coconut source)
                            if most <= least  #277 (line in Coconut source)
                            else (  #278 (line in Coconut source)
                                reduce(  #279 (line in Coconut source)
                                    lambda rest, _: Ques(Seq(p, rest)), range(most - least - 1), Ques(p)),))])  #280 (line in Coconut source)



        if not _coconut_match_check_2:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _repeated', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #266 (line in Coconut source)




@_coconut_tco  #287 (line in Coconut source)
def _rexp0(macros: Macros) -> Parsec[RExp]:  #287 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #287 (line in Coconut source)
        _symbol("(").__bind__(lambda _: option(Eps(), _rexp(macros))).__bind__(  #288 (line in Coconut source)
            lambda p: _symbol(")").__fmap__(const(p))),  #289 (line in Coconut source)
        _token(between(single('"'), single('"'), takeWhileP(nothing, (_coconut_complex_partial(_coconut.operator.ne, {1: '"'}, 2, ()))))).__fmap__(_coconut_base_compose(_coconut_builtin_partial(  #291 (line in Coconut source)
            map, _coconut_base_compose(charSetSingleton, (Ch, 0, False))), (list, 0, False), (_seq, 0, False))),  #292 (line in Coconut source)
        _macro("@").__bind__(_coconut_partial(_found, "regex", macros.patterns)),  #294 (line in Coconut source)
        _set(macros).__fmap__(Ch)])  #295 (line in Coconut source)


# Rules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rexp0)  #287 (line in Coconut source)


_start_codes: Parsec[_coconut.typing.Sequence[str]] = between(  #302 (line in Coconut source)
    _symbol("<"),  #303 (line in Coconut source)
    _symbol(">"),  #304 (line in Coconut source)
    sepBy1(_token(takeWhile1P(Just("a start code"), _is_id)), _symbol(",")))  #305 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _before(macros: Macros) -> Parsec[CharSet]:  #309 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #309 (line in Coconut source)
        _symbol("^").__fmap__(const(charSetSingleton("\n"))),  #310 (line in Coconut source)
        _set(macros).__bind__(lambda s: _symbol("^").__fmap__(const(s)))])  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_before)  #309 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def _after(macros: Macros) -> Parsec[RightContext]:  #315 (line in Coconut source)
    return _coconut_tail_call_of(choice)([  #315 (line in Coconut source)
        _symbol("$").__fmap__(const(RightContextRExp(Ch(charSetSingleton("\n"))))),  #316 (line in Coconut source)
        _symbol("/").__bind__(lambda _: choice([  #317 (line in Coconut source)
            between(_symbol("{"), _symbol("}"), _token(takeWhile1P(Just("a name"), _is_id))).__fmap__(  #318 (line in Coconut source)
                RightContextCode),  #319 (line in Coconut source)
            _rexp(macros).__fmap__(RightContextRExp)])),  #321 (line in Coconut source)
        pure(NoRightContext())])  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #315 (line in Coconut source)


@do  #327 (line in Coconut source)
@_coconut_lazy_annotated  #328 (line in Coconut source)
async def _rule(macros: Macros) -> Parsec[Pattern]:  #328 (line in Coconut source)
    codes = await option([], _start_codes)  #329 (line in Coconut source)
    before = await optional(try_(_before(macros)))  #330 (line in Coconut source)
    pattern = await _rexp(macros)  #331 (line in Coconut source)
    after = await _after(macros)  #332 (line in Coconut source)
    return pure(Pattern(codes, before, pattern, after))  #333 (line in Coconut source)



@do  #336 (line in Coconut source)
@_coconut_lazy_annotated  #337 (line in Coconut source)
async def _definitions(macros: Macros) -> Parsec[Macros]:  #337 (line in Coconut source)
    """One macro after another, each of which can use those before it."""  #338 (line in Coconut source)
    found = await optional(choice([  #339 (line in Coconut source)
        _defined("$").__bind__(lambda name: _set(macros).__fmap__(  #340 (line in Coconut source)
            lambda s: macros._replace(sets={**macros.sets, name: s}))),  #341 (line in Coconut source)
        _defined("@").__bind__(lambda name: _rexp(macros).__fmap__(  #343 (line in Coconut source)
            lambda p: macros._replace(patterns={**macros.patterns, name: p})))]))  #344 (line in Coconut source)
    return pure(macros) if found == nothing else _definitions(T.cast(T.Any, found).x)  #347 (line in Coconut source)



@_coconut_tco  #350 (line in Coconut source)
def _defined(sign: str) -> Parsec[str]:  #350 (line in Coconut source)
    return _coconut_tail_call_of(_token(_name(sign)).__bind__)(lambda name: _symbol("=").__fmap__(const(name)))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_defined)  #350 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #354 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def _read(p: Parsec[_coconut_typevar_A_2], what: str, text: str) -> _coconut_typevar_A_2:  #354 (line in Coconut source)
    _coconut_where_whole_0 = _space.__bind__(lambda _: p).__bind__(lambda x: eof.__fmap__(const(x)))  #359 (line in Coconut source)


    _coconut_case_match_to_0 = runParser(_coconut_where_whole_0, what, text)  #355 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #356 (line in Coconut source)
    if TYPE_CHECKING:  #356 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #356 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #356 (line in Coconut source)
        x = _coconut.unmatched  #356 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #356 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #356 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #356 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_41[0]  #356 (line in Coconut source)
            _coconut_case_match_check_0 = True  #356 (line in Coconut source)
    if _coconut_case_match_check_0:  #356 (line in Coconut source)
        x = _coconut_match_set_name_x  #356 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #356 (line in Coconut source)
        return x  #356 (line in Coconut source)
    if TYPE_CHECKING:  #357 (line in Coconut source)
        found = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #357 (line in Coconut source)
        assert not _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right)  #357 (line in Coconut source)
    found = _coconut_case_match_to_0  #357 (line in Coconut source)
    return _coconut_tail_call_of(error)(errorBundlePretty(found.x))  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #354 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def readMacros(text: str) -> Macros:  #362 (line in Coconut source)
    """
    -- $name = a set, and @name = a pattern
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(_read)(_definitions(predefined), "macros", text)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readMacros)  #362 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def readPattern(macros: Macros, text: str) -> Pattern:  #369 (line in Coconut source)
    """
    -- <codes> set ^ pattern / what's next
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(_read)(_rule(macros), text, text)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readPattern)  #369 (line in Coconut source)


__all__ = [  #376 (line in Coconut source)
    "Alt",  #377 (line in Coconut source)
    "Ch",  #378 (line in Coconut source)
    "Macros",  #379 (line in Coconut source)
    "nullable",  #380 (line in Coconut source)
    "Pattern",  #381 (line in Coconut source)
    "Plus",  #382 (line in Coconut source)
    "predefined",  #383 (line in Coconut source)
    "Ques",  #384 (line in Coconut source)
    "readMacros",  #385 (line in Coconut source)
    "readPattern",  #386 (line in Coconut source)
    "RExp",  #387 (line in Coconut source)
    "RightContext",  #388 (line in Coconut source)
    "RightContextCode",  #389 (line in Coconut source)
    "RightContextRExp",  #390 (line in Coconut source)
    "Seq",  #391 (line in Coconut source)
    "shown",  #392 (line in Coconut source)
    "Star"]  #393 (line in Coconut source)
