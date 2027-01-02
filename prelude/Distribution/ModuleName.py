#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc4d87eed

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/Distribution/ModuleName.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.ModuleName: names of Haskell's modules, such as Data.List.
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



from prelude.Data.Char import isAlphaNum  #5 (line in Coconut source)
from prelude.Data.Char import isUpper  #5 (line in Coconut source)
from prelude.Distribution.Parsec import ParsecParser  #6 (line in Coconut source)
from prelude.Distribution.Parsec import bind  #6 (line in Coconut source)
from prelude.System.FilePath import pathSeparator  #7 (line in Coconut source)
from prelude.Text.Parsec import _matching  #8 (line in Coconut source)
from prelude.Text.Parsec import satisfy  #8 (line in Coconut source)
from prelude.Text.PrettyPrint import Doc  #9 (line in Coconut source)
from prelude.Text.PrettyPrint import text  #9 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.deriving import Ord  #11 (line in Coconut source)
from prelude.base.deriving import Read  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #12 (line in Coconut source)


@deriving(Ord, Read)  #15 (line in Coconut source)
class ModuleName(_coconut.NamedTuple("ModuleName", [("unModuleName", 'str')])):  #16 (line in Coconut source)
    """
    newtype ModuleName deriving (Eq, Ord, Show, Read)
    """  #19 (line in Coconut source)

    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('unModuleName',)  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        unModuleName: str  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unModuleName,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

    @_coconut_tco  #21 (line in Coconut source)
    def __pretty__(self) -> Doc:  #21 (line in Coconut source)
        return _coconut_tail_call_of(text)(self.unModuleName)  #21 (line in Coconut source)


    @staticmethod  #23 (line in Coconut source)
    @_coconut_tco  #24 (line in Coconut source)
    def __parsec__() -> ParsecParser[ModuleName]:  #24 (line in Coconut source)
        # (all at once, if it's ASCII, and then whatever is wrong)
        return _coconut_tail_call_of(((_coconut_op_U3c_U7c_U3e)(_matching(r"[A-Z][\w']*(?:\.[A-Z][\w']*)*(?![\w'.]|[^\x00-\x7f])"), _start(""))  #26 (line in Coconut source)
            ).__fmap__)(ModuleName)  #27 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unModuleName',))  #24 (line in Coconut source)

def validModuleChar(c: str) -> bool:  #30 (line in Coconut source)
    """
    validModuleChar :: Char -> Bool
    """  #33 (line in Coconut source)
    return isAlphaNum(c) or c in "_'"  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validModuleChar)  #30 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def _start(acc: str) -> ParsecParser[str]:  #37 (line in Coconut source)
    return _coconut_tail_call_of((bind))(satisfy(isUpper), (lambda c: _more(acc + c)))  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #37 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def _more(acc: str) -> ParsecParser[str]:  #41 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U7c_U3e))(  #42 (line in Coconut source)
        ((bind)(  #44 (line in Coconut source)
        satisfy(lambda c: validModuleChar(c) or c == "."),  #43 (line in Coconut source)
        (lambda c: (_start if c == "." else _more)(acc + c)))),  #44 (line in Coconut source)
        pure(acc))  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_more)  #41 (line in Coconut source)


def validModuleComponent(s: str) -> bool:  #48 (line in Coconut source)
    """
    validModuleComponent :: String -> Bool
    """  #51 (line in Coconut source)
    return s != "" and isUpper(s[0]) and all(map(validModuleChar, s))  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validModuleComponent)  #48 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def fromComponents(parts: _coconut.typing.Iterable[str]) -> ModuleName:  #55 (line in Coconut source)
    """
    fromComponents :: [String] -> ModuleName
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(ModuleName)(".".join(parts))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromComponents)  #55 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def components(name: ModuleName) -> _coconut.typing.Sequence[str]:  #62 (line in Coconut source)
    """
    components :: ModuleName -> [String]
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(name.unModuleName.split)(".")  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(components)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def toFilePath(name: ModuleName) -> str:  #69 (line in Coconut source)
    """
    toFilePath :: ModuleName -> FilePath
    -- without an extension
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(name.unModuleName.replace)(".", pathSeparator)  #74 (line in Coconut source)


#: main :: ModuleName
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toFilePath)  #69 (line in Coconut source)


main = ModuleName("Main")  #78 (line in Coconut source)


__all__ = [  #81 (line in Coconut source)
    "components",  #82 (line in Coconut source)
    "fromComponents",  #83 (line in Coconut source)
    "main",  #84 (line in Coconut source)
    "ModuleName",  #85 (line in Coconut source)
    "toFilePath",  #86 (line in Coconut source)
    "validModuleChar",  #87 (line in Coconut source)
    "validModuleComponent"]  #88 (line in Coconut source)
