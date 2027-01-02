#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x505bdaf6

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/Speculate/Args.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Speculate.Args: what Speculate looks into, and how far.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.show import show  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import error  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.Data.Express.Utils import boolTy  #9 (line in Coconut source)
from prelude.Data.Express.Utils import finalResultTy  #9 (line in Coconut source)
from prelude.Data.Express.Utils import isFunTy  #9 (line in Coconut source)
from prelude.Data.Express.Utils import typesIn  #9 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import Flag  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import flagArg  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import flagNone  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import flagReq  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import Mode  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import mode  #11 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit import processArgs  #11 (line in Coconut source)
import prelude.Test.Speculate.Testing as _Testing  #20 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.Speculate.Testing")  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Test.Speculate.Testing import *  # NOQA (re-exported)  #21 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #21 (line in Coconut source)
from prelude.Test.Speculate.CondReason import CondEquation  #22 (line in Coconut source)
from prelude.Test.Speculate.Reason import Equation  #23 (line in Coconut source)
from prelude.System.IO import IO  #24 (line in Coconut source)


class Args(_coconut.NamedTuple("Args", [("constants", '_coconut.typing.Sequence[Expr]'), ("maxSize", 'int'), ("maxTests", 'int'), ("instances", '_coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]'), ("maxSemiSize", 'int'), ("maxCondSize", 'int'), ("maxVars", 'int'), ("showConstants", 'bool'), ("showEquations", 'bool'), ("showSemiequations", 'bool'), ("showConditions", 'bool'), ("showConstantLaws", 'bool'), ("autoConstants", 'bool'), ("minTests", '_coconut.typing.Callable[[int], int]'), ("maxConstants", '_coconut.typing.Optional[int]'), ("maxDepth", '_coconut.typing.Optional[int]'), ("showCounts", 'bool'), ("showTheory", 'bool'), ("showArgs", 'bool'), ("showHelp", 'bool'), ("force", 'bool'), ("extra", '_coconut.typing.Sequence[str]'), ("exclude", '_coconut.typing.Sequence[str]'), ("onlyTypes", '_coconut.typing.Sequence[str]'), ("showClassesFor", '_coconut.typing.Sequence[int]'), ("showDot", 'bool'), ("quietDot", 'bool')])):  #27 (line in Coconut source)
    """
    data Args = Args { maxSize :: Int, … }
    -- constants are what to find laws about, and maxSize is how large the
    --  sides of an equation can be; maxSemiSize is that for inequalities, and
    --  maxCondSize for conditions (if they're not positive, they're added to
    --  maxSize). maxTests is how many tests a law takes, and minTests, a
    --  function of that, how many of them a condition has to be true in.
    --  maxVars is the number of variables of each type in inequalities and
    --  conditional equations. instances say how the values of types are
    --  compared and made, when it isn't as usual. The rest say what to show,
    --  and leave out some expressions. (Haskell's evalTimeout isn't here.)
    """  #67 (line in Coconut source)


    #: args :: Args
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('constants', 'maxSize', 'maxTests', 'instances', 'maxSemiSize', 'maxCondSize', 'maxVars', 'showConstants', 'showEquations', 'showSemiequations', 'showConditions', 'showConstantLaws', 'autoConstants', 'minTests', 'maxConstants', 'maxDepth', 'showCounts', 'showTheory', 'showArgs', 'showHelp', 'force', 'extra', 'exclude', 'onlyTypes', 'showClassesFor', 'showDot', 'quietDot')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        constants: _coconut.typing.Sequence[Expr]  #27 (line in Coconut source)
        maxSize: int  #27 (line in Coconut source)
        maxTests: int  #27 (line in Coconut source)
        instances: _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]  #27 (line in Coconut source)
        maxSemiSize: int  #27 (line in Coconut source)
        maxCondSize: int  #27 (line in Coconut source)
        maxVars: int  #27 (line in Coconut source)
        showConstants: bool  #27 (line in Coconut source)
        showEquations: bool  #27 (line in Coconut source)
        showSemiequations: bool  #27 (line in Coconut source)
        showConditions: bool  #27 (line in Coconut source)
        showConstantLaws: bool  #27 (line in Coconut source)
        autoConstants: bool  #27 (line in Coconut source)
        minTests: _coconut.typing.Callable[[int], int]  #27 (line in Coconut source)
        maxConstants: _coconut.typing.Optional[int]  #27 (line in Coconut source)
        maxDepth: _coconut.typing.Optional[int]  #27 (line in Coconut source)
        showCounts: bool  #27 (line in Coconut source)
        showTheory: bool  #27 (line in Coconut source)
        showArgs: bool  #27 (line in Coconut source)
        showHelp: bool  #27 (line in Coconut source)
        force: bool  #27 (line in Coconut source)
        extra: _coconut.typing.Sequence[str]  #27 (line in Coconut source)
        exclude: _coconut.typing.Sequence[str]  #27 (line in Coconut source)
        onlyTypes: _coconut.typing.Sequence[str]  #27 (line in Coconut source)
        showClassesFor: _coconut.typing.Sequence[int]  #27 (line in Coconut source)
        showDot: bool  #27 (line in Coconut source)
        quietDot: bool  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (constants, maxSize, maxTests, instances, maxSemiSize, maxCondSize, maxVars, showConstants, showEquations, showSemiequations, showConditions, showConstantLaws, autoConstants, minTests, maxConstants, maxDepth, showCounts, showTheory, showArgs, showHelp, force, extra, exclude, onlyTypes, showClassesFor, showDot, quietDot,) = _coconut.data_field_getters(27)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    def __new__(cls,  #27 (line in Coconut source)
        constants: _coconut.typing.Sequence[Expr]=(),  #28 (line in Coconut source)
        maxSize: int=5,  #29 (line in Coconut source)
        maxTests: int=500,  #30 (line in Coconut source)
        instances: _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]=(),  #31 (line in Coconut source)
        maxSemiSize: int=-1,  #32 (line in Coconut source)
        maxCondSize: int=-1,  #33 (line in Coconut source)
        maxVars: int=2,  #34 (line in Coconut source)
        showConstants: bool=True,  #35 (line in Coconut source)
        showEquations: bool=True,  #36 (line in Coconut source)
        showSemiequations: bool=True,  #37 (line in Coconut source)
        showConditions: bool=True,  #38 (line in Coconut source)
        showConstantLaws: bool=False,  #39 (line in Coconut source)
        autoConstants: bool=False,  #40 (line in Coconut source)
        minTests: _coconut.typing.Callable[[int], int]=lambda n: n // 20,  #41 (line in Coconut source)
        maxConstants: _coconut.typing.Optional[int]=None,  #42 (line in Coconut source)
        maxDepth: _coconut.typing.Optional[int]=None,  #43 (line in Coconut source)
        showCounts: bool=False,  #44 (line in Coconut source)
        showTheory: bool=False,  #45 (line in Coconut source)
        showArgs: bool=True,  #46 (line in Coconut source)
        showHelp: bool=False,  #47 (line in Coconut source)
        force: bool=False,  #48 (line in Coconut source)
        extra: _coconut.typing.Sequence[str]=(),  #49 (line in Coconut source)
        exclude: _coconut.typing.Sequence[str]=(),  #50 (line in Coconut source)
        onlyTypes: _coconut.typing.Sequence[str]=(),  #51 (line in Coconut source)
        showClassesFor: _coconut.typing.Sequence[int]=(),  #52 (line in Coconut source)
        showDot: bool=False,  #53 (line in Coconut source)
        quietDot: bool=False):  #54 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (constants, maxSize, maxTests, instances, maxSemiSize, maxCondSize, maxVars, showConstants, showEquations, showSemiequations, showConditions, showConstantLaws, autoConstants, minTests, maxConstants, maxDepth, showCounts, showTheory, showArgs, showHelp, force, extra, exclude, onlyTypes, showClassesFor, showDot, quietDot))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12], 13: __new__.__defaults__[13], 14: __new__.__defaults__[14], 15: __new__.__defaults__[15], 16: __new__.__defaults__[16], 17: __new__.__defaults__[17], 18: __new__.__defaults__[18], 19: __new__.__defaults__[19], 20: __new__.__defaults__[20], 21: __new__.__defaults__[21], 22: __new__.__defaults__[22], 23: __new__.__defaults__[23], 24: __new__.__defaults__[24], 25: __new__.__defaults__[25], 26: __new__.__defaults__[26]}  #27 (line in Coconut source)
        _field_defaults = {"constants": __new__.__defaults__[0], "maxSize": __new__.__defaults__[1], "maxTests": __new__.__defaults__[2], "instances": __new__.__defaults__[3], "maxSemiSize": __new__.__defaults__[4], "maxCondSize": __new__.__defaults__[5], "maxVars": __new__.__defaults__[6], "showConstants": __new__.__defaults__[7], "showEquations": __new__.__defaults__[8], "showSemiequations": __new__.__defaults__[9], "showConditions": __new__.__defaults__[10], "showConstantLaws": __new__.__defaults__[11], "autoConstants": __new__.__defaults__[12], "minTests": __new__.__defaults__[13], "maxConstants": __new__.__defaults__[14], "maxDepth": __new__.__defaults__[15], "showCounts": __new__.__defaults__[16], "showTheory": __new__.__defaults__[17], "showArgs": __new__.__defaults__[18], "showHelp": __new__.__defaults__[19], "force": __new__.__defaults__[20], "extra": __new__.__defaults__[21], "exclude": __new__.__defaults__[22], "onlyTypes": __new__.__defaults__[23], "showClassesFor": __new__.__defaults__[24], "showDot": __new__.__defaults__[25], "quietDot": __new__.__defaults__[26]}  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('constants', 'maxSize', 'maxTests', 'instances', 'maxSemiSize', 'maxCondSize', 'maxVars', 'showConstants', 'showEquations', 'showSemiequations', 'showConditions', 'showConstantLaws', 'autoConstants', 'minTests', 'maxConstants', 'maxDepth', 'showCounts', 'showTheory', 'showArgs', 'showHelp', 'force', 'extra', 'exclude', 'onlyTypes', 'showClassesFor', 'showDot', 'quietDot'))  #27 (line in Coconut source)

args: Args = Args()  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def constant(name: str, x: T.Any, tp: T.Any=None) -> Expr:  #74 (line in Coconut source)
    """
    constant :: Typeable a => String -> a -> Expr
    -- something to find laws about, such as
    --  constant("+", (+), type (int, int) -> int)
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(_concrete)(value(name, x, tp))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constant)  #74 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def showConstant(x: T.Any, tp: T.Any=None) -> Expr:  #83 (line in Coconut source)
    """
    showConstant :: (Typeable a, Show a) => a -> Expr
    -- a value that's called what it's shown as
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(_concrete)(val(x, tp))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showConstant)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _concrete(e: Expr) -> Expr:  #91 (line in Coconut source)
    if all((t.tycon is not T.Any for t in typesIn([typ(e),]))):  #92 (line in Coconut source)
        return e  #92 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Speculate needs to know the type of a constant: {e}")  #93 (line in Coconut source)


#: constants after this are what laws are about, as those before background are
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_concrete)  #91 (line in Coconut source)


foreground: Expr = value("foreground", args)  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)

#: laws aren't shown if they're only about constants after this
background: Expr = value("background", args)  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


def _allConstants(args: Args) -> _coconut.typing.Sequence[Expr]:  #104 (line in Coconut source)
    return [e for e in args.constants  #105 (line in Coconut source)
        if e not in (foreground, background) and e.head.name not in args.exclude]  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allConstants)  #104 (line in Coconut source)


def foregroundConstants(args: Args) -> _coconut.typing.Sequence[Expr]:  #110 (line in Coconut source)
    """
    foregroundConstants :: Args -> [Expr]
    """  #113 (line in Coconut source)
    return [  #114 (line in Coconut source)
        e for n, e in enumerate(args.constants)  #115 (line in Coconut source)
        if e not in (foreground, background) and next((  #116 (line in Coconut source)
                mark == foreground  #118 (line in Coconut source)
                for mark in reversed(args.constants[:n])  #119 (line in Coconut source)
                if mark in (foreground, background)),  #120 (line in Coconut source)
            # (if foreground is the first mark, so is what's before it)
            True)]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foregroundConstants)  #110 (line in Coconut source)


def computeMaxSemiSize(args: Args) -> int:  #128 (line in Coconut source)
    """
    computeMaxSemiSize :: Args -> Int
    """  #131 (line in Coconut source)
    return args.maxSemiSize if args.maxSemiSize > 0 else args.maxSize + args.maxSemiSize  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeMaxSemiSize)  #128 (line in Coconut source)


def computeMaxCondSize(args: Args) -> int:  #135 (line in Coconut source)
    """
    computeMaxCondSize :: Args -> Int
    """  #138 (line in Coconut source)
    return args.maxCondSize if args.maxCondSize > 0 else args.maxSize + args.maxCondSize  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeMaxCondSize)  #135 (line in Coconut source)


def computeInstances(args: Args) -> _coconut.typing.Sequence[Expr]:  #142 (line in Coconut source)
    """
    computeInstances :: Args -> Instances
    """  #145 (line in Coconut source)
    return [e for es in args.instances for e in es]  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeInstances)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def types(args: Args) -> _coconut.typing.Sequence[TypeRep]:  #149 (line in Coconut source)
    """
    types :: Args -> [TypeRep]
    -- all types in those of the constants
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(typesIn)((typ(e) for e in _allConstants(args)))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(types)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def reallyShowConditions(args: Args) -> bool:  #157 (line in Coconut source)
    """
    reallyShowConditions :: Args -> Bool
    -- whether there are any conditions to show
    """  #161 (line in Coconut source)
    if TYPE_CHECKING:  #162 (line in Coconut source)
        return args.showConditions and any(  #162 (line in Coconut source)
            (finalResultTy(typ(e)) == boolTy for e in _allConstants(args)))  #163 (line in Coconut source)
    else:  #162 (line in Coconut source)
        _coconut_tail_operand_0 = args.showConditions  #162 (line in Coconut source)
        if not _coconut_tail_operand_0:  #162 (line in Coconut source)
            return _coconut_tail_operand_0  #162 (line in Coconut source)
        return _coconut_tail_call_of(any)(  #162 (line in Coconut source)
            (finalResultTy(typ(e)) == boolTy for e in _allConstants(args)))  #163 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(reallyShowConditions)  #157 (line in Coconut source)


def atoms(args: Args, tests: Testing) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]:  #167 (line in Coconut source)
    """
    atoms :: Args -> [[Expr]]
    -- the smallest expressions: a hole for each type, and the constants
    """  #171 (line in Coconut source)
    _coconut_where_conditions_0 = reallyShowConditions(args)  #179 (line in Coconut source)
    _coconut_where_smallest_0: _coconut.typing.Sequence[Expr] = [  #180 (line in Coconut source)
        *dict.fromkeys([  #181 (line in Coconut source)
                *(Value("_", t, undefinedVar) for t in _testable(args, tests)),  #183 (line in Coconut source)
                *_allConstants(args),  #184 (line in Coconut source)
                *([val(True), val(False)] if _coconut_where_conditions_0 or args.showDot else []), *(  #185 (line in Coconut source)
                    _coconut_where_e_0 for t in types(args)  #187 (line in Coconut source)
                    if _coconut_where_conditions_0 and (_coconut_where_e_0 := tests.comparison("==", t)) is not None)]),]  #188 (line in Coconut source)


    return (  #172 (line in Coconut source)
        [_coconut_where_smallest_0,] if not args.autoConstants  #173 (line in Coconut source)
        else [  #174 (line in Coconut source)
            T.cast(T.Any, [*dict.fromkeys([*(_coconut_where_smallest_0 if n == 0 else []), *tier]),])  #175 (line in Coconut source)
            for n, tier in enumerate(_shown_tiers(args, tests))])  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(atoms)  #167 (line in Coconut source)


def _testable(args: Args, tests: Testing) -> _coconut.typing.Sequence[TypeRep]:  #195 (line in Coconut source)
    return [t for t in types(args) if tests.tiersFor(t) is not None]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_testable)  #195 (line in Coconut source)


def _shown_tiers(args: Args, tests: Testing) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Expr]]:  #199 (line in Coconut source)
    """The values of each type, as constants."""  #200 (line in Coconut source)
    return [[  #201 (line in Coconut source)
            Value(show(x), t, x)  #203 (line in Coconut source)
            for t in _testable(args, tests) if not isFunTy(t)  #204 (line in Coconut source)
            for x in ((([] if _coconut_x is None else _coconut_x) for _coconut_x in (((None if _coconut_x is None else _coconut_x.at(n)) for _coconut_x in (tests.tiersFor(t),)).__next__(),)).__next__() if TYPE_CHECKING else (lambda _coconut_x: ([] if _coconut_x is None else _coconut_x))((lambda _coconut_x: (None if _coconut_x is None else _coconut_x.at(n)))(tests.tiersFor(t))))]  #205 (line in Coconut source)
        for n in range(args.maxSize)]  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_tiers)  #199 (line in Coconut source)


def keepExpr(args: Args, e: Expr) -> bool:  #211 (line in Coconut source)
    """
    keepExpr :: Args -> Expr -> Bool
    """  #214 (line in Coconut source)
    return (args.maxConstants is None or len(nubConsts(e)) <= args.maxConstants) and (  #215 (line in Coconut source)
        args.maxDepth is None or depth(e) <= args.maxDepth)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keepExpr)  #211 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def about(e: Expr, es: _coconut.typing.Sequence[Expr]) -> bool:  #220 (line in Coconut source)
    """
    about :: Expr -> [Expr] -> Bool
    -- whether any of these is in an expression
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(any)((c in es for c in consts(e)))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(about)  #220 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def allAbout(e: Expr, es: _coconut.typing.Sequence[Expr]) -> bool:  #228 (line in Coconut source)
    """
    allAbout :: Expr -> [Expr] -> Bool
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of(all)((c in es for c in consts(e)))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allAbout)  #228 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def shouldShowEquation(args: Args, equation: Equation) -> bool:  #235 (line in Coconut source)
    """
    shouldShowEquation :: Args -> (Expr,Expr) -> Bool
    """  #238 (line in Coconut source)
    if TYPE_CHECKING:  #239 (line in Coconut source)
        return (args.showConstantLaws or any(map(hasVar, equation))) and any(  #239 (line in Coconut source)
            ((about)(e, foregroundConstants(args)) for e in equation))  #240 (line in Coconut source)
    else:  #239 (line in Coconut source)
        if not (args.showConstantLaws):  #239 (line in Coconut source)
            _coconut_tail_operand_1 = any(map(hasVar, equation))  #239 (line in Coconut source)
            if not _coconut_tail_operand_1:  #239 (line in Coconut source)
                return _coconut_tail_operand_1  #239 (line in Coconut source)
        return _coconut_tail_call_of(any)(  #239 (line in Coconut source)
            ((about)(e, foregroundConstants(args)) for e in equation))  #240 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldShowEquation)  #235 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def shouldShowConditionalEquation(  #244 (line in Coconut source)
    args: Args,  #245 (line in Coconut source)
    tests: Testing,  #246 (line in Coconut source)
    equation: CondEquation  #247 (line in Coconut source)
    ) -> bool:  #248 (line in Coconut source)
    """
    shouldShowConditionalEquation :: Args -> (Expr,Expr,Expr) -> Bool
    """  #251 (line in Coconut source)
    if TYPE_CHECKING:  #252 (line in Coconut source)
        return ((args.showConstantLaws or any(map(hasVar, equation)))  #253 (line in Coconut source)
            and tests.condEqualM(args.minTests(args.maxTests), *equation)  #254 (line in Coconut source)
            and any(((about)(e, foregroundConstants(args)) for e in equation)))  #255 (line in Coconut source)
    else:  #253 (line in Coconut source)
        if not (args.showConstantLaws):  #253 (line in Coconut source)
            _coconut_tail_operand_2 = any(map(hasVar, equation))  #253 (line in Coconut source)
            if not _coconut_tail_operand_2:  #253 (line in Coconut source)
                return _coconut_tail_operand_2  #253 (line in Coconut source)
        _coconut_tail_operand_2 = tests.condEqualM(args.minTests(args.maxTests), *equation)  #254 (line in Coconut source)
        if not _coconut_tail_operand_2:  #255 (line in Coconut source)
            return _coconut_tail_operand_2  #255 (line in Coconut source)
        return _coconut_tail_call_of(any)(((about)(e, foregroundConstants(args)) for e in equation))  #255 (line in Coconut source)



# The command line:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldShowConditionalEquation)  #244 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def _setting(names: _coconut.typing.Sequence[str], field: str, read: _coconut.typing.Callable[[str, Args], T.Any]) -> Flag[Args]:  #262 (line in Coconut source)
    return _coconut_tail_call_of(flagReq)(names, lambda s, a: _updated(field, lambda: read(s, a), a), "X", "")  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_setting)  #262 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def _updated(field: str, new: _coconut.typing.Callable[[], T.Any], a: Args) -> Either[str, Args]:  #266 (line in Coconut source)
    _coconut_where_result_0 = safe_call(new)  #270 (line in Coconut source)


    if _coconut_where_result_0.error is None:  #267 (line in Coconut source)
        return _coconut_tail_call_of(Right)(a._replace(**{field: _coconut_where_result_0.result}))  #267 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"expected a number for {field}")  #268 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_updated)  #266 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def _switch(names: _coconut.typing.Sequence[str], **fields: T.Any) -> Flag[Args]:  #273 (line in Coconut source)
    return _coconut_tail_call_of(flagNone)(names, lambda a: a._replace(**fields), "")  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_switch)  #273 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def _min_tests(s: str) -> (_coconut.typing.Callable[[int], int]):  #277 (line in Coconut source)
    """A number of tests, or a percentage of them."""  #278 (line in Coconut source)
    _coconut_where_part_0 = int(s.removesuffix("%"))  #280 (line in Coconut source)


    if s.endswith("%"):  #279 (line in Coconut source)
        return (lambda n: _coconut_where_part_0 * n // 100)  #279 (line in Coconut source)
    return _coconut_tail_call_of(const)(int(s))  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_min_tests)  #277 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def prepareArgs(args: Args) -> Mode[Args]:  #283 (line in Coconut source)
    """
    prepareArgs :: Args -> Mode Args
    -- the command line's options, which change these settings
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(mode)(  #288 (line in Coconut source)
        "speculate",  #289 (line in Coconut source)
        args,  #290 (line in Coconut source)
        "",  #291 (line in Coconut source)
        flagArg(lambda s, a: Right(a._replace(extra=[s, *a.extra])), ""), [  #292 (line in Coconut source)
            _setting(["s", "size"], "maxSize", lambda s, _: int(s)),  #294 (line in Coconut source)
            _setting(["t", "tests"], "maxTests", lambda s, _: int(s)),  #295 (line in Coconut source)
            _setting(["m", "min-tests"], "minTests", lambda s, _: _min_tests(s)),  #296 (line in Coconut source)
            _setting(["z", "semisize"], "maxSemiSize", lambda s, _: int(s)),  #297 (line in Coconut source)
            _setting(["x", "condsize"], "maxCondSize", lambda s, _: int(s)),  #298 (line in Coconut source)
            _switch(["A", "constants"], showConstants=False),  #299 (line in Coconut source)
            _switch(["U", "auto-constants"], autoConstants=True),  #300 (line in Coconut source)
            _switch(["O", "hide-args"], showArgs=False),  #301 (line in Coconut source)
            _switch(["T", "theory"], showTheory=True),  #302 (line in Coconut source)
            _switch(["E", "no-equations"], showEquations=False),  #303 (line in Coconut source)
            _switch(["S", "no-semiequations"], showSemiequations=False),  #304 (line in Coconut source)
            _switch(["C", "no-sideconditions"], showConditions=False),  #305 (line in Coconut source)
            _switch(["0", "no-constant-laws"], showConstantLaws=True),  #306 (line in Coconut source)
            _setting(  #307 (line in Coconut source)
                ["r", "class-reps-for"],  #308 (line in Coconut source)
                "showClassesFor",  #309 (line in Coconut source)
                lambda s, a: sorted([int(s), *a.showClassesFor])),  #310 (line in Coconut source)
            _setting(["v", "vars"], "maxVars", lambda s, _: int(s)),  #312 (line in Coconut source)
            _setting(["c", "max-constants"], "maxConstants", lambda s, _: int(s)),  #313 (line in Coconut source)
            _setting(["d", "depth"], "maxDepth", lambda s, _: int(s)),  #314 (line in Coconut source)
            _switch(["counts",], showCounts=True),  #315 (line in Coconut source)
            _switch(["g", "semi-digraph"], showDot=True, quietDot=False, **_ONLY_DOT),  #316 (line in Coconut source)
            _switch(["D", "quiet-dot"], showDot=True, quietDot=True, **_ONLY_DOT),  #317 (line in Coconut source)
            _setting(  #318 (line in Coconut source)
                ["only-types",],  #319 (line in Coconut source)
                "onlyTypes",  #320 (line in Coconut source)
                lambda s, a: [*a.onlyTypes, *s.replace(",", " ").split()]),  #321 (line in Coconut source)
            _switch(["f", "force"], force=True),  #323 (line in Coconut source)
            _switch(["h", "help"], showHelp=True),  #324 (line in Coconut source)
            _setting(  #325 (line in Coconut source)
                ["exclude",],  #326 (line in Coconut source)
                "exclude",  #327 (line in Coconut source)
                lambda s, a: [*a.exclude, *s.replace(",", " ").split()]),  #328 (line in Coconut source)
            flagNone(  #330 (line in Coconut source)
                ["a", "all-foreground"],  #331 (line in Coconut source)
                lambda a: a._replace(constants=[e for e in a.constants if e != background]),  #332 (line in Coconut source)
                "")])  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prepareArgs)  #283 (line in Coconut source)


_ONLY_DOT: T.Mapping[str, bool] = {  #339 (line in Coconut source)
    "showConstants": False,  #340 (line in Coconut source)
    "showEquations": False,  #341 (line in Coconut source)
    "showSemiequations": False,  #342 (line in Coconut source)
    "showConditions": False,  #343 (line in Coconut source)
    "showArgs": False}  #344 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #339 (line in Coconut source)


@_coconut_tco  #348 (line in Coconut source)
def getArgs(args: Args) -> IO[Args]:  #348 (line in Coconut source)
    """
    getArgs :: Args -> IO Args
    -- with the changes that the command line makes
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(processArgs)(prepareArgs(args))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getArgs)  #348 (line in Coconut source)


__all__ = [  #356 (line in Coconut source)
    "about",  #357 (line in Coconut source)
    "allAbout",  #358 (line in Coconut source)
    "Args",  #359 (line in Coconut source)
    "args",  #360 (line in Coconut source)
    "atoms",  #361 (line in Coconut source)
    "background",  #362 (line in Coconut source)
    "computeInstances",  #363 (line in Coconut source)
    "computeMaxCondSize",  #364 (line in Coconut source)
    "computeMaxSemiSize",  #365 (line in Coconut source)
    "constant",  #366 (line in Coconut source)
    "foreground",  #367 (line in Coconut source)
    "foregroundConstants",  #368 (line in Coconut source)
    "getArgs",  #369 (line in Coconut source)
    "keepExpr",  #370 (line in Coconut source)
    "prepareArgs",  #371 (line in Coconut source)
    "reallyShowConditions",  #372 (line in Coconut source)
    "shouldShowConditionalEquation",  #373 (line in Coconut source)
    "shouldShowEquation",  #374 (line in Coconut source)
    "showConstant",  #375 (line in Coconut source)
    "types"]  #376 (line in Coconut source)
__all__.extend(_Testing.__all__)  # NOQA (re-exported; pyright reads this form)  #378 (line in Coconut source)
