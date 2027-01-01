#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6d55d06f

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Env/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Env (the envparse package): reading a program's settings from its environment
variables, with everything that's wrong with them reported at once, and help
that says what they are.

    from prelude.Env import help, header, operator <=<, nonempty, parse, str_, switch, var

    data Hello(name: str, quiet: bool)

    hello = parse(header("envparse example"), liftA2(
        Hello,
        var(str_ <=< nonempty, "NAME", help("Target for the greeting")),
        switch("QUIET", help("Whether to be quiet instead")),
    ))

If NAME isn't in the environment, that exits after printing

    envparse example

    Available environment variables:

      NAME                   Target for the greeting
      QUIET                  Whether to be quiet instead

    Parsing errors:

      NAME is unset

A Parser is an Applicative and an Alternative, so parsers combine with liftA2,
<*>, <|>, optional, and asum. prelude.Env.Generic makes one from a type, and
Mods combine with <>. A Reader is a function that gives an Either, whose Left can be an
error of your own: give what says how to describe it to handleError.

Haskell's str is str_, and its def is def_.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #37 (line in Coconut source)
    import typing as T  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    try:  #37 (line in Coconut source)
        T = _coconut.typing  #37 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #37 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #37 (line in Coconut source)

from prelude.base.classes import asTypeOf  #39 (line in Coconut source)
from prelude.base.classes import mempty  #39 (line in Coconut source)
from prelude.base.foldable import asum  #40 (line in Coconut source)
from prelude.base.foldable import mapM_  #40 (line in Coconut source)
from prelude.base.io import IO  #41 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3d_U3c  #42 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #42 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #42 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3e_U3d_U3e  #42 (line in Coconut source)
from prelude.base.show import show  #43 (line in Coconut source)
from prelude.base.types import Either  #44 (line in Coconut source)
from prelude.base.types import Just  #44 (line in Coconut source)
from prelude.base.types import Left  #44 (line in Coconut source)
from prelude.base.types import Maybe  #44 (line in Coconut source)
from prelude.base.types import Nothing  #44 (line in Coconut source)
from prelude.base.types import Right  #44 (line in Coconut source)
from prelude.base.types import either  #44 (line in Coconut source)
from prelude.base.types import maybe  #44 (line in Coconut source)
from prelude.base.types import nothing  #44 (line in Coconut source)
from prelude.Control.Applicative import optional  #55 (line in Coconut source)
from prelude.System.Environment import getEnvironment  #56 (line in Coconut source)
from prelude.System.Environment import unsetEnv  #56 (line in Coconut source)
from prelude.System.Exit import die  #57 (line in Coconut source)
from prelude.Text.Read import readMaybe  #58 (line in Coconut source)
from prelude.typevars import TypeForm  #59 (line in Coconut source)


# What can be wrong with a variable:


class _coconut_union_Error(_coconut.union_base):  #65 (line in Coconut source)
    """
    data Error = UnsetError | EmptyError | UnreadError String
    -- the errors of this package's own readers. (Haskell's AsUnset, AsEmpty,
    --  and AsUnread aren't needed: a reader's errors can be an Error or
    --  anything else)
    """  #71 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UnsetError], _coconut.typing.Type[EmptyError], _coconut.typing.Type[UnreadError]], ...]]'  #65 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Error]]'  #65 (line in Coconut source)
    else:  #65 (line in Coconut source)
        _coconut_union_variants = ('UnsetError', 'EmptyError', 'UnreadError')  #65 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Error = _coconut.class_named(_coconut_py_str('Error'))(_coconut_union_Error)  #65 (line in Coconut source)
class UnsetError(_coconut_union_Error, _coconut.collections.namedtuple("UnsetError", ()), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

class EmptyError(_coconut_union_Error, _coconut.collections.namedtuple("EmptyError", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

class UnreadError(_coconut_union_Error, _coconut.NamedTuple("UnreadError", [("message", 'str')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('message',)  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        message: str  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #74 (line in Coconut source)


#: type Reader e a = String -> Either e a
if TYPE_CHECKING:  #65 (line in Coconut source)
    Error: _coconut.typing.TypeAlias = UnsetError | EmptyError | UnreadError  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    _coconut_union_Error.__union_variants__ = (UnsetError, EmptyError, UnreadError)  #65 (line in Coconut source)
    _coconut_union_Error.__union__ = _coconut_union_Error  #65 (line in Coconut source)
    Error = _coconut_union_Error  #65 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #78 (line in Coconut source)
if TYPE_CHECKING:  #78 (line in Coconut source)
    Reader = _coconut.TypeAliasType("Reader", '_coconut.typing.Callable[[str], Either[T.Any, _coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    Reader = _coconut_type_alias('Reader', '_coconut.typing.Callable[[str], Either[T.Any, _coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #78 (line in Coconut source)



# Parsers:


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING:  #84 (line in Coconut source)
    class _coconut_data_fields__Var(_coconut.typing.Tuple['str', 'Reader[_coconut_typevar_A_1]', 'Maybe[str]', 'Maybe[_coconut.typing.Callable[[_coconut_typevar_A_1], str]]', 'Maybe[_coconut_typevar_A_1]', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #84 (line in Coconut source)
        __match_args__ = ('varName', 'varReader', 'varHelp', 'varHelpDef', 'varDef', 'varSensitive')  #84 (line in Coconut source)
        def __new__(cls,  #84 (line in Coconut source)
            varName: 'str',  #85 (line in Coconut source)
            varReader: 'Reader[_coconut_typevar_A_1]',  #86 (line in Coconut source)
            varHelp: 'Maybe[str]',  #87 (line in Coconut source)
            varHelpDef: 'Maybe[_coconut.typing.Callable[[_coconut_typevar_A_1], str]]',  #88 (line in Coconut source)
            varDef: 'Maybe[_coconut_typevar_A_1]',  #89 (line in Coconut source)
            varSensitive: 'bool'):  #90 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def varName(self) -> 'str':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def varReader(self) -> 'Reader[_coconut_typevar_A_1]':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def varHelp(self) -> 'Maybe[str]':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def varHelpDef(self) -> 'Maybe[_coconut.typing.Callable[[_coconut_typevar_A_1], str]]':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def varDef(self) -> 'Maybe[_coconut_typevar_A_1]':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
        @_coconut.property  #84 (line in Coconut source)
        def varSensitive(self) -> 'bool':  #84 (line in Coconut source)
            raise _coconut.NotImplementedError()  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    class _coconut_data_fields__Var(_coconut.NamedTuple("_Var", [("varName", 'str'), ("varReader", 'Reader[_coconut_typevar_A_1]'), ("varHelp", 'Maybe[str]'), ("varHelpDef", 'Maybe[_coconut.typing.Callable[[_coconut_typevar_A_1], str]]'), ("varDef", 'Maybe[_coconut_typevar_A_1]'), ("varSensitive", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #84 (line in Coconut source)
        __slots__ = ()  #84 (line in Coconut source)
class _Var(_coconut_data_fields__Var[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #84 (line in Coconut source)
    """What's known about a variable."""  #92 (line in Coconut source)


    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('varName', 'varReader', 'varHelp', 'varHelpDef', 'varDef', 'varSensitive')  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        varName: str  #84 (line in Coconut source)
        varReader: Reader[_coconut_typevar_A_1]  #84 (line in Coconut source)
        varHelp: Maybe[str]  #84 (line in Coconut source)
        varHelpDef: Maybe[_coconut.typing.Callable[[_coconut_typevar_A_1], str]]  #84 (line in Coconut source)
        varDef: Maybe[_coconut_typevar_A_1]  #84 (line in Coconut source)
        varSensitive: bool  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (varName, varReader, varHelp, varHelpDef, varDef, varSensitive,) = _coconut.data_field_getters(6)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)
    def __new__(cls,  #84 (line in Coconut source)
        varName: str,  #85 (line in Coconut source)
        varReader: Reader[_coconut_typevar_A_1],  #86 (line in Coconut source)
        varHelp: Maybe[str]=nothing,  #87 (line in Coconut source)
        varHelpDef: Maybe[_coconut.typing.Callable[[_coconut_typevar_A_1], str]]=nothing,  #88 (line in Coconut source)
        varDef: Maybe[_coconut_typevar_A_1]=nothing,  #89 (line in Coconut source)
        varSensitive: bool=False):  #90 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (varName, varReader, varHelp, varHelpDef, varDef, varSensitive))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3]}  #84 (line in Coconut source)
        _field_defaults = {"varHelp": __new__.__defaults__[0], "varHelpDef": __new__.__defaults__[1], "varDef": __new__.__defaults__[2], "varSensitive": __new__.__defaults__[3]}  #84 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('varName', 'varReader', 'varHelp', 'varHelpDef', 'varDef', 'varSensitive'))  #84 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #121 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Parser: 'Parser[_coconut.typing.Any]'  #95 (line in Coconut source)
class _coconut_union_Parser(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_2]):  #95 (line in Coconut source)
    """
    newtype Parser e a
    -- a tree of variables: what a function that a parser gives makes of what
    --  another gives, or the first of two that doesn't fail
    """  #100 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    if TYPE_CHECKING:  #95 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Parser[_coconut.typing.Any]], ...]]'  #95 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Parser[_coconut.typing.Any]]]'  #95 (line in Coconut source)
    else:  #95 (line in Coconut source)
        _coconut_union_variants = ('_Nope', '_Done', '_One', '_Ap', '_Or', '_Unless')  #95 (line in Coconut source)

    @staticmethod  #109 (line in Coconut source)
    def __pure__(x: T.Any) -> Parser[T.Any]:  #110 (line in Coconut source)
        return _Done(x)  #110 (line in Coconut source)


    @staticmethod  #112 (line in Coconut source)
    def __empty__() -> Parser[T.Any]:  #113 (line in Coconut source)
        return _Nope()  #113 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Nope[_coconut_typevar_A_2], _Done[_coconut_typevar_A_2], _One[_coconut_typevar_A_2], _Ap[_coconut_typevar_A_2], _Or[_coconut_typevar_A_2], _Unless[_coconut_typevar_A_2]], func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_0]) -> Parser[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #115 (line in Coconut source)
        return _Ap(_Done(func), self)  #115 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Nope[_coconut_typevar_A_2], _Done[_coconut_typevar_A_2], _One[_coconut_typevar_A_2], _Ap[_coconut_typevar_A_2], _Or[_coconut_typevar_A_2], _Unless[_coconut_typevar_A_2]], other: T.Any) -> Parser[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #117 (line in Coconut source)
        return _Ap(  #117 (line in Coconut source)
            self, (asTypeOf)(other, self))  #118 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Nope[_coconut_typevar_A_2], _Done[_coconut_typevar_A_2], _One[_coconut_typevar_A_2], _Ap[_coconut_typevar_A_2], _Or[_coconut_typevar_A_2], _Unless[_coconut_typevar_A_2]], other: Parser[_coconut_typevar_B_1]) -> Parser[_coconut.Union[_coconut_typevar_A_2, _coconut_typevar_B_1]]:  # pyright: ignore[reportGeneralTypeIssues]  #121 (line in Coconut source)
        return _Or(self, (asTypeOf)(other, self))  #122 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #95 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Parser = _coconut.class_named(_coconut_py_str('Parser'))(_coconut_union_Parser)  #95 (line in Coconut source)
class _Nope(_coconut_union_Parser[_coconut_typevar_A_2], _coconut.collections.namedtuple("_Nope", ()), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ()  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)

if TYPE_CHECKING:  #102 (line in Coconut source)
    class _coconut_data_fields__Done(_coconut.typing.Tuple['_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #102 (line in Coconut source)
        __match_args__ = ('value',)  #102 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_2'):  #102 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #102 (line in Coconut source)
        @_coconut.property  #102 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_2':  #102 (line in Coconut source)
            raise _coconut.NotImplementedError()  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    class _coconut_data_fields__Done(_coconut.NamedTuple("_Done", [("value", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #102 (line in Coconut source)
        __slots__ = ()  #102 (line in Coconut source)
class _Done(_coconut_union_Parser[_coconut_typevar_A_2], _coconut_data_fields__Done[_coconut_typevar_A_2], _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('value',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        value: _coconut_typevar_A_2  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #102 (line in Coconut source)
if TYPE_CHECKING:  #103 (line in Coconut source)
    class _coconut_data_fields__One(_coconut.typing.Tuple['_Var[_coconut_typevar_A_2]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #103 (line in Coconut source)
        __match_args__ = ('var',)  #103 (line in Coconut source)
        def __new__(cls, var: '_Var[_coconut_typevar_A_2]'):  #103 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #103 (line in Coconut source)
        @_coconut.property  #103 (line in Coconut source)
        def var(self) -> '_Var[_coconut_typevar_A_2]':  #103 (line in Coconut source)
            raise _coconut.NotImplementedError()  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    class _coconut_data_fields__One(_coconut.NamedTuple("_One", [("var", '_Var[_coconut_typevar_A_2]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #103 (line in Coconut source)
        __slots__ = ()  #103 (line in Coconut source)
class _One(_coconut_union_Parser[_coconut_typevar_A_2], _coconut_data_fields__One[_coconut_typevar_A_2], _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('var',)  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        var: _Var[_coconut_typevar_A_2]  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #103 (line in Coconut source)
if TYPE_CHECKING:  #104 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #104 (line in Coconut source)
        __match_args__ = ('func', 'arg')  #104 (line in Coconut source)
        def __new__(cls, func: 'T.Any', arg: 'T.Any') -> '_Ap[_coconut.typing.Any]':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def func(self) -> 'T.Any':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
        @_coconut.property  #104 (line in Coconut source)
        def arg(self) -> 'T.Any':  #104 (line in Coconut source)
            raise _coconut.NotImplementedError()  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.NamedTuple("_Ap", [("func", 'T.Any'), ("arg", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #104 (line in Coconut source)
        __slots__ = ()  #104 (line in Coconut source)
class _Ap(_coconut_union_Parser[_coconut_typevar_A_2], _coconut_data_fields__Ap[_coconut_typevar_A_2], _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        func: T.Any  #104 (line in Coconut source)
        arg: T.Any  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #104 (line in Coconut source)
if TYPE_CHECKING:  #105 (line in Coconut source)
    class _coconut_data_fields__Or(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #105 (line in Coconut source)
        __match_args__ = ('left', 'right')  #105 (line in Coconut source)
        def __new__(cls, left: 'T.Any', right: 'T.Any') -> '_Or[_coconut.typing.Any]':  #105 (line in Coconut source)
            raise _coconut.NotImplementedError()  #105 (line in Coconut source)
        @_coconut.property  #105 (line in Coconut source)
        def left(self) -> 'T.Any':  #105 (line in Coconut source)
            raise _coconut.NotImplementedError()  #105 (line in Coconut source)
        @_coconut.property  #105 (line in Coconut source)
        def right(self) -> 'T.Any':  #105 (line in Coconut source)
            raise _coconut.NotImplementedError()  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    class _coconut_data_fields__Or(_coconut.NamedTuple("_Or", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #105 (line in Coconut source)
        __slots__ = ()  #105 (line in Coconut source)
class _Or(_coconut_union_Parser[_coconut_typevar_A_2], _coconut_data_fields__Or[_coconut_typevar_A_2], _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('left', 'right')  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        left: T.Any  #105 (line in Coconut source)
        right: T.Any  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #105 (line in Coconut source)
if TYPE_CHECKING:  # the default if none of the variables are set  #106 (line in Coconut source)
    class _coconut_data_fields__Unless(_coconut.typing.Tuple['T.Any', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  # the default if none of the variables are set  #106 (line in Coconut source)
        __match_args__ = ('parser', 'default')  # the default if none of the variables are set  #106 (line in Coconut source)
        def __new__(cls, parser: 'T.Any', default: '_coconut_typevar_A_2'):  # the default if none of the variables are set  #106 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  # the default if none of the variables are set  #106 (line in Coconut source)
        @_coconut.property  # the default if none of the variables are set  #106 (line in Coconut source)
        def parser(self) -> 'T.Any':  # the default if none of the variables are set  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  # the default if none of the variables are set  #106 (line in Coconut source)
        @_coconut.property  # the default if none of the variables are set  #106 (line in Coconut source)
        def default(self) -> '_coconut_typevar_A_2':  # the default if none of the variables are set  #106 (line in Coconut source)
            raise _coconut.NotImplementedError()  # the default if none of the variables are set  #106 (line in Coconut source)
else:  # the default if none of the variables are set  #106 (line in Coconut source)
    class _coconut_data_fields__Unless(_coconut.NamedTuple("_Unless", [("parser", 'T.Any'), ("default", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  # the default if none of the variables are set  #106 (line in Coconut source)
        __slots__ = ()  # the default if none of the variables are set  #106 (line in Coconut source)
class _Unless(_coconut_union_Parser[_coconut_typevar_A_2], _coconut_data_fields__Unless[_coconut_typevar_A_2], _coconut.union_variant):  # the default if none of the variables are set  #106 (line in Coconut source)
    __slots__ = ()  # the default if none of the variables are set  #106 (line in Coconut source)
    _coconut_is_data = True  # the default if none of the variables are set  #106 (line in Coconut source)
    __match_args__ = ('parser', 'default')  # the default if none of the variables are set  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # the default if none of the variables are set  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # the default if none of the variables are set  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # the default if none of the variables are set  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # the default if none of the variables are set  #106 (line in Coconut source)
    def __eq__(self, other):  # the default if none of the variables are set  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # the default if none of the variables are set  #106 (line in Coconut source)
    def __hash__(self):  # the default if none of the variables are set  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # the default if none of the variables are set  #106 (line in Coconut source)
    if not TYPE_CHECKING:  # the default if none of the variables are set  #106 (line in Coconut source)
        parser: T.Any  # the default if none of the variables are set  #106 (line in Coconut source)
        default: _coconut_typevar_A_2  # the default if none of the variables are set  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # the default if none of the variables are set  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # the default if none of the variables are set  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # the default if none of the variables are set  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # the default if none of the variables are set  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # the default if none of the variables are set  #106 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  # the default if none of the variables are set  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parser, default,) = _coconut.data_field_getters(2)  # the default if none of the variables are set  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # the default if none of the variables are set  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parser', 'default'))  # the default if none of the variables are set  #106 (line in Coconut source)

if TYPE_CHECKING:  #95 (line in Coconut source)
    Parser: _coconut.typing.TypeAlias = _coconut.typing.Union[_Nope[_coconut_typevar_A_2], _Done[_coconut_typevar_A_2], _One[_coconut_typevar_A_2], _Ap[_coconut_typevar_A_2], _Or[_coconut_typevar_A_2], _Unless[_coconut_typevar_A_2]]  #95 (line in Coconut source)
else:  #95 (line in Coconut source)
    _coconut_union_Parser.__union_variants__ = (_Nope, _Done, _One, _Ap, _Or, _Unless)  #95 (line in Coconut source)
    _coconut_union_Parser.__union__ = _coconut_union_Parser  #95 (line in Coconut source)
    Parser = _coconut_union_Parser  #95 (line in Coconut source)

if TYPE_CHECKING:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    def _variables(p: Parser[T.Any]) -> T.List[_Var[T.Any]]:  #125 (line in Coconut source)
        """Every variable in a parser."""  #125 (line in Coconut source)

        if _coconut.isinstance(p, _One):  #128 (line in Coconut source)
            v = p.var  #128 (line in Coconut source)
            return [v,]  #128 (line in Coconut source)
        if (_coconut.isinstance(p, _Ap) or _coconut.isinstance(p, _Or)):  #129 (line in Coconut source)
            a = b = _coconut_sentinel  #129 (line in Coconut source)
            return _variables(a) + _variables(b)  #129 (line in Coconut source)
        if _coconut.isinstance(p, _Unless):  #130 (line in Coconut source)
            _coconut_case_p_0 = p.parser  #130 (line in Coconut source)
            return _variables(_coconut_case_p_0)  #130 (line in Coconut source)
        return []  #131 (line in Coconut source)


else:  #125 (line in Coconut source)
    @_coconut_tco  #125 (line in Coconut source)
    @_coconut_match_params('1 p', {"p": 'Parser[T.Any]', "return": 'T.List[_Var[T.Any]]'})  #125 (line in Coconut source)
    def _variables(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)
        """Every variable in a parser."""  #125 (line in Coconut source)
        while True:  #125 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
            if not _coconut_match_check_0:  #128 (line in Coconut source)
                if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #128 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, _One):  #128 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _One and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _One, '_One', 1)  #128 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #128 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_1[0]  #128 (line in Coconut source)
                            if not _coconut_match_kwargs:  #128 (line in Coconut source)
                                _coconut_match_check_0 = True  #128 (line in Coconut source)
                if _coconut_match_check_0:  #128 (line in Coconut source)
                    v = _coconut_match_set_name_v  #128 (line in Coconut source)

                    return [v,]  #128 (line in Coconut source)

            if not _coconut_match_check_0:  #129 (line in Coconut source)
                if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_0 = True  #129 (line in Coconut source)
                if _coconut_match_check_0:  #129 (line in Coconut source)
                    _coconut_match_check_0 = False  #129 (line in Coconut source)
                    if not _coconut_match_check_0:  #129 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Ap):  #129 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Ap and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, _Ap, '_Ap', 2)  #129 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #129 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_3[0]  #129 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_3[1]  #129 (line in Coconut source)
                                _coconut_match_check_0 = True  #129 (line in Coconut source)
                        if _coconut_match_check_0:  #129 (line in Coconut source)
                            a = _coconut_match_set_name_a  #129 (line in Coconut source)
                            b = _coconut_match_set_name_b  #129 (line in Coconut source)

                    if not _coconut_match_check_0:  #129 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_2  #129 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, _Or):  #129 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Or and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, _Or, '_Or', 2)  #129 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #129 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_5[0]  #129 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_5[1]  #129 (line in Coconut source)
                                _coconut_match_check_0 = True  #129 (line in Coconut source)
                        if _coconut_match_check_0:  #129 (line in Coconut source)
                            a = _coconut_match_set_name_a  #129 (line in Coconut source)
                            b = _coconut_match_set_name_b  #129 (line in Coconut source)

                if _coconut_match_check_0:  #129 (line in Coconut source)

                    return _variables(a) + _variables(b)  #129 (line in Coconut source)

            if not _coconut_match_check_0:  #130 (line in Coconut source)
                if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #130 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, _Unless):  #130 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Unless and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, _Unless, '_Unless', 2)  #130 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #130 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_7[0]  #130 (line in Coconut source)
                            if not _coconut_match_kwargs:  #130 (line in Coconut source)
                                _coconut_match_check_0 = True  #130 (line in Coconut source)
                if _coconut_match_check_0:  #130 (line in Coconut source)
                    p = _coconut_match_set_name_p  #130 (line in Coconut source)

                    try:  #130 (line in Coconut source)
                        _coconut_tre_check_0 = _variables is _coconut_recursive_func_0  #130 (line in Coconut source)
                    except _coconut.NameError:  #130 (line in Coconut source)
                        _coconut_tre_check_0 = False  #130 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #130 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (p,), {}  #130 (line in Coconut source)
                        continue  #130 (line in Coconut source)
                    else:  #130 (line in Coconut source)
                        return _coconut_tail_call_of(_variables)(p)  #130 (line in Coconut source)


            if not _coconut_match_check_0:  #131 (line in Coconut source)
                if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                    if not _coconut_match_kwargs:  #131 (line in Coconut source)
                        _coconut_match_check_0 = True  #131 (line in Coconut source)
                if _coconut_match_check_0:  #131 (line in Coconut source)

                    return []  #131 (line in Coconut source)



            if _coconut_match_check_0 is False:  #125 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _variables', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)
            return None  #125 (line in Coconut source)

    _coconut_recursive_func_0 = _variables  #125 (line in Coconut source)



if TYPE_CHECKING:  #134 (line in Coconut source)
    def _over_variables(func: _coconut.typing.Callable[[_Var[T.Any]], _Var[T.Any]], p: T.Any) -> T.Any:  #134 (line in Coconut source)
        """A parser with its variables changed."""  #134 (line in Coconut source)

        if _coconut.isinstance(p, _One):  #137 (line in Coconut source)
            v = p.var  #137 (line in Coconut source)
            return _One(func(v))  #137 (line in Coconut source)
        if _coconut.isinstance(p, _Ap):  #138 (line in Coconut source)
            _coconut_case_a_0 = p.func  #138 (line in Coconut source)
            _coconut_case_b_0 = p.arg  #138 (line in Coconut source)
            return _Ap(_over_variables(func, _coconut_case_a_0), _over_variables(func, _coconut_case_b_0))  #138 (line in Coconut source)
        if _coconut.isinstance(p, _Or):  #139 (line in Coconut source)
            _coconut_case_a_1 = p.left  #139 (line in Coconut source)
            _coconut_case_b_1 = p.right  #139 (line in Coconut source)
            return _Or(_over_variables(func, _coconut_case_a_1), _over_variables(func, _coconut_case_b_1))  #139 (line in Coconut source)
        if _coconut.isinstance(p, _Unless):  #140 (line in Coconut source)
            _coconut_case_p_1 = p.parser  #140 (line in Coconut source)
            x = p.default  #140 (line in Coconut source)
            return _Unless(_over_variables(func, _coconut_case_p_1), x)  #140 (line in Coconut source)
        return p  #141 (line in Coconut source)


else:  #134 (line in Coconut source)
    @_coconut_match_params('0 func, p', {"func": '_coconut.typing.Callable[[_Var[T.Any]], _Var[T.Any]]', "p": 'T.Any', "return": 'T.Any'})  #134 (line in Coconut source)
    def _over_variables(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """A parser with its variables changed."""  #134 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        if not _coconut_match_check_1:  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #137 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _One):  #137 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _One and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, _One, '_One', 1)  #137 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #137 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_9[0]  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_1 = True  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)
                func = _coconut_match_set_name_func  #137 (line in Coconut source)
                v = _coconut_match_set_name_v  #137 (line in Coconut source)

                return _One(func(v))  #137 (line in Coconut source)

        if not _coconut_match_check_1:  #138 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #138 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #138 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Ap):  #138 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Ap and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, _Ap, '_Ap', 2)  #138 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #138 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_11[0]  #138 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_11[1]  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_1 = True  #138 (line in Coconut source)
            if _coconut_match_check_1:  #138 (line in Coconut source)
                func = _coconut_match_set_name_func  #138 (line in Coconut source)
                a = _coconut_match_set_name_a  #138 (line in Coconut source)
                b = _coconut_match_set_name_b  #138 (line in Coconut source)

                return _Ap(_over_variables(func, a), _over_variables(func, b))  #138 (line in Coconut source)

        if not _coconut_match_check_1:  #139 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Or):  #139 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is _Or and _coconut.len(_coconut_match_temp_12) == 2 else _coconut_match_data_fields(_coconut_match_temp_12, _Or, '_Or', 2)  #139 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_13[0]  #139 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_13[1]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_1 = True  #139 (line in Coconut source)
            if _coconut_match_check_1:  #139 (line in Coconut source)
                func = _coconut_match_set_name_func  #139 (line in Coconut source)
                a = _coconut_match_set_name_a  #139 (line in Coconut source)
                b = _coconut_match_set_name_b  #139 (line in Coconut source)

                return _Or(_over_variables(func, a), _over_variables(func, b))  #139 (line in Coconut source)

        if not _coconut_match_check_1:  #140 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #140 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #140 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, _Unless):  #140 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is _Unless and _coconut.len(_coconut_match_temp_14) == 2 else _coconut_match_data_fields(_coconut_match_temp_14, _Unless, '_Unless', 2)  #140 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_p = _coconut_match_temp_15[0]  #140 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[1]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                func = _coconut_match_set_name_func  #140 (line in Coconut source)
                p = _coconut_match_set_name_p  #140 (line in Coconut source)
                x = _coconut_match_set_name_x  #140 (line in Coconut source)

                return _Unless(_over_variables(func, p), x)  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("p" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("p")  #141 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_16  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                p = _coconut_match_set_name_p  #141 (line in Coconut source)

                return p  #141 (line in Coconut source)



        if _coconut_match_check_1 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _over_variables', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #144 (line in Coconut source)

@_coconut_tco  #148 (line in Coconut source)
def prefixed(prefix: str, p: Parser[_coconut_typevar_A_3]) -> Parser[_coconut_typevar_A_3]:  #144 (line in Coconut source)
    """
    prefixed :: String -> Parser e a -> Parser e a
    -- puts prefix before the name of each variable
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_over_variables)(lambda v: v._replace(varName=prefix + v.varName), p)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prefixed)  #144 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #152 (line in Coconut source)

def unlessUnset(default: _coconut_typevar_A_4, p: Parser[_coconut_typevar_A_4]) -> Parser[_coconut_typevar_A_4]:  #152 (line in Coconut source)
    """
    -- a parser whose value is default if none of its variables are set (which
    --  isn't in Haskell, where optional ignores ones that are wrong, too)
    """  #156 (line in Coconut source)
    return _Unless(p, default)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlessUnset)  #152 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def sensitive(p: Parser[_coconut_typevar_A_5]) -> Parser[_coconut_typevar_A_5]:  #160 (line in Coconut source)
    """
    sensitive :: Parser e a -> Parser e a
    -- its variables are taken out of the environment once they've been read
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(_over_variables)(((lambda _coconut_obj: _coconut_obj._replace(varSensitive=True)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", varSensitive=True)), p)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sensitive)  #160 (line in Coconut source)


if TYPE_CHECKING:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def _run(env: T.Mapping[str, str], p: Parser[T.Any]) -> Either[T.List[(_coconut.typing.Tuple[str, T.Any])], T.Any]:  #168 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #168 (line in Coconut source)
            if _coconut.isinstance(p, _Nope) or _coconut.isinstance(p, _Done) or _coconut.isinstance(p, _One) or _coconut.isinstance(p, _Ap) or _coconut.isinstance(p, _Unless) or _coconut.isinstance(p, _Or):  #168 (line in Coconut source)
                pass  #168 (line in Coconut source)
            else:  #168 (line in Coconut source)
                _coconut.match_must_be_total(p)  #168 (line in Coconut source)
        if _coconut.isinstance(p, _Nope):  #173 (line in Coconut source)
            return Left([])  #173 (line in Coconut source)
        if _coconut.isinstance(p, _Done):  #174 (line in Coconut source)
            _coconut_case_x_0 = p.value  #174 (line in Coconut source)
            return Right(_coconut_case_x_0)  #174 (line in Coconut source)
        if _coconut.isinstance(p, _One):  #175 (line in Coconut source)
            _coconut_case_v_0 = p.var  #175 (line in Coconut source)
            return _lookup(_coconut_case_v_0, env.get(_coconut_case_v_0.varName))  #175 (line in Coconut source)
        if _coconut.isinstance(p, _Ap):  #176 (line in Coconut source)
            f = p.func  #176 (line in Coconut source)
            _coconut_case_x_1 = p.arg  #176 (line in Coconut source)
            return _both(_run(env, f), _run(env, _coconut_case_x_1))  #176 (line in Coconut source)
        if _coconut.isinstance(p, _Unless):  #177 (line in Coconut source)
            _coconut_case_p_2 = p.parser  #177 (line in Coconut source)
            _coconut_case_x_2 = p.default  #177 (line in Coconut source)
            return _run(env, _coconut_case_p_2) if any((v.varName in env for v in _variables(_coconut_case_p_2))) else Right(_coconut_case_x_2)  #178 (line in Coconut source)
        if _coconut.isinstance(p, _Or):  #179 (line in Coconut source)
            a = p.left  #179 (line in Coconut source)
            b = p.right  #179 (line in Coconut source)
            first = _run(env, a)  #180 (line in Coconut source)
            if (isinstance)(first, Right):  #181 (line in Coconut source)
                return first  #182 (line in Coconut source)
            second = _run(env, b)  #183 (line in Coconut source)
            return second if (isinstance)(second, Right) else first  #184 (line in Coconut source)


        raise _coconut.NotImplementedError  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    @_coconut_match_params('2 env, p', {"env": 'T.Mapping[str, str]', "p": 'Parser[T.Any]', "return": 'Either[T.List[(_coconut.typing.Tuple[str, T.Any])], T.Any]'})  #168 (line in Coconut source)
    def _run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)

        while True:  #168 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #168 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
            if not _coconut_match_check_2:  #173 (line in Coconut source)
                if _coconut_match_args_len == 2:  #173 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #173 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _Nope):  #173 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Nope and _coconut.len(_coconut_match_temp_17) == 0 else _coconut_match_data_fields(_coconut_match_temp_17, _Nope, '_Nope', 0)  #173 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #173 (line in Coconut source)
                            if not _coconut_match_kwargs:  #173 (line in Coconut source)
                                _coconut_match_check_2 = True  #173 (line in Coconut source)
                if _coconut_match_check_2:  #173 (line in Coconut source)

                    return _coconut_tail_call_of(Left)([])  #173 (line in Coconut source)

            if not _coconut_match_check_2:  #174 (line in Coconut source)
                if _coconut_match_args_len == 2:  #174 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  #174 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, _Done):  #174 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Done and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, _Done, '_Done', 1)  #174 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #174 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_20[0]  #174 (line in Coconut source)
                            if not _coconut_match_kwargs:  #174 (line in Coconut source)
                                _coconut_match_check_2 = True  #174 (line in Coconut source)
                if _coconut_match_check_2:  #174 (line in Coconut source)
                    x = _coconut_match_set_name_x  #174 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(x)  #174 (line in Coconut source)

            if not _coconut_match_check_2:  #175 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_args[0]  #175 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #175 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, _One):  #175 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is _One and _coconut.len(_coconut_match_temp_21) == 1 else _coconut_match_data_fields(_coconut_match_temp_21, _One, '_One', 1)  #175 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #175 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_22[0]  #175 (line in Coconut source)
                            if not _coconut_match_kwargs:  #175 (line in Coconut source)
                                _coconut_match_check_2 = True  #175 (line in Coconut source)
                if _coconut_match_check_2:  #175 (line in Coconut source)
                    env = _coconut_match_set_name_env  #175 (line in Coconut source)
                    v = _coconut_match_set_name_v  #175 (line in Coconut source)

                    return _coconut_tail_call_of(_lookup)(v, env.get(v.varName))  #175 (line in Coconut source)

            if not _coconut_match_check_2:  #176 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #176 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_args[0]  #176 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1]  #176 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, _Ap):  #176 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is _Ap and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, _Ap, '_Ap', 2)  #176 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #176 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_24[0]  #176 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_24[1]  #176 (line in Coconut source)
                            if not _coconut_match_kwargs:  #176 (line in Coconut source)
                                _coconut_match_check_2 = True  #176 (line in Coconut source)
                if _coconut_match_check_2:  #176 (line in Coconut source)
                    env = _coconut_match_set_name_env  #176 (line in Coconut source)
                    f = _coconut_match_set_name_f  #176 (line in Coconut source)
                    x = _coconut_match_set_name_x  #176 (line in Coconut source)

                    return _coconut_tail_call_of(_both)(_run(env, f), _run(env, x))  #176 (line in Coconut source)

            if not _coconut_match_check_2:  #177 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #177 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_args[0]  #177 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1]  #177 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, _Unless):  #177 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is _Unless and _coconut.len(_coconut_match_temp_25) == 2 else _coconut_match_data_fields(_coconut_match_temp_25, _Unless, '_Unless', 2)  #177 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #177 (line in Coconut source)
                            _coconut_match_set_name_p = _coconut_match_temp_26[0]  #177 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_26[1]  #177 (line in Coconut source)
                            if not _coconut_match_kwargs:  #177 (line in Coconut source)
                                _coconut_match_check_2 = True  #177 (line in Coconut source)
                if _coconut_match_check_2:  #177 (line in Coconut source)
                    env = _coconut_match_set_name_env  #177 (line in Coconut source)
                    p = _coconut_match_set_name_p  #177 (line in Coconut source)
                    x = _coconut_match_set_name_x  #177 (line in Coconut source)

                    if any((v.varName in env for v in _variables(p))):  #178 (line in Coconut source)
                        try:  #178 (line in Coconut source)
                            _coconut_tre_check_0 = _run is _coconut_recursive_func_1  #178 (line in Coconut source)
                        except _coconut.NameError:  #178 (line in Coconut source)
                            _coconut_tre_check_0 = False  #178 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #178 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (env, p,), {}  #178 (line in Coconut source)
                            continue  #178 (line in Coconut source)
                        else:  #178 (line in Coconut source)
                            return _coconut_tail_call_of(_run)(env, p)  #178 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(x)  #178 (line in Coconut source)

            if not _coconut_match_check_2:  #179 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("env" not in _coconut_match_kwargs):  #179 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_args[0]  #179 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1]  #179 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, _Or):  #179 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is _Or and _coconut.len(_coconut_match_temp_27) == 2 else _coconut_match_data_fields(_coconut_match_temp_27, _Or, '_Or', 2)  #179 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #179 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_28[0]  #179 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_28[1]  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_2 = True  #179 (line in Coconut source)
                if _coconut_match_check_2:  #179 (line in Coconut source)
                    env = _coconut_match_set_name_env  #179 (line in Coconut source)
                    a = _coconut_match_set_name_a  #179 (line in Coconut source)
                    b = _coconut_match_set_name_b  #179 (line in Coconut source)

                    first = _run(env, a)  #180 (line in Coconut source)
                    if (isinstance)(first, Right):  #181 (line in Coconut source)
                        return first  #182 (line in Coconut source)
                    second = _run(env, b)  #183 (line in Coconut source)
                    return second if (isinstance)(second, Right) else first  #184 (line in Coconut source)



            if _coconut_match_check_2 is False:  #168 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _run', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)
            return None  #168 (line in Coconut source)

    _coconut_recursive_func_1 = _run  #168 (line in Coconut source)



if TYPE_CHECKING:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def _lookup(v: _Var[T.Any], text: _coconut.typing.Optional[str]) -> Either[T.List[(_coconut.typing.Tuple[str, T.Any])], T.Any]:  #187 (line in Coconut source)

        if text is None:  #189 (line in Coconut source)
            return maybe(Left([(v.varName, UnsetError()),]), Right, v.varDef)  #189 (line in Coconut source)
        return either(lambda err: Left([(v.varName, err),]), Right, v.varReader(text))  #190 (line in Coconut source)


else:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    @_coconut_match_params('0 v, text', {"v": '_Var[T.Any]', "text": '_coconut.typing.Optional[str]', "return": 'Either[T.List[(_coconut.typing.Tuple[str, T.Any])], T.Any]'})  #187 (line in Coconut source)
    def _lookup(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #187 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
        if not _coconut_match_check_3:  #189 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("v" not in _coconut_match_kwargs):  #189 (line in Coconut source)
                if _coconut_match_args[1] is None:  #189 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_args[0]  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_3 = True  #189 (line in Coconut source)
            if _coconut_match_check_3:  #189 (line in Coconut source)
                v = _coconut_match_set_name_v  #189 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(Left([(v.varName, UnsetError()),]), Right, v.varDef)  #189 (line in Coconut source)

        if not _coconut_match_check_3:  #190 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("v" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("text" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("v")  #190 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("text")  #190 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_29  #190 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_30  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_3 = True  #190 (line in Coconut source)
            if _coconut_match_check_3:  #190 (line in Coconut source)
                v = _coconut_match_set_name_v  #190 (line in Coconut source)
                text = _coconut_match_set_name_text  #190 (line in Coconut source)

                return _coconut_tail_call_of(either)(lambda err: Left([(v.varName, err),]), Right, v.varReader(text))  #190 (line in Coconut source)



        if _coconut_match_check_3 is False:  #187 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lookup', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)




if TYPE_CHECKING:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    def _both(func: Either[T.List[(_coconut.typing.Tuple[str, T.Any])], T.Any], arg: Either[T.List[(_coconut.typing.Tuple[str, T.Any])], T.Any]) -> Either[T.List[(_coconut.typing.Tuple[str, T.Any])], T.Any]:  #193 (line in Coconut source)
        """What a function gives, or everything that's wrong."""  #193 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        _coconut_case_item_0 = func  #199 (line in Coconut source)
        _coconut_case_item_1 = arg  #199 (line in Coconut source)
        if _coconut.bool():  #199 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Right)  #199 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Right)  #199 (line in Coconut source)
            f = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_0))[0]  #199 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_1))[0]  #199 (line in Coconut source)
            return Right(f(x))  #199 (line in Coconut source)
        _coconut_case_item_2 = func  #200 (line in Coconut source)
        _coconut_case_item_3 = arg  #200 (line in Coconut source)
        if _coconut.bool():  #200 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Left)  #200 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Left)  #200 (line in Coconut source)
            errs = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_2))[0]  #200 (line in Coconut source)
            more = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_3))[0]  #200 (line in Coconut source)
            return Left(errs + more)  #200 (line in Coconut source)
        if _coconut.isinstance(func, Left):  #201 (line in Coconut source)
            _coconut_case_failed_0 = _coconut_sentinel  #201 (line in Coconut source)
            return _coconut_case_failed_0  #201 (line in Coconut source)
        _coconut_case_failed_1 = _coconut_sentinel  #202 (line in Coconut source)
        return _coconut_case_failed_1  #202 (line in Coconut source)


else:  #193 (line in Coconut source)
    @_coconut_tco  #193 (line in Coconut source)
    @_coconut_match_params('2 func, arg', {"func": 'Either[T.List[(_coconut.typing.Tuple[str, T.Any])], T.Any]', "arg": 'Either[T.List[(_coconut.typing.Tuple[str, T.Any])], T.Any]', "return": 'Either[T.List[(_coconut.typing.Tuple[str, T.Any])], T.Any]'})  #193 (line in Coconut source)
    def _both(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)
        """What a function gives, or everything that's wrong."""  #193 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
        if not TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_sentinel  #193 (line in Coconut source)
        if not _coconut_match_check_4:  #199 (line in Coconut source)
            if _coconut_match_args_len == 2:  #199 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #199 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_32, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))) and (_coconut.isinstance(_coconut_match_temp_33, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #199 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, Right, 'Right', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, Right, 'Right', 1)  # type: _coconut_matched_fields  #199 (line in Coconut source)
                    if (_coconut_match_temp_34 is not None) and (_coconut_match_temp_35 is not None):  #199 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_34[0]  #199 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_35[0]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_4 = True  #199 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #199 (line in Coconut source)
                        _coconut_match_check_4 = None  #199 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_32, Right, 'Right', 1, ())  #199 (line in Coconut source)
            if _coconut_match_check_4:  #199 (line in Coconut source)
                f = _coconut_match_set_name_f  #199 (line in Coconut source)
                x = _coconut_match_set_name_x  #199 (line in Coconut source)

                return _coconut_tail_call_of(Right)(f(x))  #199 (line in Coconut source)

        if not _coconut_match_check_4:  #200 (line in Coconut source)
            if not TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))) if _coconut_match_args_len == 2 else False  #200 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #200 (line in Coconut source)
                if _coconut_match_args_len == 2:  #200 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #200 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1]  #200 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_36, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)))) and (_coconut.isinstance(_coconut_match_temp_37, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #200 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_36, Left, 'Left', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Left, 'Left', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                        if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_38 is not None):  #200 (line in Coconut source)
                            _coconut_match_set_name_errs = _coconut_match_temp_31[0]  #200 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_match_temp_38[0]  #200 (line in Coconut source)
                            if not _coconut_match_kwargs:  #200 (line in Coconut source)
                                _coconut_match_check_4 = True  #200 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #200 (line in Coconut source)
                            _coconut_match_check_4 = None  #200 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_36, Left, 'Left', 1, ())  #200 (line in Coconut source)
                if _coconut_match_check_4:  #200 (line in Coconut source)
                    errs = _coconut_match_set_name_errs  #200 (line in Coconut source)
                    more = _coconut_match_set_name_more  #200 (line in Coconut source)

                    return _coconut_tail_call_of(Left)(errs + more)  #200 (line in Coconut source)

        if not _coconut_match_check_4:  #201 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #201 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("failed" not in _coconut_match_kwargs):  #201 (line in Coconut source)
                    _coconut_match_set_name_failed = _coconut_match_args[0]  #201 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[0]  #201 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_39, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left))):  #201 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, Left, 'Left', 1) if TYPE_CHECKING or _coconut_match_temp_31 is not _coconut_match_temp_39 else _coconut_match_temp_39  # type: _coconut_matched_fields  #201 (line in Coconut source)
                        if _coconut_match_temp_40 is not None:  #201 (line in Coconut source)
                            if not _coconut_match_kwargs:  #201 (line in Coconut source)
                                _coconut_match_check_4 = True  #201 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #201 (line in Coconut source)
                            _coconut_match_check_4 = None  #201 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_39, Left, 'Left', 1, ())  #201 (line in Coconut source)
                if _coconut_match_check_4:  #201 (line in Coconut source)
                    failed = _coconut_match_set_name_failed  #201 (line in Coconut source)

                    return failed  #201 (line in Coconut source)

        if not _coconut_match_check_4:  #202 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("failed" in _coconut_match_kwargs)):  #202 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("failed")  #202 (line in Coconut source)
                _coconut_match_set_name_failed = _coconut_match_temp_41  #202 (line in Coconut source)
                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                    _coconut_match_check_4 = True  #202 (line in Coconut source)
            if _coconut_match_check_4:  #202 (line in Coconut source)
                failed = _coconut_match_set_name_failed  #202 (line in Coconut source)

                return failed  #202 (line in Coconut source)



        if not _coconut_match_check_4:  #193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _both', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #193 (line in Coconut source)




_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def parsePure(  #205 (line in Coconut source)
    p: Parser[_coconut_typevar_A_6],  #206 (line in Coconut source)
    env: _coconut.typing.Union[T.Mapping[str, str], _coconut.typing.Iterable[(_coconut.typing.Tuple[str, str])]]  #207 (line in Coconut source)
    ) -> Either[T.List[(_coconut.typing.Tuple[str, T.Any])], _coconut_typevar_A_6]:  #208 (line in Coconut source)
    """
    parsePure :: AsUnset e => Parser e a -> [(String, String)] -> Either [(String, e)] a
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(_run)(dict(env), p)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsePure)  #205 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #215 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #215 (line in Coconut source)

@_coconut_tco  #223 (line in Coconut source)
def parseOr(  #215 (line in Coconut source)
    onFailure: _coconut.typing.Callable[[str], IO[_coconut_typevar_B_2]],  #216 (line in Coconut source)
    mod: _coconut.typing.Callable[[Info], Info],  #217 (line in Coconut source)
    p: Parser[_coconut_typevar_A_7]  #218 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_B_2, _coconut_typevar_A_7]]:  #219 (line in Coconut source)
    """
    parseOr :: (String -> IO a) -> (Info Error -> Info e) -> Parser e b -> IO (Either a b)
    -- parse, with something else to do with the help if it fails
    """  #223 (line in Coconut source)
    _coconut_where_secrets_0 = sorted({v.varName for v in _variables(p) if v.varSensitive})  #225 (line in Coconut source)

    if TYPE_CHECKING:  #227 (line in Coconut source)
        @_coconut_tco  #227 (line in Coconut source)
        def _coconut_where__after_0(result: T.Any) -> IO[Either[_coconut_typevar_B_2, _coconut_typevar_A_7]]:  #227 (line in Coconut source)

            _coconut_case_fields_3 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
            if _coconut.isinstance(result, Left):  #229 (line in Coconut source)
                errs = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #229 (line in Coconut source)
                return onFailure(_help_info(mod(_default_info), p, errs)).__fmap__(Left)  #230 (line in Coconut source)
            return (  #231 (line in Coconut source)
                ((asTypeOf)(mapM_(unsetEnv, _coconut_where_secrets_0), IO.__pure__(()))).__fmap__(  #232 (line in Coconut source)
                    const(result)))  #233 (line in Coconut source)


    else:  #227 (line in Coconut source)
        @_coconut_tco  #227 (line in Coconut source)
        @_coconut_match_params('0 result', {"result": 'T.Any', "return": 'IO[Either[_coconut_typevar_B_2, _coconut_typevar_A_7]]'}, closure={"T": lambda: T, "IO": lambda: IO, "Either": lambda: Either, "_coconut_typevar_B_2": lambda: _coconut_typevar_B_2, "_coconut_typevar_A_7": lambda: _coconut_typevar_A_7})  #227 (line in Coconut source)
        def _coconut_where__after_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #227 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
            if not _coconut_match_check_5:  #229 (line in Coconut source)
                if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[0]  #229 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #229 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, Left, 'Left', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #229 (line in Coconut source)
                            _coconut_match_set_name_errs = _coconut_match_temp_43[0]  #229 (line in Coconut source)
                            if not _coconut_match_kwargs:  #229 (line in Coconut source)
                                _coconut_match_check_5 = True  #229 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #229 (line in Coconut source)
                            _coconut_match_check_5 = None  #229 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_42, Left, 'Left', 1, ())  #229 (line in Coconut source)
                if _coconut_match_check_5:  #229 (line in Coconut source)
                    errs = _coconut_match_set_name_errs  #229 (line in Coconut source)

                    return _coconut_tail_call_of(onFailure(_help_info(mod(_default_info), p, errs)).__fmap__)(Left)  #230 (line in Coconut source)

            if not _coconut_match_check_5:  #231 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("result" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result")  #231 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_44  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_5 = True  #231 (line in Coconut source)
                if _coconut_match_check_5:  #231 (line in Coconut source)
                    result = _coconut_match_set_name_result  #231 (line in Coconut source)

                    return _coconut_tail_call_of(((asTypeOf)(mapM_(unsetEnv, _coconut_where_secrets_0), IO.__pure__(()))).__fmap__)(  #232 (line in Coconut source)
                            const(result))  #233 (line in Coconut source)



            if not _coconut_match_check_5:  #227 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _after', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_1)  #227 (line in Coconut source)




    return _coconut_tail_call_of(getEnvironment.__bind__)(lambda env: _coconut_where__after_0(parsePure(p, env)))  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseOr)  #215 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #238 (line in Coconut source)

@_coconut_tco  #242 (line in Coconut source)
def parse(mod: _coconut.typing.Callable[[Info], Info], p: Parser[_coconut_typevar_A_8]) -> IO[_coconut_typevar_A_8]:  #238 (line in Coconut source)
    """
    parse :: AsUnset e => (Info Error -> Info e) -> Parser e a -> IO a
    -- prints the help to stderr and exits if the environment is wrong
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(parseOr(die, mod, p).__fmap__)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")))  #243 (line in Coconut source)


# Variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #238 (line in Coconut source)


class Mod(_coconut.NamedTuple("Mod", [("change", '_coconut.typing.Callable[[_Var[T.Any]], _Var[T.Any]]')])):  #249 (line in Coconut source)
    """
    newtype Mod t a
    -- something else about a variable; the last one wins, if they disagree
    """  #253 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('change',)  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        change: _coconut.typing.Callable[[_Var[T.Any]], _Var[T.Any]]  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (change,) = _coconut.data_field_getters(1)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)

    def __mappend__(self, other: Mod) -> Mod:  #254 (line in Coconut source)
        return Mod(_coconut_base_compose(self.change, (other.change, 0, False)))  #254 (line in Coconut source)


    @staticmethod  #256 (line in Coconut source)
    def __mempty__() -> Mod:  #257 (line in Coconut source)
        return Mod(ident)  #257 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('change',))  #257 (line in Coconut source)

def _with(mod: T.Any, v: _Var[T.Any]) -> Parser[T.Any]:  #260 (line in Coconut source)
    return _One(((asTypeOf)(mod, Mod(ident))).change(v))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #260 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #264 (line in Coconut source)

@_coconut_tco  #267 (line in Coconut source)
def var(reader: Reader[_coconut_typevar_A_9], name: str, mod: Mod=mempty) -> Parser[_coconut_typevar_A_9]:  #264 (line in Coconut source)
    """
    var :: AsUnset e => Reader e a -> String -> Mod Var a -> Parser e a
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(_with)(mod, _Var(name, reader))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(var)  #264 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def flag(default: _coconut_typevar_A_10, active: _coconut_typevar_A_10, name: str, mod: Mod=mempty) -> Parser[_coconut_typevar_A_10]:  #271 (line in Coconut source)
    """
    flag :: a -> a -> String -> Mod Flag a -> Parser e a
    -- active if the variable isn't empty, and default if it is, or isn't set
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_with)(  #276 (line in Coconut source)
        mod,  #277 (line in Coconut source)
        _Var(name, (lambda s: Right(active if s else default)), varDef=Just(default)))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flag)  #271 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def switch(name: str, mod: Mod=mempty) -> Parser[bool]:  #282 (line in Coconut source)
    """
    switch :: String -> Mod Flag Bool -> Parser e Bool
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(flag)(False, True, name, mod)  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(switch)  #282 (line in Coconut source)


def def_(x: T.Any) -> Mod:  #289 (line in Coconut source)
    """
    def :: a -> Mod Var a
    -- what a variable that isn't set is
    """  #293 (line in Coconut source)
    return Mod(_coconut.operator.methodcaller("_replace", varDef=Just(x)))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(def_)  #289 (line in Coconut source)


def helpDef(func: _coconut.typing.Callable[[T.Any], str]) -> Mod:  #297 (line in Coconut source)
    """
    helpDef :: (a -> String) -> Mod Var a
    -- how to show the default in the help
    """  #301 (line in Coconut source)
    return Mod(_coconut.operator.methodcaller("_replace", varHelpDef=Just(func)))  #302 (line in Coconut source)


#: showDef :: Show a => Mod Var a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(helpDef)  #297 (line in Coconut source)


showDef: Mod = helpDef(show)  #306 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #306 (line in Coconut source)


def help(text: str) -> Mod:  #309 (line in Coconut source)
    """
    help :: HasHelp t => String -> Mod t a
    """  #312 (line in Coconut source)
    return Mod(_coconut.operator.methodcaller("_replace", varHelp=Just(text)))  #313 (line in Coconut source)


# Readers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(help)  #309 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #319 (line in Coconut source)

def eitherReader(func: _coconut.typing.Callable[[str], Either[str, _coconut_typevar_A_11]]) -> Reader[_coconut_typevar_A_11]:  #319 (line in Coconut source)
    """
    eitherReader :: AsUnread e => (String -> Either String a) -> Reader e a
    """  #322 (line in Coconut source)
    return lambda s: either(lambda msg: Left(UnreadError(f"{msg}: {show(s)}")), Right, func(s))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eitherReader)  #319 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def str_(s: str) -> Either[T.Any, str]:  #326 (line in Coconut source)
    """
    str :: IsString s => Reader e s
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(Right)(s)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(str_)  #326 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def nonempty(s: str) -> Either[T.Any, str]:  #333 (line in Coconut source)
    """
    nonempty :: (AsEmpty e, IsString s) => Reader e s
    """  #336 (line in Coconut source)
    if s:  #337 (line in Coconut source)
        return _coconut_tail_call_of(Right)(s)  #337 (line in Coconut source)
    return _coconut_tail_call_of(Left)(EmptyError())  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonempty)  #333 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #340 (line in Coconut source)

def auto(tp: TypeForm[_coconut_typevar_A_12]) -> Reader[_coconut_typevar_A_12]:  #340 (line in Coconut source)
    """
    auto :: (AsUnread e, Read a) => Reader e a
    -- anything that can be read, given its type
    """  #344 (line in Coconut source)
    return lambda s: maybe(Left(UnreadError(show(s))), Right, readMaybe(s, tp))  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(auto)  #340 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def char(s: str) -> Either[T.Any, str]:  #348 (line in Coconut source)
    """
    char :: AsUnread e => Reader e Char
    """  #351 (line in Coconut source)
    if len(s) == 1:  #352 (line in Coconut source)
        return _coconut_tail_call_of(Right)(s)  #352 (line in Coconut source)
    return _coconut_tail_call_of(Left)(UnreadError("must be a one-character string"))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char)  #348 (line in Coconut source)


def splitOn(sep: str) -> Reader[T.List[str]]:  #355 (line in Coconut source)
    """
    splitOn :: Char -> Reader e [String]
    """  #358 (line in Coconut source)
    return lambda s: Right(s.split(sep) if s else [])  #359 (line in Coconut source)


# Help:


#: type ErrorHandler e = String -> e -> Maybe String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOn)  #355 (line in Coconut source)


if TYPE_CHECKING:  #366 (line in Coconut source)
    ErrorHandler = _coconut.TypeAliasType("ErrorHandler", '_coconut.typing.Callable[[str, T.Any], Maybe[str]]')  # type: _coconut.typing.TypeAlias  #366 (line in Coconut source)
else:  #366 (line in Coconut source)
    ErrorHandler = _coconut_type_alias('ErrorHandler', '_coconut.typing.Callable[[str, T.Any], Maybe[str]]', _coconut.globals())  #366 (line in Coconut source)



if TYPE_CHECKING:  #369 (line in Coconut source)
    @_coconut_tco  #369 (line in Coconut source)
    def defaultErrorHandler(name: str, err: T.Any) -> Maybe[str]:  #369 (line in Coconut source)
        """
    defaultErrorHandler :: (AsUnset e, AsEmpty e, AsUnread e) => ErrorHandler e
    -- (an error of another type is shown, which in Haskell is left out)
    """  #369 (line in Coconut source)

        if _coconut.isinstance(err, UnsetError):  #375 (line in Coconut source)
            return Just(f"  {name} is unset")  #375 (line in Coconut source)
        if _coconut.isinstance(err, EmptyError):  #376 (line in Coconut source)
            return Just(f"  {name} is empty")  #376 (line in Coconut source)
        if _coconut.isinstance(err, UnreadError):  #377 (line in Coconut source)
            msg = err.message  #377 (line in Coconut source)
            return Just(  #377 (line in Coconut source)
                f"  {name} has value {msg} that cannot be parsed")  #378 (line in Coconut source)
        return Just(f"  {name}: {show(err)}")  #380 (line in Coconut source)


else:  #369 (line in Coconut source)
    @_coconut_tco  #369 (line in Coconut source)
    @_coconut_match_params('0 name, err', {"name": 'str', "err": 'T.Any', "return": 'Maybe[str]'})  #369 (line in Coconut source)
    def defaultErrorHandler(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #369 (line in Coconut source)
        """
    defaultErrorHandler :: (AsUnset e, AsEmpty e, AsUnread e) => ErrorHandler e
    -- (an error of another type is shown, which in Haskell is left out)
    """  #369 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #369 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #369 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #369 (line in Coconut source)
        if not _coconut_match_check_6:  #375 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #375 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #375 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1]  #375 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, UnsetError):  #375 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_temp_45 if _coconut_type(_coconut_match_temp_45) is UnsetError and _coconut.len(_coconut_match_temp_45) == 0 else _coconut_match_data_fields(_coconut_match_temp_45, UnsetError, 'UnsetError', 0)  #375 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #375 (line in Coconut source)
                        if not _coconut_match_kwargs:  #375 (line in Coconut source)
                            _coconut_match_check_6 = True  #375 (line in Coconut source)
            if _coconut_match_check_6:  #375 (line in Coconut source)
                name = _coconut_match_set_name_name  #375 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f"  {name} is unset")  #375 (line in Coconut source)

        if not _coconut_match_check_6:  #376 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #376 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #376 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1]  #376 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, EmptyError):  #376 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_temp_47 if _coconut_type(_coconut_match_temp_47) is EmptyError and _coconut.len(_coconut_match_temp_47) == 0 else _coconut_match_data_fields(_coconut_match_temp_47, EmptyError, 'EmptyError', 0)  #376 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #376 (line in Coconut source)
                        if not _coconut_match_kwargs:  #376 (line in Coconut source)
                            _coconut_match_check_6 = True  #376 (line in Coconut source)
            if _coconut_match_check_6:  #376 (line in Coconut source)
                name = _coconut_match_set_name_name  #376 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f"  {name} is empty")  #376 (line in Coconut source)

        if not _coconut_match_check_6:  #377 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #377 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #377 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #377 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, UnreadError):  #377 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_temp_49 if _coconut_type(_coconut_match_temp_49) is UnreadError and _coconut.len(_coconut_match_temp_49) == 1 else _coconut_match_data_fields(_coconut_match_temp_49, UnreadError, 'UnreadError', 1)  #377 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #377 (line in Coconut source)
                        _coconut_match_set_name_msg = _coconut_match_temp_50[0]  #377 (line in Coconut source)
                        if not _coconut_match_kwargs:  #377 (line in Coconut source)
                            _coconut_match_check_6 = True  #377 (line in Coconut source)
            if _coconut_match_check_6:  #377 (line in Coconut source)
                name = _coconut_match_set_name_name  #377 (line in Coconut source)
                msg = _coconut_match_set_name_msg  #377 (line in Coconut source)

                return _coconut_tail_call_of(Just)(  #377 (line in Coconut source)
                    f"  {name} has value {msg} that cannot be parsed")  #378 (line in Coconut source)

        if not _coconut_match_check_6:  #380 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("err" in _coconut_match_kwargs)):  #380 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #380 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("err")  #380 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_51  #380 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_52  #380 (line in Coconut source)
                if not _coconut_match_kwargs:  #380 (line in Coconut source)
                    _coconut_match_check_6 = True  #380 (line in Coconut source)
            if _coconut_match_check_6:  #380 (line in Coconut source)
                name = _coconut_match_set_name_name  #380 (line in Coconut source)
                err = _coconut_match_set_name_err  #380 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f"  {name}: {show(err)}")  #380 (line in Coconut source)



        if _coconut_match_check_6 is False:  #369 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def defaultErrorHandler', _coconut_match_args, _coconut_match_kwargs)  #369 (line in Coconut source)




class Info(_coconut.NamedTuple("Info", [("infoHeader", 'Maybe[str]'), ("infoDesc", 'Maybe[str]'), ("infoFooter", 'Maybe[str]'), ("infoHandleError", 'ErrorHandler'), ("infoWidthMax", 'int')])):  #383 (line in Coconut source)
    """
    data Info e
    -- what goes around the help, changed by header, desc, footer, widthMax,
    --  and handleError, which .. or ..> combine
    """  #394 (line in Coconut source)


    __slots__ = ()  #383 (line in Coconut source)
    _coconut_is_data = True  #383 (line in Coconut source)
    __match_args__ = ('infoHeader', 'infoDesc', 'infoFooter', 'infoHandleError', 'infoWidthMax')  #383 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #383 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #383 (line in Coconut source)
    def __eq__(self, other):  #383 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #383 (line in Coconut source)
    def __hash__(self):  #383 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #383 (line in Coconut source)
    if not TYPE_CHECKING:  #383 (line in Coconut source)
        infoHeader: Maybe[str]  #383 (line in Coconut source)
        infoDesc: Maybe[str]  #383 (line in Coconut source)
        infoFooter: Maybe[str]  #383 (line in Coconut source)
        infoHandleError: ErrorHandler  #383 (line in Coconut source)
        infoWidthMax: int  #383 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #383 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #383 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #383 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #383 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #383 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (infoHeader, infoDesc, infoFooter, infoHandleError, infoWidthMax,) = _coconut.data_field_getters(5)  #383 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #383 (line in Coconut source)
    def __new__(cls,  #383 (line in Coconut source)
        infoHeader: Maybe[str]=nothing,  #384 (line in Coconut source)
        infoDesc: Maybe[str]=nothing,  #385 (line in Coconut source)
        infoFooter: Maybe[str]=nothing,  #386 (line in Coconut source)
        infoHandleError: ErrorHandler=defaultErrorHandler,  #387 (line in Coconut source)
        infoWidthMax: int=80):  #388 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (infoHeader, infoDesc, infoFooter, infoHandleError, infoWidthMax))  #383 (line in Coconut source)
    if not TYPE_CHECKING:  #383 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #383 (line in Coconut source)
        _field_defaults = {"infoHeader": __new__.__defaults__[0], "infoDesc": __new__.__defaults__[1], "infoFooter": __new__.__defaults__[2], "infoHandleError": __new__.__defaults__[3], "infoWidthMax": __new__.__defaults__[4]}  #383 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('infoHeader', 'infoDesc', 'infoFooter', 'infoHandleError', 'infoWidthMax'))  #383 (line in Coconut source)

_default_info = Info()  #397 (line in Coconut source)


def header(text: str) -> _coconut.typing.Callable[[Info], Info]:  #400 (line in Coconut source)
    """
    header :: String -> Info e -> Info e
    -- usually the program's name and version
    """  #404 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", infoHeader=Just(text))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #400 (line in Coconut source)


def desc(text: str) -> _coconut.typing.Callable[[Info], Info]:  #408 (line in Coconut source)
    """
    desc :: String -> Info e -> Info e
    """  #411 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", infoDesc=Just(text))  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(desc)  #408 (line in Coconut source)


def footer(text: str) -> _coconut.typing.Callable[[Info], Info]:  #415 (line in Coconut source)
    """
    footer :: String -> Info e -> Info e
    """  #418 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", infoFooter=Just(text))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(footer)  #415 (line in Coconut source)


def widthMax(n: int) -> _coconut.typing.Callable[[Info], Info]:  #422 (line in Coconut source)
    """
    widthMax :: Int -> Info e -> Info e
    -- how wide the help can be, which is at least 26
    """  #426 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", infoWidthMax=max(26, n))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(widthMax)  #422 (line in Coconut source)


def handleError(handler: ErrorHandler) -> _coconut.typing.Callable[[Info], Info]:  #430 (line in Coconut source)
    """
    handleError :: ErrorHandler e -> Info x -> Info e
    -- what to say about an error, given the variable's name; Nothing leaves it out
    """  #434 (line in Coconut source)
    return _coconut.operator.methodcaller("_replace", infoHandleError=handler)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleError)  #430 (line in Coconut source)


if TYPE_CHECKING:  #438 (line in Coconut source)
    @_coconut_tco  #438 (line in Coconut source)
    def _wrapped(n: int, line: T.Tuple[str, ...], size: int, words: T.List[str]) -> T.List[str]:  #438 (line in Coconut source)
        """Words in lines of up to n columns, not counting the spaces, as Haskell does."""  #438 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((words,)))  #441 (line in Coconut source)
        if _coconut.isinstance(words, _coconut.abc.Sequence) and _coconut.len(words) == 0:  #441 (line in Coconut source)
            return [" ".join(line),] if line else []  #441 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((words,)))  #442 (line in Coconut source)
        _coconut_case_item_4 = words  #442 (line in Coconut source)
        if _coconut.bool():  #442 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #442 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) >= 1  #442 (line in Coconut source)
            _coconut_case_w_0 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #442 (line in Coconut source)
            _coconut_case_ws_0 = _coconut.list(_coconut_case_item_4)[1:]  #442 (line in Coconut source)
            if size + len(_coconut_case_w_0) < n:  #442 (line in Coconut source)
                return _wrapped(n, (*line, _coconut_case_w_0), size + len(_coconut_case_w_0), _coconut_case_ws_0)  #443 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((words,)))  #444 (line in Coconut source)
        _coconut_case_item_5 = words  #444 (line in Coconut source)
        if _coconut.bool():  #444 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #444 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) >= 1  #444 (line in Coconut source)
            _coconut_case_w_1 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #444 (line in Coconut source)
            _coconut_case_ws_1 = _coconut.list(_coconut_case_item_5)[1:]  #444 (line in Coconut source)
            if len(_coconut_case_w_1) > n:  #444 (line in Coconut source)
                return _wrapped(n, line, 0, []) + [_coconut_case_w_1[:n],] + _wrapped(n, (), 0, [_coconut_case_w_1[n:], *_coconut_case_ws_1])  #445 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((words,)))  #446 (line in Coconut source)
        if _coconut.isinstance(words, _coconut.abc.Sequence) and _coconut.len(words) >= 1:  #446 (line in Coconut source)
            _coconut_case_w_2 = words[0]  # pyright: ignore[reportGeneralTypeIssues]  #446 (line in Coconut source)
            _coconut_case_ws_2 = _coconut.list(words)[1:]  #446 (line in Coconut source)
            return _wrapped(n, line, 0, []) + _wrapped(n, (_coconut_case_w_2,), len(_coconut_case_w_2), _coconut_case_ws_2)  #447 (line in Coconut source)


        raise _coconut.NotImplementedError  #438 (line in Coconut source)
else:  #438 (line in Coconut source)
    @_coconut_tco  #438 (line in Coconut source)
    @_coconut_match_params('4 n, line, size, words', {"n": 'int', "line": 'T.Tuple[str, ...]', "size": 'int', "words": 'T.List[str]', "return": 'T.List[str]'})  #438 (line in Coconut source)
    def _wrapped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #438 (line in Coconut source)
        """Words in lines of up to n columns, not counting the spaces, as Haskell does."""  #438 (line in Coconut source)
        while True:  #438 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #438 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #438 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #438 (line in Coconut source)
            if not _coconut_match_check_7:  #441 (line in Coconut source)
                if not TYPE_CHECKING:  #441 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #441 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #441 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("line" not in _coconut_match_kwargs):  #441 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_args[1]  #441 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_args[3]  #441 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_53, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_53) == 0):  #441 (line in Coconut source)
                            if not _coconut_match_kwargs:  #441 (line in Coconut source)
                                _coconut_match_check_7 = True  #441 (line in Coconut source)
                    if _coconut_match_check_7:  #441 (line in Coconut source)
                        line = _coconut_match_set_name_line  #441 (line in Coconut source)
                        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types)):  #441 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, line, _, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #441 (line in Coconut source)

                        return [" ".join(line),] if line else []  #441 (line in Coconut source)

            if not _coconut_match_check_7:  #442 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #442 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("n" not in _coconut_match_kwargs) and ("line" not in _coconut_match_kwargs) and ("size" not in _coconut_match_kwargs):  #442 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_args[0]  #442 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_args[1]  #442 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_args[2]  #442 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_args[3]  #442 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_54, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_54) >= 1):  #442 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_54[0]  #442 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut.list(_coconut_match_temp_54)[1:]  #442 (line in Coconut source)
                            _coconut_match_set_name_ws = _coconut_match_temp_55  #442 (line in Coconut source)
                            if not _coconut_match_kwargs:  #442 (line in Coconut source)
                                _coconut_match_check_7 = True  #442 (line in Coconut source)
                    if _coconut_match_check_7:  #442 (line in Coconut source)
                        n = _coconut_match_set_name_n  #442 (line in Coconut source)
                        line = _coconut_match_set_name_line  #442 (line in Coconut source)
                        size = _coconut_match_set_name_size  #442 (line in Coconut source)
                        w = _coconut_match_set_name_w  #442 (line in Coconut source)
                        ws = _coconut_match_set_name_ws  #442 (line in Coconut source)
                        if size + len(w) < n:  #442 (line in Coconut source)
                            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types)):  #442 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(n, line, size, [w] + ws if size + len(w) < n)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)

                            try:  #443 (line in Coconut source)
                                _coconut_tre_check_0 = _wrapped is _coconut_recursive_func_2  #443 (line in Coconut source)
                            except _coconut.NameError:  #443 (line in Coconut source)
                                _coconut_tre_check_0 = False  #443 (line in Coconut source)
                            if not TYPE_CHECKING and _coconut_tre_check_0:  #443 (line in Coconut source)
                                (_coconut_match_args, _coconut_match_kwargs,) = (n, (*line, w), size + len(w), ws,), {}  #443 (line in Coconut source)
                                continue  #443 (line in Coconut source)
                            else:  #443 (line in Coconut source)
                                return _coconut_tail_call_of(_wrapped)(n, (*line, w), size + len(w), ws)  #443 (line in Coconut source)

                        else:  #442 (line in Coconut source)
                            _coconut_match_check_7 = False  #442 (line in Coconut source)
                            if not TYPE_CHECKING:  #442 (line in Coconut source)
                                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #442 (line in Coconut source)

            if not _coconut_match_check_7:  #444 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #444 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("n" not in _coconut_match_kwargs) and ("line" not in _coconut_match_kwargs):  #444 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_args[0]  #444 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_args[1]  #444 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_args[3]  #444 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list) or _coconut.isinstance(_coconut_match_temp_56, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_56, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_56) >= 1):  #444 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_56[0]  #444 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut.list(_coconut_match_temp_56)[1:]  #444 (line in Coconut source)
                            _coconut_match_set_name_ws = _coconut_match_temp_57  #444 (line in Coconut source)
                            if not _coconut_match_kwargs:  #444 (line in Coconut source)
                                _coconut_match_check_7 = True  #444 (line in Coconut source)
                    if _coconut_match_check_7:  #444 (line in Coconut source)
                        n = _coconut_match_set_name_n  #444 (line in Coconut source)
                        line = _coconut_match_set_name_line  #444 (line in Coconut source)
                        w = _coconut_match_set_name_w  #444 (line in Coconut source)
                        ws = _coconut_match_set_name_ws  #444 (line in Coconut source)
                        if len(w) > n:  #444 (line in Coconut source)
                            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_56, _coconut.str_like_types)):  #444 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(n, line, _, [w] + ws if len(w) > n)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #444 (line in Coconut source)

                            return _wrapped(n, line, 0, []) + [w[:n],] + _wrapped(n, (), 0, [w[n:], *ws])  #445 (line in Coconut source)
                        else:  #444 (line in Coconut source)
                            _coconut_match_check_7 = False  #444 (line in Coconut source)
                            if not TYPE_CHECKING:  #444 (line in Coconut source)
                                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[3]) if (_coconut.isinstance(_coconut_match_args[3], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[3], _coconut.list) or _coconut.isinstance(_coconut_match_args[3], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[3], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 4 else -1  #444 (line in Coconut source)

            if not _coconut_match_check_7:  #446 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1 >= 1:  #446 (line in Coconut source)
                    if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("n" not in _coconut_match_kwargs) and ("line" not in _coconut_match_kwargs):  #446 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_args[0]  #446 (line in Coconut source)
                        _coconut_match_set_name_line = _coconut_match_args[1]  #446 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_args[3]  #446 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_58, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_58) >= 1):  #446 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_58[0]  #446 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut.list(_coconut_match_temp_58)[1:]  #446 (line in Coconut source)
                            _coconut_match_set_name_ws = _coconut_match_temp_59  #446 (line in Coconut source)
                            if not _coconut_match_kwargs:  #446 (line in Coconut source)
                                _coconut_match_check_7 = True  #446 (line in Coconut source)
                    if _coconut_match_check_7:  #446 (line in Coconut source)
                        n = _coconut_match_set_name_n  #446 (line in Coconut source)
                        line = _coconut_match_set_name_line  #446 (line in Coconut source)
                        w = _coconut_match_set_name_w  #446 (line in Coconut source)
                        ws = _coconut_match_set_name_ws  #446 (line in Coconut source)
                        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #446 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(n, line, _, [w] + ws)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #446 (line in Coconut source)

                        return _wrapped(n, line, 0, []) + _wrapped(n, (w,), len(w), ws)  #447 (line in Coconut source)



            if _coconut_match_check_7 is False:  #438 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _wrapped', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)
            return None  #438 (line in Coconut source)

    _coconut_recursive_func_2 = _wrapped  #438 (line in Coconut source)



@_coconut_tco  #450 (line in Coconut source)
def _split_words(n: int, text: str) -> T.List[str]:  #450 (line in Coconut source)
    return _coconut_tail_call_of(_wrapped)(n, (), 0, text.split())  #450 (line in Coconut source)


# where the help for each variable starts
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_words)  #450 (line in Coconut source)


_HELP_COLUMN = 25  #454 (line in Coconut source)


def _variable_help(width: int, v: _Var[T.Any]) -> T.List[str]:  #457 (line in Coconut source)
    """The lines that describe a variable."""  #458 (line in Coconut source)
    name = "  " + v.varName  #459 (line in Coconut source)
    _coconut_case_match_to_0 = v.varHelp  #460 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #461 (line in Coconut source)
    if TYPE_CHECKING:  #461 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #461 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #461 (line in Coconut source)
        _coconut_match_temp_60 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #461 (line in Coconut source)
        if _coconut_match_temp_60 is not None:  #461 (line in Coconut source)
            _coconut_case_match_check_0 = True  #461 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #461 (line in Coconut source)
        return [name,]  #462 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #463 (line in Coconut source)
        if TYPE_CHECKING:  #463 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #463 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #463 (line in Coconut source)
            text = _coconut.unmatched  #463 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #463 (line in Coconut source)
            _coconut_match_temp_61 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #463 (line in Coconut source)
            if _coconut_match_temp_61 is not None:  #463 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_61[0]  #463 (line in Coconut source)
                _coconut_case_match_check_0 = True  #463 (line in Coconut source)
        if _coconut_case_match_check_0:  #463 (line in Coconut source)
            text = _coconut_match_set_name_text  #463 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #463 (line in Coconut source)
            shown = maybe(  #464 (line in Coconut source)
                "",  #465 (line in Coconut source)
                (lambda f: maybe("", (lambda x: f" (default: {f(x)})"), v.varDef)),  #466 (line in Coconut source)
                v.varHelpDef)  #467 (line in Coconut source)
            lines = _split_words(width - _HELP_COLUMN, text + shown)  #469 (line in Coconut source)
            margin = " " * _HELP_COLUMN  #470 (line in Coconut source)
            if len(name) >= _HELP_COLUMN:  #471 (line in Coconut source)
                return [name, *map((_coconut_left_section(_coconut.operator.add, margin)), lines)]  #472 (line in Coconut source)
            return [  #473 (line in Coconut source)
                name.ljust(_HELP_COLUMN) + lines[0],  #474 (line in Coconut source)
                *map((_coconut_left_section(_coconut.operator.add, margin)), lines[1:])  #475 (line in Coconut source)
                ] if lines else [name,]  #476 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #460 (line in Coconut source)
        if TYPE_CHECKING:  #460 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #460 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #460 (line in Coconut source)
                _coconut.match_already_handled()  #460 (line in Coconut source)
            else:  #460 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #460 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #460 (line in Coconut source)
            assert not _coconut.isinstance(v.varHelp, (_coconut.unhandled_data_type(Nothing, 0)[0] or Nothing, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #460 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variable_help)  #457 (line in Coconut source)


def helpDoc(p: Parser[T.Any], width: int=80) -> str:  #479 (line in Coconut source)
    """
    helpDoc :: Parser e a -> String
    -- a list of its variables, for usage messages
    """  #483 (line in Coconut source)
    # (the first of those with the same name)
    _coconut_where_by_name_0 = {v.varName: v for v in reversed(_variables(p))}  #486 (line in Coconut source)
    _coconut_where_lines_0 = [  #487 (line in Coconut source)
        line for _, v in sorted(_coconut_where_by_name_0.items()) for line in _variable_help(width, v)]  #488 (line in Coconut source)


    return "\n".join(["Available environment variables:\n", *_coconut_where_lines_0])  #484 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(helpDoc)  #479 (line in Coconut source)


def _help_info(info: Info, p: Parser[T.Any], errs: T.List[(_coconut.typing.Tuple[str, T.Any])]) -> str:  #492 (line in Coconut source)
    wrapped = _coconut_base_compose(_coconut_partial(_split_words, info.infoWidthMax), ("\n".join, 0, False))  #493 (line in Coconut source)
    messages = [  #494 (line in Coconut source)
        info.infoHandleError(name, err) for name, err in sorted(errs, key=_coconut.operator.itemgetter((0)))]  #495 (line in Coconut source)
    return "\n\n".join([  #497 (line in Coconut source)
        *info.infoHeader,  #498 (line in Coconut source)
        *fmap(wrapped, info.infoDesc),  #499 (line in Coconut source)
        helpDoc(p, info.infoWidthMax),  #500 (line in Coconut source)
        *fmap(wrapped, info.infoFooter), *([  #501 (line in Coconut source)
                "Parsing errors:",  #504 (line in Coconut source)
                "\n".join([msg for message in messages for msg in message])]  #505 (line in Coconut source)
            if errs  #507 (line in Coconut source)
            else [])])  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_help_info)  #492 (line in Coconut source)


__all__ = [  #513 (line in Coconut source)
    "parse",  #514 (line in Coconut source)
    "parseOr",  #515 (line in Coconut source)
    "Parser",  #516 (line in Coconut source)
    "Mod",  #517 (line in Coconut source)
    "Info",  #518 (line in Coconut source)
    "header",  #519 (line in Coconut source)
    "desc",  #520 (line in Coconut source)
    "footer",  #521 (line in Coconut source)
    "widthMax",  #522 (line in Coconut source)
    "handleError",  #523 (line in Coconut source)
    "ErrorHandler",  #524 (line in Coconut source)
    "defaultErrorHandler",  #525 (line in Coconut source)
    "prefixed",  #526 (line in Coconut source)
    "var",  #527 (line in Coconut source)
    "Reader",  #528 (line in Coconut source)
    "eitherReader",  #529 (line in Coconut source)
    "str_",  #530 (line in Coconut source)
    "char",  #531 (line in Coconut source)
    "nonempty",  #532 (line in Coconut source)
    "splitOn",  #533 (line in Coconut source)
    "auto",  #534 (line in Coconut source)
    "def_",  #535 (line in Coconut source)
    "helpDef",  #536 (line in Coconut source)
    "showDef",  #537 (line in Coconut source)
    "flag",  #538 (line in Coconut source)
    "switch",  #539 (line in Coconut source)
    "help",  #540 (line in Coconut source)
    "sensitive",  #541 (line in Coconut source)
    "unlessUnset",  #542 (line in Coconut source)
    "helpDoc",  #543 (line in Coconut source)
    "Error",  #544 (line in Coconut source)
    "UnsetError",  #545 (line in Coconut source)
    "EmptyError",  #546 (line in Coconut source)
    "UnreadError",  #547 (line in Coconut source)
    "optional", "_coconut_op_U3c_U3d_U3c", "_coconut_op_U3e_U3d_U3e", "_coconut_op_U3c_U3e", "_coconut_op_U3c_U7c_U3e",  #548 (line in Coconut source)
    "asum",  #553 (line in Coconut source)
    "parsePure"]  #554 (line in Coconut source)
