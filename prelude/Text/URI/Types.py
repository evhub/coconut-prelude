#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdc15e449

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Text/URI/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.URI.Types: URIs and their parts, each of which is text of its own type that's
known to be allowed there, and remembers how it was spelled.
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.show import showParen  #11 (line in Coconut source)
from prelude.base.show import showsPrec  #11 (line in Coconut source)
from prelude.base.show import ShowS  #11 (line in Coconut source)
from prelude.base.show import showString  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.Control.Monad.Catch import throwM  #13 (line in Coconut source)
from prelude.Data.Either import fromLeft  #14 (line in Coconut source)
from prelude.Data.Maybe import isJust  #15 (line in Coconut source)
from prelude.Text.Megaparsec.Error import ParseErrorBundle  #16 (line in Coconut source)
from prelude.Text.URI.Escaping import DELIMITERS  #17 (line in Coconut source)
from prelude.Text.URI.Escaping import lowerCase  #17 (line in Coconut source)
from prelude.Text.URI.Escaping import normalizeSpelling  #17 (line in Coconut source)
from prelude.Text.URI.Escaping import percentEncode  #17 (line in Coconut source)
from prelude.Text.URI.Escaping import PIECE  #17 (line in Coconut source)
from prelude.Text.URI.Escaping import QUERY_DELIMITERS  #17 (line in Coconut source)
from prelude.Text.URI.Escaping import UNRESERVED  #17 (line in Coconut source)


# Text that's allowed somewhere:


@deriving(Ord)  #26 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RTextLabel'))  #27 (line in Coconut source)
class _coconut_union_RTextLabel(_coconut.union_base):  #27 (line in Coconut source)
    """
    What part of a URI some text is. These are also the types of each part's text:
    an RText[Host] is a host.
    """  #31 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    if TYPE_CHECKING:  #27 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Scheme], _coconut.typing.Type[Host], _coconut.typing.Type[Username], _coconut.typing.Type[Password], _coconut.typing.Type[PathPiece], _coconut.typing.Type[QueryKey], _coconut.typing.Type[QueryValue], _coconut.typing.Type[Fragment]], ...]]'  #27 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RTextLabel]]'  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        _coconut_union_variants = ('Scheme', 'Host', 'Username', 'Password', 'PathPiece', 'QueryKey', 'QueryValue', 'Fragment')  #27 (line in Coconut source)
class Scheme(_coconut_union_RTextLabel, _coconut.collections.namedtuple("Scheme", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class Host(_coconut_union_RTextLabel, _coconut.collections.namedtuple("Host", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class Username(_coconut_union_RTextLabel, _coconut.collections.namedtuple("Username", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class Password(_coconut_union_RTextLabel, _coconut.collections.namedtuple("Password", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)

class PathPiece(_coconut_union_RTextLabel, _coconut.collections.namedtuple("PathPiece", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

class QueryKey(_coconut_union_RTextLabel, _coconut.collections.namedtuple("QueryKey", ()), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ()  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)

class QueryValue(_coconut_union_RTextLabel, _coconut.collections.namedtuple("QueryValue", ()), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ()  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)

class Fragment(_coconut_union_RTextLabel, _coconut.collections.namedtuple("Fragment", ()), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ()  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)



if TYPE_CHECKING:  #27 (line in Coconut source)
    RTextLabel: _coconut.typing.TypeAlias = Scheme | Host | Username | Password | PathPiece | QueryKey | QueryValue | Fragment  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _coconut_union_RTextLabel.__union_variants__ = (Scheme, Host, Username, Password, PathPiece, QueryKey, QueryValue, Fragment)  #27 (line in Coconut source)
    _coconut_union_RTextLabel.__union__ = _coconut_union_RTextLabel  #27 (line in Coconut source)
    RTextLabel = _coconut_union_RTextLabel  #27 (line in Coconut source)

class _Rules(_coconut.NamedTuple("_Rules", [("allows", '_coconut.typing.Callable[[str], bool]'), ("literal", 'T.FrozenSet[int]'), ("lower", 'bool'), ("space_as_plus", 'bool')])):  #42 (line in Coconut source)
    """
    What text is allowed in some part, which of its bytes don't need percent signs, and
    whether its case doesn't matter, and its spaces can be plus signs.
    """  #51 (line in Coconut source)


    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('allows', 'literal', 'lower', 'space_as_plus')  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        allows: _coconut.typing.Callable[[str], bool]  #42 (line in Coconut source)
        literal: T.FrozenSet[int]  #42 (line in Coconut source)
        lower: bool  #42 (line in Coconut source)
        space_as_plus: bool  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (allows, literal, lower, space_as_plus,) = _coconut.data_field_getters(4)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    def __new__(cls,  #42 (line in Coconut source)
        allows: _coconut.typing.Callable[[str], bool],  #43 (line in Coconut source)
        literal: T.FrozenSet[int],  #44 (line in Coconut source)
        lower: bool=False,  #45 (line in Coconut source)
        space_as_plus: bool=False):  #46 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (allows, literal, lower, space_as_plus))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1]}  #42 (line in Coconut source)
        _field_defaults = {"lower": __new__.__defaults__[0], "space_as_plus": __new__.__defaults__[1]}  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('allows', 'literal', 'lower', 'space_as_plus'))  #42 (line in Coconut source)

_SCHEME = _re.compile("[A-Za-z][A-Za-z0-9+.-]*")  #54 (line in Coconut source)
_HOST = _re.compile("(?:[^\x00-\x7f]|[A-Za-z0-9._~!$&'()*+,;=-])*")  #55 (line in Coconut source)
_IP_LITERAL = _re.compile(  #56 (line in Coconut source)
    r"\[(?:([0-9A-Fa-f:.]+)|[vV][0-9A-Fa-f]+\.[A-Za-z0-9._~!$&'()*+,;=:-]+)\]")  #57 (line in Coconut source)
_GROUP = _re.compile("[0-9A-Fa-f]{1,4}")  #59 (line in Coconut source)
_OCTET = _re.compile("0|[1-9][0-9]{0,2}")  #60 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def isHostName(host: str) -> bool:  #63 (line in Coconut source)
    """Whether a URI can have this host: a name, or an address in brackets."""  #64 (line in Coconut source)
    _coconut_case_match_to_0 = _IP_LITERAL.fullmatch(host)  #65 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #66 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #66 (line in Coconut source)
        _coconut_case_match_check_0 = True  #66 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
        return _HOST.fullmatch(host) is not None  #66 (line in Coconut source)
    if TYPE_CHECKING:  #67 (line in Coconut source)
        found = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #67 (line in Coconut source)
        assert _coconut_case_match_to_0 is not None  #67 (line in Coconut source)
    found = _coconut_case_match_to_0  #67 (line in Coconut source)
    if found[1] is None:  #67 (line in Coconut source)
        return True  #67 (line in Coconut source)
    return _coconut_tail_call_of(isIPv6)(found[1])  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isHostName)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def isIPv6(address: str) -> bool:  #70 (line in Coconut source)
    """Whether this is an IPv6 address, as RFC 3986 has them."""  #71 (line in Coconut source)
    start, colons, end = address.partition("::")  #72 (line in Coconut source)
    before, after = _sizes(start), _sizes(end)  #73 (line in Coconut source)
    if not (before is not None):  #75 (line in Coconut source)
        return False  #75 (line in Coconut source)
    if not (after is not None):  #76 (line in Coconut source)
        return False  #76 (line in Coconut source)
    return _coconut_tail_call_of(_is_whole)(before, after if colons else None)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIPv6)  #70 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _is_whole(before: _coconut.typing.Sequence[int], after: _coconut.typing.Optional[_coconut.typing.Sequence[int]]) -> bool:  #81 (line in Coconut source)
        """Whether groups make an address, if what's after :: is known."""  #81 (line in Coconut source)

        if after is None:  #84 (line in Coconut source)
            return sum(before) == 8 and _only_last(before)  #84 (line in Coconut source)
        return (  #85 (line in Coconut source)
            sum(before) + sum(after) <= 7  #86 (line in Coconut source)
            and all((size == 1 for size in before))  #87 (line in Coconut source)
            and _only_last(after))  #88 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 before, after', {"before": '_coconut.typing.Sequence[int]', "after": '_coconut.typing.Optional[_coconut.typing.Sequence[int]]', "return": 'bool'})  #81 (line in Coconut source)
    def _is_whole(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
        """Whether groups make an address, if what's after :: is known."""  #81 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("before" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                if _coconut_match_args[1] is None:  #84 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_args[0]  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_0 = True  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)
                before = _coconut_match_set_name_before  #84 (line in Coconut source)

                if TYPE_CHECKING:  #84 (line in Coconut source)
                    return sum(before) == 8 and _only_last(before)  #84 (line in Coconut source)
                else:  #84 (line in Coconut source)
                    _coconut_tail_operand_0 = sum(before) == 8  #84 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #84 (line in Coconut source)
                        return _coconut_tail_operand_0  #84 (line in Coconut source)
                    return _coconut_tail_call_of(_only_last)(before)  #84 (line in Coconut source)


        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("before" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("after" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("before")  #85 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("after")  #85 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_match_temp_0  #85 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_1  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                before = _coconut_match_set_name_before  #85 (line in Coconut source)
                after = _coconut_match_set_name_after  #85 (line in Coconut source)

                if TYPE_CHECKING:  #85 (line in Coconut source)
                    return (sum(before) + sum(after) <= 7  #86 (line in Coconut source)
                        and all((size == 1 for size in before))  #87 (line in Coconut source)
                        and _only_last(after))  #88 (line in Coconut source)
                else:  #86 (line in Coconut source)
                    _coconut_tail_operand_0 = sum(before) + sum(after) <= 7  #86 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #87 (line in Coconut source)
                        return _coconut_tail_operand_0  #87 (line in Coconut source)
                    _coconut_tail_operand_0 = all((size == 1 for size in before))  #87 (line in Coconut source)
                    if not _coconut_tail_operand_0:  #88 (line in Coconut source)
                        return _coconut_tail_operand_0  #88 (line in Coconut source)
                    return _coconut_tail_call_of(_only_last)(after)  #88 (line in Coconut source)




        if _coconut_match_check_0 is False:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_whole', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)




def _only_last(sizes: _coconut.typing.Sequence[int]) -> bool:  #92 (line in Coconut source)
    # (only the end of an address can be written as an IPv4 address)
    return all((size == 1 for size in sizes[:-1]))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only_last)  #92 (line in Coconut source)


def _sizes(groups: str) -> _coconut.typing.Optional[_coconut.typing.Sequence[int]]:  #97 (line in Coconut source)
    """How many groups of 16 bits each part between colons has, if they're all right."""  #98 (line in Coconut source)
    sizes = [_size(group) for group in groups.split(":")] if groups else []  #99 (line in Coconut source)
    return sizes if all(sizes) else None  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sizes)  #97 (line in Coconut source)


def _size(group: str) -> int:  #103 (line in Coconut source)
    if _GROUP.fullmatch(group):  #104 (line in Coconut source)
        return 1  #105 (line in Coconut source)
    octets = group.split(".")  #106 (line in Coconut source)
    ipv4 = len(octets) == 4 and all(  #107 (line in Coconut source)
        (_OCTET.fullmatch(octet) is not None and int(octet) <= 255 for octet in octets))  #108 (line in Coconut source)
    return 2 if ipv4 else 0  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size)  #103 (line in Coconut source)


_anything: _coconut.typing.Callable[[str], bool] = const(True)  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)

_RULES: T.Mapping[RTextLabel, _Rules] = _coconut_frozendict({Scheme(): _Rules(  #115 (line in Coconut source)
        lambda text: _SCHEME.fullmatch(text) is not None,  #117 (line in Coconut source)
        UNRESERVED | set(b"+"),  #118 (line in Coconut source)
        lower=True),  #119 (line in Coconut source)
    Host(): _Rules(  #121 (line in Coconut source)
        isHostName,  #122 (line in Coconut source)
        UNRESERVED | DELIMITERS | set(b":[]"),  #123 (line in Coconut source)
        lower=True),  #124 (line in Coconut source)
    Username(): _Rules(_anything, UNRESERVED | DELIMITERS),  #126 (line in Coconut source)
    Password(): _Rules(  #127 (line in Coconut source)
        _anything, UNRESERVED | DELIMITERS | set(b":")),  #128 (line in Coconut source)
    PathPiece(): _Rules(_anything, PIECE),  #130 (line in Coconut source)
    QueryKey(): _Rules(  #131 (line in Coconut source)
        _anything, PIECE | QUERY_DELIMITERS | set(b"/?"), space_as_plus=True),  #132 (line in Coconut source)
    QueryValue(): _Rules(  #134 (line in Coconut source)
        _anything, PIECE | QUERY_DELIMITERS | set(b"/?"), space_as_plus=True),  #135 (line in Coconut source)
    Fragment(): _Rules(_anything, PIECE | DELIMITERS | set(b"/?"))})  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)


_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #142 (line in Coconut source)
if TYPE_CHECKING:  #142 (line in Coconut source)
    class _coconut_data_fields_RText(_coconut.typing.Tuple['str', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_L_0]):  #142 (line in Coconut source)
        __match_args__ = ('text', 'spelling')  #142 (line in Coconut source)
        def __new__(cls, text: 'str', spelling: 'str') -> 'RText[_coconut.typing.Any]':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def text(self) -> 'str':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
        @_coconut.property  #142 (line in Coconut source)
        def spelling(self) -> 'str':  #142 (line in Coconut source)
            raise _coconut.NotImplementedError()  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    class _coconut_data_fields_RText(_coconut.NamedTuple("RText", [("text", 'str'), ("spelling", 'str')]), _coconut.typing.Generic[_coconut_typevar_L_0]):  #142 (line in Coconut source)
        __slots__ = ()  #142 (line in Coconut source)
@deriving(Ord)  #141 (line in Coconut source)
class RText(_coconut_data_fields_RText[_coconut_typevar_L_0], _coconut.typing.Generic[_coconut_typevar_L_0]):  #142 (line in Coconut source)
    """
    Text that's allowed in the part of a URI that L says. mkHost and the other functions
    make it. Two of these are only the same if they're also spelled the same, since
    servers can tell a%3Bb from a;b.
    """  #147 (line in Coconut source)

    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('text', 'spelling')  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        text: str  #142 (line in Coconut source)
        spelling: str  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text, spelling,) = _coconut.data_field_getters(2)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)

    @_coconut_tco  #149 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #149 (line in Coconut source)
        if self.text == self.spelling:  #151 (line in Coconut source)
            return _coconut_tail_call_of(showsPrec)(d, self.text)  #150 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, (  #152 (line in Coconut source)
                _coconut_base_compose(showsPrec(11, self.spelling),  #155 (line in Coconut source)
                (showString(" spelled "), 0, False),  #154 (line in Coconut source)
                (showsPrec(11, self.text), 0, False))))  #153 (line in Coconut source)


    @staticmethod  #159 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def __arbitrary__(label: T.Any=PathPiece) -> T.Any:  #160 (line in Coconut source)
        from prelude.Text.URI.Arbitrary import arbitraryRText  #161 (line in Coconut source)
        return _coconut_tail_call_of(arbitraryRText)(label())  #162 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text', 'spelling'))  #162 (line in Coconut source)

def unRText(x: RText[T.Any]) -> str:  #165 (line in Coconut source)
    """
    unRText :: RText l -> Text
    -- the text itself, without any percent signs that aren't a part of it
    """  #169 (line in Coconut source)
    return x.text  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unRText)  #165 (line in Coconut source)


def rtextSpelling(x: RText[T.Any]) -> str:  #173 (line in Coconut source)
    """
    rtextSpelling :: RText l -> Text
    -- how a URI has it
    """  #177 (line in Coconut source)
    return x.spelling  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rtextSpelling)  #173 (line in Coconut source)


class RTextException(ValueError):  #181 (line in Coconut source)
    """Text isn't allowed in some part of a URI."""  #182 (line in Coconut source)

    def __init__(self, label: RTextLabel, text: str):  #184 (line in Coconut source)
        super().__init__(label, text)  #185 (line in Coconut source)


    def __str__(self) -> str:  #187 (line in Coconut source)
        return f'The value "{self.args[1]}" could not be lifted into a {_name(self.args[0])}'  #188 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #190 (line in Coconut source)
        return (_coconut.isinstance)(other, RTextException) and self.args == other.args  #191 (line in Coconut source)


    def __hash__(self) -> int:  #193 (line in Coconut source)
        return hash(self.args)  #193 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #193 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #193 (line in Coconut source)

def _name(label: RTextLabel) -> str:  #196 (line in Coconut source)
    return type(label).__name__  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name)  #196 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _well_formed(text: str) -> str:  #199 (line in Coconut source)
    # (halves of characters can't be written in UTF-8)
    return _coconut_tail_call_of(text.encode("utf-16", "surrogatepass").decode)("utf-16", "replace")  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_well_formed)  #199 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def refined(label: RTextLabel, text: str) -> Either[RTextException, RText[T.Any]]:  #204 (line in Coconut source)
    """Text as the part of a URI that label says, if it's allowed there."""  #205 (line in Coconut source)
    rules = _RULES[label]  #206 (line in Coconut source)
    if not rules.allows(text):  #207 (line in Coconut source)
        return _coconut_tail_call_of(Left)(RTextException(label, text))  #208 (line in Coconut source)
    known = _well_formed(text)  #209 (line in Coconut source)
    lowered = lowerCase(known) if rules.lower else known  #210 (line in Coconut source)
    return _coconut_tail_call_of(Right)(  #211 (line in Coconut source)
        RText(lowered, percentEncode(rules.literal, rules.space_as_plus, lowered)))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refined)  #204 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def parsedRText(  #216 (line in Coconut source)
    label: RTextLabel,  #217 (line in Coconut source)
    decoded: _coconut.typing.Optional[int],  #218 (line in Coconut source)
    spelling: _coconut.typing.Optional[bytes],  #219 (line in Coconut source)
    text: str  #220 (line in Coconut source)
    ) -> Maybe[RText[T.Any]]:  #221 (line in Coconut source)
    """
    Text that was read from a URI, where it was spelled like this (if that's different),
    with one more character whose percent encoding doesn't mean anything.
    """  #225 (line in Coconut source)
    rules = _RULES[label]  #226 (line in Coconut source)
    if not rules.allows(text):  #227 (line in Coconut source)
        return nothing  #228 (line in Coconut source)
    lowered = lowerCase(text) if rules.lower else text  #229 (line in Coconut source)
    return _coconut_tail_call_of(Just)(RText(lowered, (  #230 (line in Coconut source)
        normalizeSpelling(rules.lower, decoded, spelling)  #231 (line in Coconut source)
        if spelling is not None  #232 (line in Coconut source)
        else lowered.replace(" ", "+")  #233 (line in Coconut source)
        if rules.space_as_plus  #234 (line in Coconut source)
        else lowered)))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsedRText)  #216 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _always(label: RTextLabel, text: str) -> T.Any:  #239 (line in Coconut source)
    _coconut_case_match_to_1 = refined(label, text)  #240 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #241 (line in Coconut source)
    if TYPE_CHECKING:  #241 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #241 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #241 (line in Coconut source)
        x = _coconut.unmatched  #241 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #241 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #241 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #241 (line in Coconut source)
            _coconut_case_match_check_1 = True  #241 (line in Coconut source)
    if _coconut_case_match_check_1:  #241 (line in Coconut source)
        x = _coconut_match_set_name_x  #241 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #241 (line in Coconut source)
        return x  #241 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #242 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #242 (line in Coconut source)
            problem = _coconut.unmatched  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #242 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #242 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_3[0]  #242 (line in Coconut source)
                _coconut_case_match_check_1 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_1:  #242 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #242 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #242 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(problem))  #242 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #240 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #240 (line in Coconut source)
                _coconut.match_already_handled()  #240 (line in Coconut source)
            else:  #240 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #240 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #240 (line in Coconut source)

    raise _coconut_MatchError('return match refined(label, text):', _coconut_case_match_to_1)  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_always)  #239 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _in_monad(label: RTextLabel, text: str) -> T.Any:  #245 (line in Coconut source)
    _coconut_case_match_to_2 = refined(label, text)  #246 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #247 (line in Coconut source)
    if TYPE_CHECKING:  #247 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #247 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #247 (line in Coconut source)
        x = _coconut.unmatched  #247 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #247 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #247 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #247 (line in Coconut source)
            _coconut_case_match_check_2 = True  #247 (line in Coconut source)
    if _coconut_case_match_check_2:  #247 (line in Coconut source)
        x = _coconut_match_set_name_x  #247 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #247 (line in Coconut source)
        return _coconut_tail_call_of(pure)(x)  #247 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #248 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut.unmatched  #248 (line in Coconut source)
            problem = _coconut.unmatched  #248 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #248 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #248 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_match_temp_5[0]  #248 (line in Coconut source)
                _coconut_case_match_check_2 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_2:  #248 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #248 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #248 (line in Coconut source)
            return _coconut_tail_call_of(throwM)(problem)  #248 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #246 (line in Coconut source)
        if TYPE_CHECKING:  #246 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #246 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #246 (line in Coconut source)
                _coconut.match_already_handled()  #246 (line in Coconut source)
            else:  #246 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #246 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #246 (line in Coconut source)

    raise _coconut_MatchError('return match refined(label, text):', _coconut_case_match_to_2)  #246 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_monad)  #245 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def mkScheme(text: str) -> T.Any:  #251 (line in Coconut source)
    """
    mkScheme :: MonadThrow m => Text -> m (RText 'Scheme)
    -- such as https, in small letters; anything else throws an RTextException
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(_in_monad)(Scheme(), text)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkScheme)  #251 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def mkHost(text: str) -> T.Any:  #259 (line in Coconut source)
    """
    mkHost :: MonadThrow m => Text -> m (RText 'Host)
    -- such as example.com, 127.0.0.1, or [::1]
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(_in_monad)(Host(), text)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkHost)  #259 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def mkUsername(text: str) -> RText[Username]:  #267 (line in Coconut source)
    """
    mkUsername :: Text -> RText 'Username
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(_always)(Username(), text)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkUsername)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def mkPassword(text: str) -> RText[Password]:  #274 (line in Coconut source)
    """
    mkPassword :: Text -> RText 'Password
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(_always)(Password(), text)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkPassword)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def mkPathPiece(text: str) -> RText[PathPiece]:  #281 (line in Coconut source)
    """
    mkPathPiece :: Text -> RText 'PathPiece
    -- what's between two slashes
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(_always)(PathPiece(), text)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkPathPiece)  #281 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def mkQueryKey(text: str) -> RText[QueryKey]:  #289 (line in Coconut source)
    """
    mkQueryKey :: Text -> RText 'QueryKey
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_always)(QueryKey(), text)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkQueryKey)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def mkQueryValue(text: str) -> RText[QueryValue]:  #296 (line in Coconut source)
    """
    mkQueryValue :: Text -> RText 'QueryValue
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(_always)(QueryValue(), text)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkQueryValue)  #296 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def mkFragment(text: str) -> RText[Fragment]:  #303 (line in Coconut source)
    """
    mkFragment :: Text -> RText 'Fragment
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(_always)(Fragment(), text)  #307 (line in Coconut source)


# URIs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkFragment)  #303 (line in Coconut source)


@deriving(Ord)  #313 (line in Coconut source)
class UserInfo(_coconut.NamedTuple("UserInfo", [("uiUsername", 'RText[Username]'), ("uiPassword", 'Maybe[RText[Password]]')])):  #314 (line in Coconut source)
    """Who asks, which is before the host."""  #318 (line in Coconut source)
    __slots__ = ()  #314 (line in Coconut source)
    _coconut_is_data = True  #314 (line in Coconut source)
    __match_args__ = ('uiUsername', 'uiPassword')  #314 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #314 (line in Coconut source)
    def __eq__(self, other):  #314 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #314 (line in Coconut source)
    def __hash__(self):  #314 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #314 (line in Coconut source)
    if not TYPE_CHECKING:  #314 (line in Coconut source)
        uiUsername: RText[Username]  #314 (line in Coconut source)
        uiPassword: Maybe[RText[Password]]  #314 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #314 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #314 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #314 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #314 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #314 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uiUsername, uiPassword,) = _coconut.data_field_getters(2)  #314 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #314 (line in Coconut source)
    def __new__(cls,  #314 (line in Coconut source)
        uiUsername: RText[Username],  #315 (line in Coconut source)
        uiPassword: Maybe[RText[Password]]=nothing):  #316 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (uiUsername, uiPassword))  #314 (line in Coconut source)
    if not TYPE_CHECKING:  #314 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #314 (line in Coconut source)
        _field_defaults = {"uiPassword": __new__.__defaults__[0]}  #314 (line in Coconut source)
    __record_syntax__ = True  #319 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uiUsername', 'uiPassword'))  #319 (line in Coconut source)

@deriving(Ord)  #322 (line in Coconut source)
class Authority(_coconut.NamedTuple("Authority", [("authUserInfo", 'Maybe[UserInfo]'), ("authHost", 'RText[Host]'), ("authPort", 'Maybe[int]')])):  #323 (line in Coconut source)
    """What's between // and the path."""  #328 (line in Coconut source)
    __slots__ = ()  #323 (line in Coconut source)
    _coconut_is_data = True  #323 (line in Coconut source)
    __match_args__ = ('authUserInfo', 'authHost', 'authPort')  #323 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #323 (line in Coconut source)
    def __eq__(self, other):  #323 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #323 (line in Coconut source)
    def __hash__(self):  #323 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #323 (line in Coconut source)
    if not TYPE_CHECKING:  #323 (line in Coconut source)
        authUserInfo: Maybe[UserInfo]  #323 (line in Coconut source)
        authHost: RText[Host]  #323 (line in Coconut source)
        authPort: Maybe[int]  #323 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #323 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #323 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #323 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #323 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #323 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (authUserInfo, authHost, authPort,) = _coconut.data_field_getters(3)  #323 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #323 (line in Coconut source)
    def __new__(cls,  #323 (line in Coconut source)
        authUserInfo: Maybe[UserInfo],  #324 (line in Coconut source)
        authHost: RText[Host],  #325 (line in Coconut source)
        authPort: Maybe[int]=nothing):  #326 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (authUserInfo, authHost, authPort))  #323 (line in Coconut source)
    if not TYPE_CHECKING:  #323 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #323 (line in Coconut source)
        _field_defaults = {"authPort": __new__.__defaults__[0]}  #323 (line in Coconut source)
    __record_syntax__ = True  #329 (line in Coconut source)

    @staticmethod  #331 (line in Coconut source)
    def __arbitrary__() -> T.Any:  #332 (line in Coconut source)
        from prelude.Text.URI.Arbitrary import arbitraryAuthority  #333 (line in Coconut source)
        return arbitraryAuthority  #334 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('authUserInfo', 'authHost', 'authPort'))  #334 (line in Coconut source)

@deriving(Ord)  #337 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AnyQueryParam'))  #338 (line in Coconut source)
class _coconut_union_AnyQueryParam(_coconut.union_base):  #338 (line in Coconut source)
    """A part of the query between two &s: with a value, or only a name."""  #339 (line in Coconut source)
    __slots__ = ()  #338 (line in Coconut source)
    if TYPE_CHECKING:  #338 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[QueryFlag], _coconut.typing.Type[QueryParam]], ...]]'  #338 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyQueryParam]]'  #338 (line in Coconut source)
    else:  #338 (line in Coconut source)
        _coconut_union_variants = ('QueryFlag', 'QueryParam')  #338 (line in Coconut source)
class QueryFlag(_coconut_union_AnyQueryParam, _coconut.NamedTuple("QueryFlag", [("key", 'RText[QueryKey]')]), _coconut.union_variant):  #340 (line in Coconut source)
    __slots__ = ()  #340 (line in Coconut source)
    _coconut_is_data = True  #340 (line in Coconut source)
    __match_args__ = ('key',)  #340 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #340 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #340 (line in Coconut source)
    def __eq__(self, other):  #340 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #340 (line in Coconut source)
    def __hash__(self):  #340 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #340 (line in Coconut source)
    if not TYPE_CHECKING:  #340 (line in Coconut source)
        key: RText[QueryKey]  #340 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #340 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #340 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #340 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #340 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #340 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key,) = _coconut.data_field_getters(1)  #340 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #340 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key',))  #340 (line in Coconut source)
class QueryParam(_coconut_union_AnyQueryParam, _coconut.NamedTuple("QueryParam", [("key", 'RText[QueryKey]'), ("value", 'RText[QueryValue]')]), _coconut.union_variant):  #341 (line in Coconut source)
    __slots__ = ()  #341 (line in Coconut source)
    _coconut_is_data = True  #341 (line in Coconut source)
    __match_args__ = ('key', 'value')  #341 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #341 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #341 (line in Coconut source)
    def __eq__(self, other):  #341 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #341 (line in Coconut source)
    def __hash__(self):  #341 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #341 (line in Coconut source)
    if not TYPE_CHECKING:  #341 (line in Coconut source)
        key: RText[QueryKey]  #341 (line in Coconut source)
        value: RText[QueryValue]  #341 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #341 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #341 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #341 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #341 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #341 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, value,) = _coconut.data_field_getters(2)  #341 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #341 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'value'))  #341 (line in Coconut source)


if TYPE_CHECKING:  #338 (line in Coconut source)
    AnyQueryParam: _coconut.typing.TypeAlias = QueryFlag | QueryParam  #338 (line in Coconut source)
else:  #338 (line in Coconut source)
    _coconut_union_AnyQueryParam.__union_variants__ = (QueryFlag, QueryParam)  #338 (line in Coconut source)
    _coconut_union_AnyQueryParam.__union__ = _coconut_union_AnyQueryParam  #338 (line in Coconut source)
    AnyQueryParam = _coconut_union_AnyQueryParam  #338 (line in Coconut source)

@deriving(Ord)  #344 (line in Coconut source)
class URI(_coconut.NamedTuple("URI", [("uriScheme", 'Maybe[RText[Scheme]]'), ("uriAuthority", 'Either[bool, Authority]'), ("uriPath", '_coconut.typing.Sequence[RText[PathPiece]]'), ("uriQuery", '_coconut.typing.Sequence[AnyQueryParam]'), ("uriFragment", 'Maybe[RText[Fragment]]')])):  #345 (line in Coconut source)
    """
    A URI, or a relative reference, which has no scheme. Without an authority, there's
    whether the path starts with a slash. A path that ends with a slash has an empty
    piece at its end.
    """  #356 (line in Coconut source)
    __slots__ = ()  #345 (line in Coconut source)
    _coconut_is_data = True  #345 (line in Coconut source)
    __match_args__ = ('uriScheme', 'uriAuthority', 'uriPath', 'uriQuery', 'uriFragment')  #345 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #345 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #345 (line in Coconut source)
    def __eq__(self, other):  #345 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #345 (line in Coconut source)
    def __hash__(self):  #345 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #345 (line in Coconut source)
    if not TYPE_CHECKING:  #345 (line in Coconut source)
        uriScheme: Maybe[RText[Scheme]]  #345 (line in Coconut source)
        uriAuthority: Either[bool, Authority]  #345 (line in Coconut source)
        uriPath: _coconut.typing.Sequence[RText[PathPiece]]  #345 (line in Coconut source)
        uriQuery: _coconut.typing.Sequence[AnyQueryParam]  #345 (line in Coconut source)
        uriFragment: Maybe[RText[Fragment]]  #345 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #345 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #345 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #345 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #345 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #345 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (uriScheme, uriAuthority, uriPath, uriQuery, uriFragment,) = _coconut.data_field_getters(5)  #345 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #345 (line in Coconut source)
    if not TYPE_CHECKING:  #345 (line in Coconut source)
        def __new__(cls,  #345 (line in Coconut source)
            uriScheme: Maybe[RText[Scheme]]=nothing,  #346 (line in Coconut source)
            uriAuthority: Either[bool, Authority]=Left(False),  #347 (line in Coconut source)
            uriPath: _coconut.typing.Sequence[RText[PathPiece]]=(),  #348 (line in Coconut source)
            uriQuery: _coconut.typing.Sequence[AnyQueryParam]=(),  #349 (line in Coconut source)
            uriFragment: Maybe[RText[Fragment]]=nothing):  #350 (line in Coconut source)
            return _coconut.tuple.__new__(cls, (uriScheme, uriAuthority, uriPath, uriQuery, uriFragment))  #345 (line in Coconut source)
    if not TYPE_CHECKING:  #345 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #345 (line in Coconut source)
        _field_defaults = {"uriScheme": __new__.__defaults__[0], "uriAuthority": __new__.__defaults__[1], "uriPath": __new__.__defaults__[2], "uriQuery": __new__.__defaults__[3], "uriFragment": __new__.__defaults__[4]}  #345 (line in Coconut source)
    __record_syntax__ = True  #357 (line in Coconut source)

    def __new__(  #359 (line in Coconut source)
        cls,  #360 (line in Coconut source)
        uriScheme: Maybe[RText[Scheme]]=nothing,  #361 (line in Coconut source)
        uriAuthority: Either[bool, Authority]=Left(False),  #362 (line in Coconut source)
        uriPath: _coconut.typing.Iterable[RText[PathPiece]]=(),  #363 (line in Coconut source)
        uriQuery: _coconut.typing.Iterable[AnyQueryParam]=(),  #364 (line in Coconut source)
        uriFragment: Maybe[RText[Fragment]]=nothing  #365 (line in Coconut source)
        ) -> URI:  #366 (line in Coconut source)
        # (so that it's the same URI, whether these are lists or tuples)
        return makedata(cls, uriScheme, uriAuthority, tuple(uriPath), tuple(uriQuery), uriFragment)  # type: ignore  #368 (line in Coconut source)


    @_coconut_tco  #372 (line in Coconut source)
    def __str__(self) -> str:  #372 (line in Coconut source)
        from prelude.Text.URI.Render import render  #373 (line in Coconut source)
        return _coconut_tail_call_of(render)(self)  #374 (line in Coconut source)


    @staticmethod  #376 (line in Coconut source)
    def __arbitrary__() -> T.Any:  #377 (line in Coconut source)
        from prelude.Text.URI.Arbitrary import arbitraryURI  #378 (line in Coconut source)
        return arbitraryURI  #379 (line in Coconut source)


    #: emptyURI :: URI

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('uriScheme', 'uriAuthority', 'uriPath', 'uriQuery', 'uriFragment'))  #379 (line in Coconut source)

emptyURI = URI()  #383 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def isPathAbsolute(uri: URI) -> bool:  #386 (line in Coconut source)
    """
    isPathAbsolute :: URI -> Bool
    -- whether the path starts with a slash, as it does after an authority
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(fromLeft)(True, uri.uriAuthority)  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPathAbsolute)  #386 (line in Coconut source)


if TYPE_CHECKING:  #394 (line in Coconut source)
    def encodedPath(uri: URI) -> _coconut.typing.Sequence[RText[PathPiece]]:  #394 (line in Coconut source)
        """
    The path, where the first piece of a relative reference can't have a colon, since
    what's before that would be its scheme.
    """  #394 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #400 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #400 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #400 (line in Coconut source)
        if _coconut.isinstance(uri, URI) and _coconut.is_instance(uri.uriScheme, _coconut_case_instance_0) and _coconut.isinstance(uri.uriAuthority, Left) and _coconut.isinstance(uri.uriPath, _coconut.abc.Sequence) and not _coconut.isinstance(uri.uriPath, (_coconut.str, _coconut.bytes)) and _coconut.len(uri.uriPath) >= 1 and _coconut.bool():  #400 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(uri.uriAuthority))[0]  #400 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.bool) and _coconut_case_item_0 is False  #400 (line in Coconut source)
            _coconut_case_item_1 = uri.uriPath[0]  # pyright: ignore[reportGeneralTypeIssues]  #400 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, RText)  #400 (line in Coconut source)
            text = _coconut_case_item_1.text  #400 (line in Coconut source)
            spelling = _coconut_case_item_1.spelling  #400 (line in Coconut source)
            rest = _coconut.list(uri.uriPath)[1:]  #400 (line in Coconut source)
            return (RText(text, spelling.replace(":", "%3A")), *rest)  #401 (line in Coconut source)
        return uri.uriPath  #402 (line in Coconut source)


else:  #394 (line in Coconut source)
    @_coconut_match_params('0 uri', {"uri": 'URI', "return": '_coconut.typing.Sequence[RText[PathPiece]]'})  #394 (line in Coconut source)
    def encodedPath(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #394 (line in Coconut source)
        """
    The path, where the first piece of a relative reference can't have a colon, since
    what's before that would be its scheme.
    """  #394 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #394 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #394 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #394 (line in Coconut source)
        if not _coconut_match_check_1:  #400 (line in Coconut source)
            if _coconut_match_args_len == 1:  #400 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #400 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, URI if TYPE_CHECKING or _coconut_type(URI) is _coconut_type else _coconut_checkable(URI)):  #400 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_6, URI, 'URI', 5)  #400 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #400 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #400 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7[1]  #400 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_7[2]  #400 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) and (_coconut.isinstance(_coconut_match_temp_9, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_temp_10) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))):  #400 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #400 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_9, Left, 'Left', 1)  # type: _coconut_matched_fields  #400 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut.list(_coconut_match_temp_10) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_10) is not _coconut.list else _coconut_match_temp_10  #400 (line in Coconut source)
                            if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None) and (_coconut_match_temp_12[0] == False) and (_coconut.len(_coconut_match_temp_13) >= 1):  #400 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_temp_13[0]  #400 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_14, RText if TYPE_CHECKING or _coconut_type(RText) is _coconut_type else _coconut_checkable(RText)):  #400 (line in Coconut source)
                                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, RText, 'RText', 2)  #400 (line in Coconut source)
                                    _coconut_match_temp_16 = _coconut_match_temp_13[1:]  #400 (line in Coconut source)
                                    if _coconut_match_temp_15 is not None:  #400 (line in Coconut source)
                                        _coconut_match_set_name_text = _coconut_match_temp_15[0]  #400 (line in Coconut source)
                                        _coconut_match_set_name_spelling = _coconut_match_temp_15[1]  #400 (line in Coconut source)
                                        _coconut_match_set_name_rest = _coconut_match_temp_16  #400 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #400 (line in Coconut source)
                                            _coconut_match_check_1 = True  #400 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #400 (line in Coconut source)
                                _coconut_match_check_1 = None  #400 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #400 (line in Coconut source)
            if _coconut_match_check_1:  #400 (line in Coconut source)
                text = _coconut_match_set_name_text  #400 (line in Coconut source)
                spelling = _coconut_match_set_name_spelling  #400 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #400 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types))):  #400 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(URI(Nothing(), Left(==False), [RText(text, spelling), *rest], _, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #400 (line in Coconut source)

                return (RText(text, spelling.replace(":", "%3A")), *rest)  #401 (line in Coconut source)

        if not _coconut_match_check_1:  #402 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("uri" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("uri")  #402 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_temp_17  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_1 = True  #402 (line in Coconut source)
            if _coconut_match_check_1:  #402 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #402 (line in Coconut source)

                return uri.uriPath  #402 (line in Coconut source)



        if not _coconut_match_check_1:  #394 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def encodedPath', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #394 (line in Coconut source)




@_coconut_tco  #405 (line in Coconut source)
def makeAbsolute(scheme: RText[Scheme], uri: URI) -> URI:  #405 (line in Coconut source)
    """
    makeAbsolute :: RText 'Scheme -> URI -> URI
    -- gives a URI a scheme, if it has none
    """  #409 (line in Coconut source)
    if isJust(uri.uriScheme):  #410 (line in Coconut source)
        return uri  #410 (line in Coconut source)
    return _coconut_tail_call_of(uri._replace)(  #410 (line in Coconut source)
        uriScheme=Just(scheme), uriPath=encodedPath(uri))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeAbsolute)  #405 (line in Coconut source)


class ParseException(ValueError):  #415 (line in Coconut source)
    """Text isn't a URI: what Text.Megaparsec says about it."""  #416 (line in Coconut source)

    def __init__(self, bundle: ParseErrorBundle):  #418 (line in Coconut source)
        super().__init__(bundle)  #419 (line in Coconut source)


    def __str__(self) -> str:  #421 (line in Coconut source)
        return str(self.args[0])  #421 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #423 (line in Coconut source)
        return type(self) is type(other) and self.args == T.cast(Exception, other).args  #424 (line in Coconut source)


    def __hash__(self) -> int:  #426 (line in Coconut source)
        return hash(self.args)  #426 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #426 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #426 (line in Coconut source)

class ParseExceptionBs(ParseException):  #429 (line in Coconut source)
    """Bytes aren't a URI."""  #430 (line in Coconut source)


__all__ = [  #433 (line in Coconut source)
    "AnyQueryParam",  #434 (line in Coconut source)
    "Authority",  #435 (line in Coconut source)
    "emptyURI",  #436 (line in Coconut source)
    "encodedPath",  #437 (line in Coconut source)
    "Fragment",  #438 (line in Coconut source)
    "Host",  #439 (line in Coconut source)
    "isHostName",  #440 (line in Coconut source)
    "isIPv6",  #441 (line in Coconut source)
    "isPathAbsolute",  #442 (line in Coconut source)
    "makeAbsolute",  #443 (line in Coconut source)
    "mkFragment",  #444 (line in Coconut source)
    "mkHost",  #445 (line in Coconut source)
    "mkPassword",  #446 (line in Coconut source)
    "mkPathPiece",  #447 (line in Coconut source)
    "mkQueryKey",  #448 (line in Coconut source)
    "mkQueryValue",  #449 (line in Coconut source)
    "mkScheme",  #450 (line in Coconut source)
    "mkUsername",  #451 (line in Coconut source)
    "parsedRText",  #452 (line in Coconut source)
    "ParseException",  #453 (line in Coconut source)
    "ParseExceptionBs",  #454 (line in Coconut source)
    "Password",  #455 (line in Coconut source)
    "PathPiece",  #456 (line in Coconut source)
    "QueryFlag",  #457 (line in Coconut source)
    "QueryKey",  #458 (line in Coconut source)
    "QueryParam",  #459 (line in Coconut source)
    "QueryValue",  #460 (line in Coconut source)
    "refined",  #461 (line in Coconut source)
    "RText",  #462 (line in Coconut source)
    "RTextException",  #463 (line in Coconut source)
    "RTextLabel",  #464 (line in Coconut source)
    "rtextSpelling",  #465 (line in Coconut source)
    "Scheme",  #466 (line in Coconut source)
    "unRText",  #467 (line in Coconut source)
    "URI",  #468 (line in Coconut source)
    "UserInfo",  #469 (line in Coconut source)
    "Username"]  #470 (line in Coconut source)
